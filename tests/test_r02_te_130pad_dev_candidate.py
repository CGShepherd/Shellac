"""Non-fabrication 1.30 mm TE MRJE3404 development footprint invariants."""
from pathlib import Path
import hashlib
import math
import re

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = ROOT / "generator/footprints/candidates/TE_MRJE3404_P18_CANDIDATE.kicad_mod"
DEVELOPMENT = ROOT / "generator/footprints/candidates/TE_MRJE3404_R02_130PAD_DEV_NONFAB.kicad_mod"
BOARD = ROOT / "out/kicad/ProjectShellac.kicad_pcb"
ORIGINAL_SHA = "9f2cc841de1a2692a9c461b72e5b1f9a55199a3c690bcd21078d5ccbed8913b3"
PAD = re.compile(r'\(pad "([^"]+)" thru_hole circle \(at (-?[\d.]+) (-?[\d.]+)\) \(size ([\d.]+) ([\d.]+)\) \(drill ([\d.]+)\) \(layers "\*\.Cu" "\*\.Mask"\)\)')
NAMES = {"C1", "C2", "C3"} | {f"P{i}-{j}" for i in (1, 2, 3) for j in (1, 2, 3, 4)}

def test_historical_p18_source_immutable():
    assert hashlib.sha256(ORIGINAL.read_bytes()).hexdigest() == ORIGINAL_SHA

def test_fifteen_identical_drills_and_candidate_only_geometry():
    original = ORIGINAL.read_text(encoding="utf-8")
    revised = DEVELOPMENT.read_text(encoding="utf-8")
    old, new = PAD.findall(original), PAD.findall(revised)
    assert len(old) == len(new) == 15
    assert {p[0] for p in old} == {p[0] for p in new} == NAMES
    assert all(p[3:5] == ("1.420", "1.420") and p[5] == "0.762" for p in old)
    assert all(p[3:5] == ("1.300", "1.300") and p[5] == "0.762" for p in new)
    assert [(p[0],p[1],p[2],p[5]) for p in old] == [(p[0],p[1],p[2],p[5]) for p in new]
    restored = revised.replace('TE_MRJE3404_R02_130PAD_DEV_NONFAB', 'TE_1825537-3_MRJE3404_15T_P18_CANDIDATE').replace('R02 1.30MM DEVELOPMENT ONLY; NOT FOR FABRICATION', 'SHELLAC P18 CANDIDATE ONLY - TE 1825537-3 / MRJE3404 3P4T; 15 shaft-view-correlated PTH; NEVER FOR FABRICATION').replace('SHELLAC R02 NONFAB 1.30MM TE 1825537-3', 'SHELLAC P18 NONFAB 15T TE 1825537-3').replace('R02 DEV - NOT FOR FAB', 'P18 CANDIDATE - NOT FOR FAB').replace('(size 1.300 1.300)', '(size 1.420 1.420)')
    assert restored == original

def test_nominal_clearance_and_annular_ring():
    rows = PAD.findall(DEVELOPMENT.read_text(encoding="utf-8"))
    gaps = [math.hypot(float(a[1])-float(b[1]), float(a[2])-float(b[2])) - 1.3
            for i,a in enumerate(rows) for b in rows[i+1:]]
    assert min(gaps) >= 0.20
    assert 0.264 < min(gaps) < 0.266
    assert (1.3 - 0.762) / 2 == 0.269

def test_not_installed_and_no_fabrication_release():
    board = BOARD.read_text(encoding="utf-8")
    assert 'TE_MRJE3404_R02_130PAD_DEV_NONFAB' not in board
    assert 'SW501' not in board
    from generator.model.physical_control_bindings import MANUFACTURING_RELEASED, PHYSICAL_FOOTPRINTS_IMPLEMENTED
    assert MANUFACTURING_RELEASED is False
    assert PHYSICAL_FOOTPRINTS_IMPLEMENTED is False
