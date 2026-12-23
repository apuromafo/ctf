"""Envia uma imagem DICOM mínima para testar o campo InstitutionName."""

import argparse
from datetime import datetime

from pydicom.dataset import Dataset, FileMetaDataset
from pydicom.uid import ExplicitVRLittleEndian, generate_uid
from pynetdicom import AE


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True, help="IP da Lab Machine")
    parser.add_argument("--port", type=int, default=11112)
    parser.add_argument("--called-ae", required=True, help="AE Title do PACS")
    parser.add_argument("--calling-ae", required=True, help="AE Title do equipamento")
    parser.add_argument("--institution", required=True, help="Valor de InstitutionName")
    args = parser.parse_args()

    if len(args.institution.encode("utf-8")) > 64:
        parser.error("InstitutionName excede o limite de 64 bytes do VR LO")

    ds = Dataset()
    ds.file_meta = FileMetaDataset()
    ds.file_meta.TransferSyntaxUID = ExplicitVRLittleEndian
    ds.SOPClassUID = "1.2.840.10008.5.1.4.1.1.7"  # Secondary Capture
    ds.SOPInstanceUID = generate_uid()
    ds.StudyInstanceUID = generate_uid()
    ds.SeriesInstanceUID = generate_uid()
    ds.PatientName = "Probe^Metadata"
    ds.PatientID = "SQ3-METADATA-PROBE"
    ds.StudyID = "PROBE"
    ds.Modality = "OT"
    ds.SeriesNumber = 1
    ds.InstanceNumber = 1
    ds.StudyDate = datetime.now().strftime("%Y%m%d")
    ds.StudyTime = datetime.now().strftime("%H%M%S")
    ds.ContentDate = ds.StudyDate
    ds.ContentTime = ds.StudyTime
    ds.ConversionType = "WSD"
    ds.Rows = 1
    ds.Columns = 1
    ds.SamplesPerPixel = 1
    ds.PhotometricInterpretation = "MONOCHROME2"
    ds.BitsAllocated = 8
    ds.BitsStored = 8
    ds.HighBit = 7
    ds.PixelRepresentation = 0
    ds.PixelData = b"\x00"
    ds.InstitutionName = args.institution

    ae = AE(ae_title=args.calling_ae)
    ae.add_requested_context(ds.SOPClassUID, ExplicitVRLittleEndian)
    ae.acse_timeout = 5
    ae.dimse_timeout = 8
    ae.network_timeout = 8

    assoc = ae.associate(args.target, args.port, ae_title=args.called_ae)
    if not assoc.is_established:
        raise SystemExit("Associação DICOM não estabelecida")
    try:
        status = assoc.send_c_store(ds)
        if status is None or "Status" not in status:
            raise SystemExit("C-STORE sem resposta")
        print(f"C-STORE: 0x{status.Status:04x}")
    finally:
        assoc.release()


if __name__ == "__main__":
    main()
