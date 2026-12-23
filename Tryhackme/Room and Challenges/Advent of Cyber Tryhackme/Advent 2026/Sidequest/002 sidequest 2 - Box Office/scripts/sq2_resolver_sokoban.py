from collections import deque
from pathlib import Path

rows = [
    "############",
    "##BCD#FGHIJ#",
    "#..#......##",
    "#.B.C#D##A.#",
    "#.#........#",
    "#...#@.#####",
    "############",
]
assert all(len(row) == 12 for row in rows)

floor = set()
goals = {}
boxes = {}
player = None
for y, row in enumerate(rows):
    for x, ch in enumerate(row):
        if ch != "#":
            floor.add((x, y))
        if ch in "FGHIJ" or (y == 1 and ch in "BCD"):
            goals[(x, y)] = ch
        elif ch in "ABCD":
            boxes[ch] = (x, y)
        elif ch == "@":
            player = (x, y)

assert len(boxes) == 4 and player is not None
start_boxes = tuple(boxes[c] for c in "ABCD")
dirs = [(0, -1, "w"), (0, 1, "s"), (-1, 0, "a"), (1, 0, "d")]


def reach(start, blocked):
    paths = {start: ""}
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        for dx, dy, move in dirs:
            nxt = (x + dx, y + dy)
            if nxt in floor and nxt not in blocked and nxt not in paths:
                paths[nxt] = paths[(x, y)] + move
                queue.append(nxt)
    return paths


def key(boxes, reachable):
    return boxes, min(reachable)


def solved(boxes):
    return all(b in goals for b in boxes) and all(
        boxes[i][0] < boxes[i + 1][0] for i in range(3)
    )


def dead_corner(pos):
    if pos in goals:
        return False
    x, y = pos
    return any((x + dx, y) not in floor and (x, y + dy) not in floor
               for dx in (-1, 1) for dy in (-1, 1))


initial_reach = reach(player, set(start_boxes))
initial_key = key(start_boxes, initial_reach)
queue = deque([(start_boxes, player, initial_key)])
visited = {initial_key}
parent = {}
while queue:
    cur_boxes, cur_player, cur_key = queue.popleft()
    if solved(cur_boxes):
        segments = []
        k = cur_key
        while k != initial_key:
            prev, moves = parent[k]
            segments.append(moves)
            k = prev
        solution = "".join(reversed(segments))
        print("states", len(visited), "moves", len(solution), "pushes", len(segments))
        print("goal boxes", cur_boxes, "letters", [goals[b] for b in cur_boxes])
        print("solution", solution)
        (Path.cwd() / "movimentos.txt").write_text(solution)
        break
    blocked = set(cur_boxes)
    paths = reach(cur_player, blocked)
    for i, (x, y) in enumerate(cur_boxes):
        for dx, dy, move in dirs:
            standing = (x - dx, y - dy)
            target = (x + dx, y + dy)
            if standing not in paths or target not in floor or target in blocked:
                continue
            if dead_corner(target):
                continue
            new_boxes = list(cur_boxes)
            new_boxes[i] = target
            new_boxes = tuple(new_boxes)
            new_reach = reach((x, y), set(new_boxes))
            new_key = key(new_boxes, new_reach)
            if new_key in visited:
                continue
            visited.add(new_key)
            parent[new_key] = (cur_key, paths[standing] + move)
            queue.append((new_boxes, (x, y), new_key))
else:
    print("No solution; states", len(visited))
