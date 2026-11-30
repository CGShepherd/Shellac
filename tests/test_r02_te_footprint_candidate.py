"""R02 immutable, non-production TE P18 footprint candidate."""
from pathlib import Path
import hashlib
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / (
    "generator/footprints/candidates/"
    "TE_MRJE3404_P18_CANDIDATE.kicad_mod"
)
SHA = "9f2cc841de1a2692a9c461b72e5b1f9a55199a3c690bcd21078d5ccbed8913b3"

def test_r02_te_candidate_provenance():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SHA

def test_r02_te_candidate_terminal_population():
    content = SOURCE.read_text(encoding="utf-8-sig")
    pads = re.findall(r'\(pad\s+"([^"]+)"\s+(\S+)', content)
    assert len(pads) == 15
    assert len({number for number, _ in pads}) == 15
    assert all(kind == "thru_hole" for _, kind in pads)

def test_r02_te_candidate_not_production_installed():
    assert SOURCE.parent.name == "candidates"
    pcb = ROOT / "out/kicad/ProjectShellac.kicad_pcb"
    assert "TE_MRJE3404_P18_CANDIDATE" not in (
        pcb.read_text(encoding="utf-8")
    )
