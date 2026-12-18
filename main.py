"""Emit the inspired-by Libre DIY perfume recipe for this bounty.

Running the module writes the recipe, plus a trailing newline, into
entry.txt inside the MAKEFUN_OUTPUT_DIR directory, which defaults
to /output.
"""

import os
from pathlib import Path

ENTRY = """Inspired-by Libre (original, not the proprietary formula) — 10g bottle
Perfumer's alcohol 8.00g; lavender oil 0.55g; mandarin oil 0.25g; blackcurrant bud absolute 0.05g; petitgrain oil 0.15g; neroli (orange blossom) oil 0.20g; jasmine absolute 0.15g; vanilla absolute 0.15g; cedarwood oil 0.15g; white musk oil 0.25g; ambroxan (ambergris-style) 0.10g.
Method: weigh base (musk, vanilla, cedar, ambroxan), heart (lavender, neroli, jasmine), then top (mandarin, blackcurrant, petitgrain) into a clean amber spray bottle; add alcohol, cap, shake 30 seconds.
Macerate 3-4 weeks cool and dark, shaking daily in week one; chill 24 hours, filter only if cloudy, then spray once and let it settle.
Safety: patch-test a drop inside your elbow, wait 24 hours, and do not use if it irritates."""


def main() -> None:
    """Write the perfume recipe to the output directory."""
    assert 1 <= len(ENTRY) <= 800, "libre entry length drifted"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
