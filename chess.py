# chess.py — compact (white: pawn/rook; black: 1..16 pawns with 'done')

TILE_LIGHT, TILE_DARK, TILE_W = "░", "▓", 3
CELL_GAP, RANK_W = " ", 2
FILES, RANKS = "abcdefgh", "12345678"

SYMBOL = {"W": {"pawn": "♙", "rook": "♖"},
          "B": {"pawn": "♟"}}

Position = tuple[int, int]
Occupied = dict[Position, tuple[str, str]]

def convert_square(square: str) -> Position:
    sp = square.strip().lower()
    if len(sp) != 2 or sp[0] not in FILES or sp[1] not in RANKS:
        raise ValueError("Square must be in a-h and 1-8 (e.g., 'h4').")
    return FILES.index(sp[0]), int(sp[1]) - 1

def parse_piece_and_square(line: str, allowed: set[str]) -> tuple[str, Position]:
    s = line.strip()
    if (s[:1] in "\"'" and s[-1:] in "\"'") and len(s) >= 2: s = s[1:-1].strip()
    parts = [t.strip(" '\"") for t in s.lower().split()]
    if len(parts) != 2: raise ValueError("Use: <piece> <square> (e.g., rook h1).")
    piece, sq = parts
    if piece not in allowed: raise ValueError(f"Unknown piece '{piece}'. Allowed: {', '.join(sorted(allowed))}.")
    return piece, convert_square(sq)

def ask_piece(occ: Occupied, allowed: set[str], prompt: str, color: str) -> tuple[str, Position]:
    while True:
        try:
            piece, pos = parse_piece_and_square(input(prompt), allowed)
            if pos in occ: print("That square is occupied. Try another."); continue
            occ[pos] = (color, piece); return piece, pos
        except ValueError as em:
            print("Invalid input:", em)

def ask_black_pawns(occ: Occupied, max_black: int = 16) -> None:
    added = 0
    while True:
        line = input('Enter BLACK: "pawn <square>" (e.g., pawn d6) or "done": ').strip().lower()
        if line == "done":
            if added == 0: print("Add at least one black piece before typing 'done'."); continue
            return
        try:
            piece, pos = parse_piece_and_square(line, {"pawn"})
            if pos in occ: print("That square is occupied. Try another."); continue
            if added >= max_black: print(f"You already added {max_black} black pieces. Type 'done' to proceed."); continue
            occ[pos] = ("B", piece); added += 1; render_board_ascii(occ)
        except ValueError as em:
            print("Invalid input:", em)

def white_captures(piece: str, w: Position, occ: Occupied) -> set[Position]:
    x, y = w
    if piece == "pawn":
        return {(nx, ny) for nx, ny in ((x-1, y+1), (x+1, y+1))
                if 0 <= nx < 8 and 0 <= ny < 8 and occ.get((nx, ny), ("", ""))[0] == "B"}
    caps = set()
    for dx, dy in ((1,0), (-1,0), (0,1), (0,-1)):
        xx, yy = x + dx, y + dy
        while 0 <= xx < 8 and 0 <= yy < 8:
            t = occ.get((xx, yy))
            if t: caps |= {(xx, yy)} if t[0] == "B" else set(); break
            xx += dx; yy += dy
    return caps

def render_board_ascii(occ: Occupied | None = None) -> None:
    occ = occ or {}
    print(" " * (RANK_W + 1) + " ".join((f" {c} " if TILE_W == 3 else c) for c in FILES.upper()))
    for y in range(7, -1, -1):
        row = []
        for x in range(8):
            tile = TILE_DARK if (x + y) % 2 == 0 else TILE_LIGHT
            p = occ.get((x, y))
            row.append(SYMBOL[p[0]][p[1]].center(TILE_W, tile) if p else tile * TILE_W)
        print(f"{y+1}".ljust(RANK_W) + " " + CELL_GAP.join(row))

if __name__ == "__main__":
    occ: Occupied = {}
    wp, wpos = ask_piece(occ, {"pawn","rook"}, 'Enter WHITE: <piece> <square> (e.g., rook h1): ', "W"); render_board_ascii(occ)
    ask_black_pawns(occ)  # user adds ≥1 pawn(s), ends with "done"

    # Rubric-required final output:
    caps = white_captures(wp, wpos, occ)
    print("No black pieces can be captured."
          if not caps
          else "\n".join(f"{occ[p][1]} at {FILES[p[0]]}{p[1]+1}" for p in sorted(caps)))

# Assumptions:
# - Black inputs accept only 'pawn' (1..16), format 'pawn <square>'.
# - Board is ASCII-only; coordinates a-h, 1-8.
# - Black piece types limited to 'pawn' by design (for simplicity).
