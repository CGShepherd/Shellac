"""Six-control physical NKK integration."""
from generator.core.sheet import Sheet
from generator.core.pins import (
    SYMBOL_PIN_CONTRACTS, pin_position
)
from generator.blocks.replay_eq import add_replay_equalisation
from generator.blocks.rumble_filter import add_rumble_filter
from generator.blocks.balanced_output import add_balanced_output
from generator.electrical_audit import audit_sheet_electrical
from generator.model.nkk_terminal_map import (
    SYMBOL_DEFINITIONS, REFERENCE_TYPES,
    NR01_CONTACTS, UB226_CONTACTS,
    BASS_STATES, TREBLE_STATES, RUMBLE_STATES, MUTE_STATES,
)

def sheets():
    for name, builder in (
        ("SCH103", add_replay_equalisation),
        ("SCH107", add_rumble_filter),
        ("SCH108", add_balanced_output),
    ):
        sheet = Sheet(name, name + ".kicad_sch")
        builder(sheet)
        yield sheet

def test_six_physical_switch_identities():
    found = {}
    for sheet in sheets():
        for c in sheet.components:
            if c.ref in REFERENCE_TYPES:
                found[c.ref] = c
    assert set(found) == set(REFERENCE_TYPES)
    for ref, c in found.items():
        name, mapping = SYMBOL_DEFINITIONS[REFERENCE_TYPES[ref]]
        assert c.lib_id == "ProjectShellac:" + name
        assert c.on_board is False
        assert c.footprint == ""

def test_manufacturer_terminal_numbers():
    for old, (new, mapping) in SYMBOL_DEFINITIONS.items():
        pins = SYMBOL_PIN_CONTRACTS["ProjectShellac:" + new]
        expected = (
            {"C", "1", "2", "3", "4", "5"}
            if "Select" in old else
            {"1", "2", "3", "4", "5", "6"}
        )
        assert len(pins) == 6
        assert {p.number for p in pins.values()} == expected
        for semantic, number in mapping.items():
            assert pins[semantic].number == number

def test_treble_flat_contacts_are_explicit_nc():
    sheet = next(sheets())
    switches = [
        c for c in sheet.components
        if c.ref in {"SW3002", "SW3502"}
    ]
    assert len(switches) == 2
    for switch in switches:
        p = pin_position(switch, "FLAT_NC")
        assert p in sheet.no_connects

def test_all_three_sheets_pass_internal_audit():
    for sheet in sheets():
        result = audit_sheet_electrical(sheet)
        assert result.passed, result

def test_rotary_operating_positions():
    assert NR01_CONTACTS == (
        ("C","1"), ("C","2"), ("C","3"),
        ("C","4"), ("C","5")
    )
    assert len(BASS_STATES) == len(TREBLE_STATES) == 5
    assert BASS_STATES[0] == TREBLE_STATES[0] == "FLAT"

def test_pushbutton_operating_positions():
    assert UB226_CONTACTS["raised"] == (
        ("1","3"), ("4","6")
    )
    assert UB226_CONTACTS["down"] == (
        ("1","2"), ("4","5")
    )
    assert RUMBLE_STATES == ("BYPASS", "IN")
    assert MUTE_STATES == ("RUN", "MUTE")
