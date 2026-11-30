"""R02 staging: a 15-terminal TE KiCad symbol exists, but SW501 is not yet migrated."""
from pathlib import Path
import hashlib
import re
from generator.core.pins import SYMBOL_PIN_CONTRACTS, pin_number
from generator.writers.kicad9 import local_symbol_library, embedded_custom_symbol_ids, symbol_instance
from generator.core.components import Component
from generator.core.geometry import Point
from generator.model.te_mrje3404_terminal_map import PAD_NAMES, PAD_TO_NET

ROOT = Path(__file__).resolve().parents[1]
LIB = "ProjectShellac:TE_MRJE3404_3P4T_Physical"
SHA = "65b97acc962681e6ad04c053cc19065a0692caf43f14a99f65ec8577569d0f21"


def test_physical_symbol_exactly_fifteen_pad_identifiers():
    assert LIB in embedded_custom_symbol_ids()
    assert set(SYMBOL_PIN_CONTRACTS[LIB]) == PAD_NAMES
    assert {pin_number(LIB, name) for name in PAD_NAMES} == PAD_NAMES
    assert set(PAD_TO_NET) == PAD_NAMES
    assert all(PAD_TO_NET[f"P3-{i}"] is None for i in (1, 2, 4))


def test_kicad_library_contains_exact_terminal_names_and_numbers():
    lib = local_symbol_library()
    start = lib.index('(symbol "' + LIB + '"')
    end = lib.index('(symbol "ProjectShellac:Switch_Bypass_Block"', start)
    block = lib[start:end]
    names = re.findall(r'\(name "([CP][123](?:-[1234])?)"', block)
    numbers = re.findall(r'\(number "([CP][123](?:-[1234])?)"', block)
    assert len(names) == len(numbers) == 15
    assert set(names) == set(numbers) == PAD_NAMES


def test_instance_emits_labelled_pins_not_numeric_aliases():
    component = Component(
        ref="SW501", lib_id=LIB, value="TE MRJE3404 3P4T",
        at=Point(215.0, 150.0), footprint="", on_board=False,
    )
    rendered = symbol_instance(component, "/test")
    emitted = re.findall(r'\(pin "([^"]+)" \(uuid', rendered)
    assert len(emitted) == 15
    assert set(emitted) == PAD_NAMES
    assert 'on_board no' in rendered


def test_development_geometry_kept_nonproduction():
    candidates = ROOT / 'generator/footprints/candidates'
    matches = [p for p in candidates.glob('*.kicad_mod') if hashlib.sha256(p.read_bytes()).hexdigest() == SHA]
    assert len(matches) == 1
    assert LIB not in (ROOT / 'generator/blocks/mode_matrix.py').read_text(encoding='utf-8')
    assert 'TE_MRJE3404' not in (ROOT / 'out/kicad/ProjectShellac.kicad_pcb').read_text(encoding='utf-8')
