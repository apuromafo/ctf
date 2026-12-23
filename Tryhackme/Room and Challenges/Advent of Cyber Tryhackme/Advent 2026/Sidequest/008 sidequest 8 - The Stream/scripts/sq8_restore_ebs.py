#!/usr/bin/env python3
"""Rebuild a sparse disk image from an EBS snapshot via the AWS EBS Direct API.

Requires the AWS CLI and temporary AWS credentials in the usual environment or
profile. The caller must have ebs:ListSnapshotBlocks and ebs:GetSnapshotBlock.
"""

import argparse
import base64
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile


def aws_json(*args: str) -> dict:
    result = subprocess.run(
        ["aws", "--output", "json", *args], capture_output=True, text=True, check=False, timeout=60
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "AWS CLI failed")
    return json.loads(result.stdout)


def list_blocks(snapshot_id: str, region: str) -> tuple[int, int, list[dict]]:
    blocks: list[dict] = []
    next_token: str | None = None
    block_size = volume_size = None
    while True:
        args = [
            "ebs", "list-snapshot-blocks", "--snapshot-id", snapshot_id,
            "--region", region, "--no-paginate",
        ]
        if next_token:
            args += ["--next-token", next_token]
        page = aws_json(*args)
        if block_size is None:
            block_size = page["BlockSize"]
            volume_size = page["VolumeSize"]
        elif page["BlockSize"] != block_size or page["VolumeSize"] != volume_size:
            raise RuntimeError("Snapshot block geometry changed between pages")
        blocks.extend(page.get("Blocks", []))
        next_token = page.get("NextToken")
        if not next_token:
            return block_size, volume_size, blocks


def restore(snapshot_id: str, region: str, destination: Path, workers: int) -> None:
    if destination.exists():
        raise FileExistsError(f"Refusing to overwrite {destination}")
    block_size, volume_size_gib, blocks = list_blocks(snapshot_id, region)
    destination.parent.mkdir(parents=True, exist_ok=True)
    print(f"Snapshot: {len(blocks)} populated blocks; {volume_size_gib} GiB")

    fd, partial_name = tempfile.mkstemp(
        prefix=destination.name + ".", suffix=".partial", dir=destination.parent
    )
    partial = Path(partial_name)
    try:
        os.ftruncate(fd, volume_size_gib * 1024**3)
        with tempfile.TemporaryDirectory(prefix="ebs-blocks-") as work_dir:

            def download(block: dict) -> int:
                index = block["BlockIndex"]
                path = Path(work_dir) / str(index)
                metadata = aws_json(
                    "ebs", "get-snapshot-block", "--snapshot-id", snapshot_id,
                    "--block-index", str(index), "--block-token", block["BlockToken"],
                    "--region", region, str(path),
                )
                data = path.read_bytes()
                if len(data) != block_size:
                    raise RuntimeError(f"Block {index} has {len(data)} bytes")
                if metadata.get("ChecksumAlgorithm") == "SHA256" and metadata.get("Checksum"):
                    digest = base64.b64encode(hashlib.sha256(data).digest()).decode()
                    if digest != metadata["Checksum"]:
                        raise RuntimeError(f"Checksum mismatch in block {index}")
                offset = index * block_size
                if offset + len(data) > volume_size_gib * 1024**3:
                    raise RuntimeError(f"Block {index} exceeds snapshot size")
                if os.pwrite(fd, data, offset) != len(data):
                    raise RuntimeError(f"Short write for block {index}")
                path.unlink()
                return index

            with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
                for done, index in enumerate(executor.map(download, blocks), start=1):
                    print(f"Restored block {done}/{len(blocks)} (index {index})", flush=True)
        os.fsync(fd)
        os.close(fd)
        fd = -1
        partial.replace(destination)
        print(f"Saved sparse image: {destination}")
    finally:
        if fd >= 0:
            os.close(fd)
        partial.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot_id", help="EBS snapshot ID from the manifest")
    parser.add_argument("output", type=Path, help="Path for the sparse disk image")
    parser.add_argument("--region", default=os.getenv("AWS_REGION", "us-west-2"))
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.workers < 1 or args.workers > 16:
        parser.error("--workers must be between 1 and 16")
    restore(args.snapshot_id, args.region, args.output, args.workers)


if __name__ == "__main__":
    main()
