"""R02 live physical TE schematic integration."""
from generator.blocks.mode_matrix import add_mode_matrix
from generator.core.sheet import Sheet
from generator.core.pins import pin_position
from generator.electrical_audit import audit_sheet_electrical
from generator.model.te_mrje3404_terminal_map import (
    PAD_NAMES, PAD_TO_NET, evaluated_mode
)
from generator.model.mode_matrix import MODE_TABLE

LIB = "ProjectShellac:TE_MRJE3404_3P4T_Physical"

def build():
    sheet = Sheet("SCH105", "SCH105.kicad_sch")
    add_mode_matrix(sheet)
    sw = [c for c in sheet.components if c.ref == "SW501"]
    assert len(sw) == 1
    return sheet, sw[0]

def test_live_physical_switch_identity_and_pcb_hold():
    sheet, sw = build()
    assert sw.lib_id == LIB
    assert sw.on_board is False
    assert sw.footprint == ""

def test_exact_unused_terminal_markers():
    sheet, sw = build()
    expected = {
        pin_position(sw, p)
        for p, n in PAD_TO_NET.items() if n is None
    }
    assert len(expected) == 3
    assert set(sheet.no_connects) == expected

def test_live_switch_terminal_wires_and_labels():
    sheet, sw = build()
    for terminal in PAD_NAMES:
        p = pin_position(sw, terminal)
        net = PAD_TO_NET[terminal]
        wires = []
        for w in sheet.wires:
            a, b = (w.x1,w.y1), (w.x2,w.y2)
            if a == (p.x,p.y):
                wires.append(b)
            elif b == (p.x,p.y):
                wires.append(a)
        if net is None:
            assert not wires
            continue
        assert len(wires) == 1
        assert any(
            label.name == net
            and (label.x,label.y) == wires[0]
            for label in sheet.labels
        )

def test_live_matrix_integrity():
    sheet, sw = build()
    audit = audit_sheet_electrical(sheet)
    assert audit.passed, audit

def test_physical_modes_match_approved_truth_table():
    for detent, row in enumerate(MODE_TABLE, 1):
        assert evaluated_mode(detent) == (
            row.left_source, row.right_source,
            row.mono_right_leg_connected
        )
