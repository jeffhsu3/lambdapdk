#!/usr/bin/env python3

###############################################################################
# Write the ASAP7 OpenRCX decks that differ from orfs.rules only in resistance.
#
# The wire resistances are ASAP7PDK's, in lambdapdk/asap7/__init__.py. Everything
# else in a deck, capacitance included, is copied from orfs.rules. Run this after
# changing one of those resistances:
#
#   ./scripts/asap7_pex_rules.py
###############################################################################

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from lambdapdk.asap7 import _WIRE_RESISTANCE  # noqa: E402

DECKS = ROOT / "lambdapdk" / "asap7" / "base" / "pex" / "openroad"


def with_resistance(deck, wires):
    """Replace the resistance, the last of a row's four values, on every layer in wires.

    RESOVER rows hold a wire's resistance in ohms/nm. The capacitance tables repeat it as
    half of that, one half for each side of the wire.
    """
    lines = []
    layer = table = None
    for line in deck.splitlines():
        fields = line.split()
        if fields[:1] == ["Metal"]:
            layer, table = f"M{fields[1]}", fields[2]
        elif len(fields) == 4 and fields[0][0].isdigit() and layer in wires:
            res = wires[layer] / 1000
            fields[3] = f"{res if table == 'RESOVER' else res / 2:.6g}"
            line = " ".join(fields)
        lines.append(line)
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    stock = (DECKS / "orfs.rules").read_text()
    for corner, wires in _WIRE_RESISTANCE.items():
        if corner != "orfs":
            (DECKS / f"{corner}.rules").write_text(with_resistance(stock, wires))
            print(f"wrote {corner}.rules")
