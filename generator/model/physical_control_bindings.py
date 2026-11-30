"""R02: selected physical controls mapped to existing electrical switches.

Panel references belong to the human interface. The electrical references
own the actual switch circuits and must be used for native PCB footprints.
Positions are selected targets, not fabrication-approved coordinates.
No manufacturer terminal numbering is inferred by this module.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class PhysicalControlBinding:
    panel_ref: str
    electrical_ref: str
    mpn: str
    x_mm: float
    y_mm: float
    schematic_builder: str

BINDINGS = (
    PhysicalControlBinding('SW901L', 'SW3001', 'NR01105ANG13-2C', 76, 53, 'generator/blocks/replay_eq.py'),
    PhysicalControlBinding('SW901R', 'SW3501', 'NR01105ANG13-2C', 184, 53, 'generator/blocks/replay_eq.py'),
    PhysicalControlBinding('SW902L', 'SW3002', 'NR01105ANG13-2A', 76, 86, 'generator/blocks/replay_eq.py'),
    PhysicalControlBinding('SW902R', 'SW3502', 'NR01105ANG13-2A', 184, 86, 'generator/blocks/replay_eq.py'),
    PhysicalControlBinding('SW903', 'SW501', 'MRJE3404', 130, 118, 'generator/blocks/mode_matrix.py'),
    PhysicalControlBinding('SW904', 'SW1071', 'UB226SKG03N-5C', 130, 86, 'generator/blocks/rumble_filter.py'),
    PhysicalControlBinding('SW905', 'SW801', 'UB226SKG03N-5C', 130, 153, 'generator/blocks/balanced_output.py'),
)
PANEL_TO_ELECTRICAL = {
    item.panel_ref: item.electrical_ref for item in BINDINGS
}
PHYSICAL_FOOTPRINTS_IMPLEMENTED = False
TERMINAL_MAPPING_VERIFIED = False
MANUFACTURING_RELEASED = False

def validate_physical_control_bindings():
    assert len(BINDINGS) == 7
    assert len(PANEL_TO_ELECTRICAL) == 7
    assert len({item.electrical_ref for item in BINDINGS}) == 7
    assert [item.electrical_ref for item in BINDINGS] == [
        "SW3001", "SW3501", "SW3002", "SW3502",
        "SW501", "SW1071", "SW801"
    ]
    assert [item.mpn for item in BINDINGS][-2:] == [
        "UB226SKG03N-5C", "UB226SKG03N-5C"
    ]
    assert PHYSICAL_FOOTPRINTS_IMPLEMENTED is False
    assert TERMINAL_MAPPING_VERIFIED is False
    assert MANUFACTURING_RELEASED is False
