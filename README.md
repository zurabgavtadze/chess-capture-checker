# Chess Capture Checker

A small Python CLI project that asks for a board state and shows which black pieces a white piece can capture on an ASCII chess board.

## Features
- White piece: **pawn** or **rook**, entered as `"<piece> <square>"` (e.g., `rook h1`).
- Black pieces: **pawns** only (by design), added one by one as `pawn d6`.  
  Type `done` to finish after you’ve added at least one black pawn (max 16).
- Validates unknown pieces, out-of-bounds squares, and duplicate positions.
- ASCII board renders after placing white and after each black add.
- At the end, prints each capturable piece as `"pawn at d4"`, or  
  `"No black pieces can be captured."` if none.

## How to run
```bash
python3 chess.py
