"""R02: MRJE3404 manufacturer-labelled terminal contact contract.

Controlled interpretation of P14 continuity and SCH105 MODE_TABLE.
This contract does NOT establish shaft angular registration to the PCB,
validated housing orientation, electrical symbol migration, or release.
Pad labels match the P18 / 1.30 mm candidate footprint.
"""
from __future__ import annotations
from dataclasses import dataclass

POLES = ('1', '2', '3')
THROWS = (1, 2, 3, 4)  # P14: CCW to CW detent sequence
PAD_NAMES = frozenset(
    [f'C{pole}' for pole in POLES] +
    [f'P{pole}-{throw}' for pole in POLES for throw in THROWS]
)

@dataclass(frozen=True)
class Terminal:
    pad: str
    net: str | None

# None is a truly unconnected CONTACT, not a connection to 0VA.
# Commons C1/C2 terminate the L/R OPA1656 buffer inputs.
# C3 controls the right 4.7k mono-summing leg only in detent 3.
PAD_TO_NET = {
    'C1': 'MODE_L_BUFFER_INPUT',
    'P1-1': 'BUFFERED_L',
    'P1-2': 'BUFFERED_L',
    'P1-3': 'MONO_AVG',
    'P1-4': 'BUFFERED_R',
    'C2': 'MODE_R_BUFFER_INPUT',
    'P2-1': 'BUFFERED_L',
    'P2-2': 'BUFFERED_R',
    'P2-3': 'MONO_AVG',
    'P2-4': 'BUFFERED_R',
    'C3': 'MONO_R_LEG',
    'P3-1': None,
    'P3-2': None,
    'P3-3': 'MONO_AVG',
    'P3-4': None,
}

MODE_SEQUENCE = (
    ('dual_left',  'BUFFERED_L', 'BUFFERED_L', False),
    ('stereo',     'BUFFERED_L', 'BUFFERED_R', False),
    ('mono_sum',   'MONO_AVG',  'MONO_AVG',  True),
    ('dual_right', 'BUFFERED_R', 'BUFFERED_R', False),
)


def connected_contacts(detent: int):
    if detent not in THROWS:
        raise ValueError(f'Unsupported detent: {detent}')
    return tuple((f'C{pole}', f'P{pole}-{detent}') for pole in POLES)


def evaluated_mode(detent: int):
    pairs = connected_contacts(detent)
    left = PAD_TO_NET[pairs[0][1]]
    right = PAD_TO_NET[pairs[1][1]]
    mono_leg = PAD_TO_NET[pairs[2][1]] == 'MONO_AVG'
    return left, right, mono_leg


def verify_terminal_contract():
    assert set(PAD_TO_NET) == PAD_NAMES
    assert len(PAD_NAMES) == 15
    assert all(PAD_TO_NET[f'P3-{n}'] is None for n in (1, 2, 4))
    assert PAD_TO_NET['P3-3'] == 'MONO_AVG'
    assert [evaluated_mode(n) for n in THROWS] == [
        row[1:] for row in MODE_SEQUENCE
    ]
    assert not any(PAD_TO_NET[f'P3-{n}'] == '0VA' for n in THROWS)
