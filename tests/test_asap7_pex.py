from pathlib import Path

import pytest

from lambdapdk.asap7 import ASAP7PDK

DECKS = Path(__file__).parent.parent / "lambdapdk" / "asap7" / "base" / "pex" / "openroad"


def deck_resistance(corner):
    """Ohms/um by layer, from the RESOVER tables of a corner's OpenRCX deck."""
    res = {}
    layer = None
    for line in (DECKS / f"{corner}.rules").read_text().splitlines():
        fields = line.split()
        if fields[:1] == ["Metal"]:
            layer = f"M{fields[1]}" if fields[2] == "RESOVER" else None
        elif layer and len(fields) == 4 and fields[0][0].isdigit():
            res.setdefault(layer, set()).add(float(fields[3]) * 1000)
    return res


@pytest.mark.parametrize("corner", ["typical", "maximum", "orfs"])
def test_wire_resistance_matches_deck(corner):
    # OpenROAD optimizes with the rclayer values and signs off with the deck.
    deck = deck_resistance(corner)
    layers = [(layer, res) for c, kind, layer, res, _ in ASAP7PDK().get(
        "tool", "openroad", "rclayer") if c == corner and kind == "routing"]

    assert [layer for layer, _ in layers] == [f"M{num}" for num in range(1, 10)]
    for layer, res in layers:
        assert len(deck[layer]) == 1
        assert deck[layer].pop() == pytest.approx(res)


@pytest.mark.parametrize("corner", ["typical", "maximum"])
def test_decks_differ_only_in_resistance(corner):
    def without_resistance(name):
        rows = [line.split() for line in (DECKS / f"{name}.rules").read_text().splitlines()]
        return [row[:3] if len(row) == 4 and row[0][0].isdigit() else row for row in rows]

    assert without_resistance(corner) == without_resistance("orfs")
