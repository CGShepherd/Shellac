"""R02 physical-control binding regression guard."""
from generator.model.physical_control_bindings import (
    BINDINGS, PANEL_TO_ELECTRICAL,
    PHYSICAL_FOOTPRINTS_IMPLEMENTED,
    TERMINAL_MAPPING_VERIFIED,
    validate_physical_control_bindings,
)

def test_r02_physical_control_bindings():
    validate_physical_control_bindings()
    assert PANEL_TO_ELECTRICAL["SW903"] == "SW501"
    assert PANEL_TO_ELECTRICAL["SW904"] == "SW1071"
    assert PANEL_TO_ELECTRICAL["SW905"] == "SW801"
    assert not PHYSICAL_FOOTPRINTS_IMPLEMENTED
    assert not TERMINAL_MAPPING_VERIFIED

def test_r02_selected_component_positions():
    positions = {
        b.panel_ref: (b.x_mm, b.y_mm) for b in BINDINGS
    }
    assert positions["SW901L"] == (76, 53)
    assert positions["SW901R"] == (184, 53)
    assert positions["SW902L"] == (76, 86)
    assert positions["SW902R"] == (184, 86)
    assert positions["SW903"] == (130, 118)
    assert positions["SW904"] == (130, 86)
    assert positions["SW905"] == (130, 153)
