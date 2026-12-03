"""S35B-R02 interim native PCB identity, not mechanical release authority.

The implemented four corner holes remain at their SR-040 native positions.
The additional four PCB supports and four independent TE columns are selected
for development, not implemented native holes or manufacturing datums.
Do not use this contract to derive a carrier, a support stack, or routing release.
"""
from dataclasses import dataclass
from generator.mechanical.board_outline import Point2D

@dataclass(frozen=True)
class NativeOutline:
    width_mm: float
    depth_mm: float

@dataclass(frozen=True)
class NativeSite:
    identifier: str
    centre: Point2D

@dataclass(frozen=True)
class NativeInterimContract:
    identifier: str
    outline: NativeOutline
    mounting_holes: tuple[NativeSite, ...]
    status: str = "INTERIM_NATIVE_IDENTITY_NOT_FOR_FABRICATION"


def native_interim_board_contract() -> NativeInterimContract:
    # Independent fixed requirements, not values inferred from the PCB under test.
    # Board-local offsets in the existing KiCad Edge.Cuts frame at (20,20) mm.
    return NativeInterimContract(
        "S35B-R02-NATIVE-INTERIM-Rev-A0",
        NativeOutline(220.0, 148.0),
        tuple(NativeSite(ref, Point2D(x, y)) for ref,x,y in (
            ("MH1",5.0,8.0), ("MH2",215.0,8.0),
            ("MH3",215.0,132.0), ("MH4",5.0,132.0),
        )),
    )
