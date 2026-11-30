"""R02: TE 3P4T terminal / logical-mode invariants (not production installation)."""
from pathlib import Path
import hashlib
import re
import pytest
from generator.model.te_mrje3404_terminal_map import (
    PAD_NAMES, PAD_TO_NET, THROWS, MODE_SEQUENCE,
    connected_contacts, evaluated_mode, verify_terminal_contract,
)
from generator.model.mode_matrix import MODE_TABLE

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL_SHA = '9f2cc841de1a2692a9c461b72e5b1f9a55199a3c690bcd21078d5ccbed8913b3'
DEV_SHA = '65b97acc962681e6ad04c053cc19065a0692caf43f14a99f65ec8577569d0f21'


def candidates():
    folder = ROOT / 'generator/footprints/candidates'
    results = {}
    for p in folder.glob('*.kicad_mod'):
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        if digest in (ORIGINAL_SHA, DEV_SHA):
            assert digest not in results
            results[digest] = p
    assert set(results) == {ORIGINAL_SHA, DEV_SHA}, 'Original/development footprint candidate missing'
    return results


def test_pads_match_both_immutable_footprints():
    for path in candidates().values():
        text = path.read_text(encoding='utf-8-sig')
        pads = re.findall(r'\(pad\s+"([^"]+)"\s+thru_hole', text)
        assert len(pads) == 15
        assert set(pads) == PAD_NAMES


def test_terminal_contract_and_mode_table():
    verify_terminal_contract()
    assert len(MODE_SEQUENCE) == len(MODE_TABLE) == 4
    for detent, row in enumerate(MODE_TABLE, 1):
        expected = MODE_SEQUENCE[detent-1]
        assert row.mode.value == expected[0]
        assert row.left_source == expected[1]
        assert row.right_source == expected[2]
        assert row.mono_right_leg_connected is expected[3]
        assert evaluated_mode(detent) == expected[1:]


def test_each_detent_connects_exactly_one_throw_per_pole():
    for detent in THROWS:
        contacts = connected_contacts(detent)
        assert contacts == tuple((f'C{pole}', f'P{pole}-{detent}') for pole in '123')
        assert len(set(contacts)) == 3


def test_nc_contacts_are_not_grounded():
    assert [PAD_TO_NET[f'P3-{i}'] for i in THROWS] == [None, None, 'MONO_AVG', None]
    assert '0VA' not in PAD_TO_NET.values()


def test_physical_installation_still_held():
    from generator.model.physical_control_bindings import (
        PHYSICAL_FOOTPRINTS_IMPLEMENTED,
        TERMINAL_MAPPING_VERIFIED,
        MANUFACTURING_RELEASED,
    )
    assert PHYSICAL_FOOTPRINTS_IMPLEMENTED is False
    assert TERMINAL_MAPPING_VERIFIED is False
    assert MANUFACTURING_RELEASED is False
