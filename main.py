#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun text entry.

Writes one complete omelette recipe to /output/entry.txt.
Stdlib only, deterministic, exit 0. No network, no randomness.
"""

import hashlib
import os
import sys

ENTRY = """The 6:47 Omelette: Salt First, Butter Second, Pan Never Hot
Every cookbook says never salt eggs before whisking. I salt 3 eggs, 1/4 tsp, 10 minutes early anyway — the yolks turn silkier, not thinner. Whisk 30 seconds, 1 tbsp cold water, streak-free.
Melt 15g butter in a 20cm pan over medium-low 60 seconds, until it foams, never browns. Pour in the eggs, stir 20 seconds, then stop; the bottom sets 30 seconds, edges puffing. Scatter 30g Gruyere, 1 tbsp chives. Fold in thirds, slide onto a warm plate, rest 30 seconds.
Variations: (1) Kimchi-cheddar: 30g kimchi, squeezed dry, + 20g cheddar — the brine cuts the butter. (2) Smoked salmon: 25g salmon + 1 tsp dill after the fold, still pink.
Tips: (1) Room-temperature eggs stay fluffy; a 20cm pan keeps it thick. (2) If the butter browns, wipe the pan and start again — brown butter is a different omelette. (3) Pull it off while the top still glistens; it finishes on the plate. The cookbook that banned salting first never made this omelette."""


def main() -> int:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = ENTRY
    data = text.encode("utf-8")
    if not 1 <= len(text) <= 1000:
        print(f"entry length {len(text)} out of range 1-1000", file=sys.stderr)
        return 1
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read back and verify: what is on disk must be exactly what we wrote.
    with open(out, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not written.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    print(f"wrote {out}: {len(text)} chars, sha256 {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
