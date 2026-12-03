from pathlib import Path
from generator.mechanical.sr040_audio_freeze import frozen_audio_board_outline
from generator.mechanical.s35b_r02_native_interim_contract import native_interim_board_contract
from generator.layout import sr043_native_board_audit as audit


def test_interim_contract_does_not_rewrite_historical_authority():
    historical = frozen_audio_board_outline()
    candidate = native_interim_board_contract()
    assert historical.outline.depth_mm == 140.0
    assert candidate.outline.depth_mm == 148.0
    assert candidate.outline.width_mm == 220.0
    assert candidate.status == "INTERIM_NATIVE_IDENTITY_NOT_FOR_FABRICATION"
    assert {h.identifier:(h.centre.x_mm,h.centre.y_mm) for h in candidate.mounting_holes} == {
        "MH1":(5.0,8.0), "MH2":(215.0,8.0), "MH3":(215.0,132.0), "MH4":(5.0,132.0)}


def test_interim_native_integrity_and_routing_are_independent():
    result = audit.audit_native_board()
    assert result.native_board_integrity_ok
    assert not result.routing_authorized


def test_wrong_hole_pose_fails_closed(tmp_path, monkeypatch):
    raw = audit.BOARD.read_text(encoding="utf-8")
    old = audit._footprint_by_ref(raw,"MH3")
    assert old and "(at 235 152)" in old
    new = old.replace("(at 235 152)","(at 235 160)",1)
    p = tmp_path / "wrong_hole.kicad_pcb"
    p.write_text(raw.replace(old,new,1),encoding="utf-8")
    monkeypatch.setattr(audit,"BOARD",p)
    result = audit.audit_native_board()
    assert not result.mounting_holes_pose_ok
    assert not result.native_board_integrity_ok
    assert not result.routing_authorized


def test_wrong_board_depth_fails_closed(tmp_path, monkeypatch):
    raw = audit.BOARD.read_text(encoding="utf-8")
    # Replace exactly the four native edge endpoint occurrences at Y=168.
    import re
    altered,n = re.subn(r"(\((?:start|end) (?:20|240) )168(\))",r"\g<1>160\2",raw)
    assert n >= 4
    p = tmp_path / "wrong_depth.kicad_pcb"
    p.write_text(altered,encoding="utf-8")
    monkeypatch.setattr(audit,"BOARD",p)
    result = audit.audit_native_board()
    assert not result.board_outline_ok
    assert not result.native_board_integrity_ok
    assert not result.routing_authorized


def test_unlocked_hole_fails_closed(tmp_path, monkeypatch):
    raw = audit.BOARD.read_text(encoding="utf-8")
    old = audit._footprint_by_ref(raw,"MH1")
    assert old and "(locked yes)" in old
    p = tmp_path / "unlocked.kicad_pcb"
    p.write_text(raw.replace(old,old.replace("(locked yes)","",1),1),encoding="utf-8")
    monkeypatch.setattr(audit,"BOARD",p)
    result = audit.audit_native_board()
    assert not result.mounting_holes_locked_ok
    assert not result.native_board_integrity_ok
    assert not result.routing_authorized
