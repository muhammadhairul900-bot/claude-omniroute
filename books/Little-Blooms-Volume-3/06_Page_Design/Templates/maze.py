"""Seeded perfect-maze generator (recursive backtracker) with BFS solution.

Mazes are deterministic per seed so the answer key always matches the page.
"""
import random
from collections import deque


def make(cols, rows, seed, start=(0, 0), end=None, min_len=None):
    """Return (walls, path). walls: set of ((c,r),(c2,r2)) edges that are OPEN.
    If min_len is given, tries successive seeds until the solution is long enough."""
    end = end or (cols - 1, rows - 1)
    s = seed
    while True:
        rnd = random.Random(s)
        open_ = set()
        seen = {start}
        stack = [start]
        while stack:
            c, r = stack[-1]
            nb = [(c + dc, r + dr) for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1))
                  if 0 <= c + dc < cols and 0 <= r + dr < rows and (c + dc, r + dr) not in seen]
            if not nb:
                stack.pop()
                continue
            n = rnd.choice(nb)
            open_.add(frozenset(((c, r), n)))
            seen.add(n)
            stack.append(n)
        path = solve(open_, start, end)
        if min_len is None or len(path) >= min_len:
            return open_, path, s
        s += 1


def solve(open_, start, end):
    prev = {start: None}
    q = deque([start])
    while q:
        cur = q.popleft()
        if cur == end:
            break
        c, r = cur
        for n in ((c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)):
            if n not in prev and frozenset((cur, n)) in open_:
                prev[n] = cur
                q.append(n)
    out, cur = [], end
    while cur is not None:
        out.append(cur)
        cur = prev[cur]
    return out[::-1]


def svg_walls(open_, cols, rows, cell, x0=0, y0=0, entry=None, exit_=None):
    """SVG path 'd' of all walls. entry/exit_ = ((c,r), side) to leave a gap in the border."""
    segs = []
    gaps = set()
    for g in (entry, exit_):
        if g:
            gaps.add(g)
    for r in range(rows):
        for c in range(cols):
            x, y = x0 + c * cell, y0 + r * cell
            # top wall
            if r == 0:
                if ((c, r), "top") not in gaps:
                    segs.append((x, y, x + cell, y))
            # left wall
            if c == 0:
                if ((c, r), "left") not in gaps:
                    segs.append((x, y, x, y + cell))
            # right wall
            if c == cols - 1:
                if ((c, r), "right") not in gaps:
                    segs.append((x + cell, y, x + cell, y + cell))
            elif frozenset(((c, r), (c + 1, r))) not in open_:
                segs.append((x + cell, y, x + cell, y + cell))
            # bottom wall
            if r == rows - 1:
                if ((c, r), "bottom") not in gaps:
                    segs.append((x, y + cell, x + cell, y + cell))
            elif frozenset(((c, r), (c, r + 1))) not in open_:
                segs.append((x, y + cell, x + cell, y + cell))
    return "".join(f"M{a:.1f},{b:.1f}L{c:.1f},{d:.1f}" for a, b, c, d in segs)
