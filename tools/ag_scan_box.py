"""Read-only box scanner: captures front + Detail List (top & scrolled) for N cards."""
import sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import dk

OUT = Path(__file__).parent / "box_cards"
OUT.mkdir(exist_ok=True)


def scan(n: int):
    for i in range(1, n + 1):
        dk.shot(OUT / f"c{i:02d}_front.png")
        dk.tap(395, 670)  # Detail List
        time.sleep(0.8)
        dk.shot(OUT / f"c{i:02d}_d1.png")
        dk.swipe(240, 520, 240, 180, 350)  # scroll Categories into view
        time.sleep(0.6)
        dk.shot(OUT / f"c{i:02d}_d2.png")
        dk.tap(240, 670)  # OK
        time.sleep(0.6)
        if i < n:
            dk.tap(445, 340)  # Next card '>'
            time.sleep(0.9)


if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 25
    scan(count)
    print(f"Scanned {count} cards into {OUT}")
