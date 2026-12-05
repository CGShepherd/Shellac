"""PH07C1B CI controls: authenticated PH07C1 endpoint projection, not native DRC."""
from copy import deepcopy
import json
from pathlib import Path
import uuid
import xml.etree.ElementTree as ET

import pytest

from generator.layout import successor_connectivity as c
from generator.layout import kicad_native_pipeline as pipeline

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/fixtures/s35b_r02_ph07c1_connectivity.json"


def inputs():
    obj = json.loads(FIXTURE.read_text(encoding="utf-8"))
    contract = json.loads(c.CONTRACT.read_text(encoding="utf-8"))
    source = c.Source(obj["components"], {(r,p): n for r,p,n in obj["source_nodes"]})
    board = c.Board(obj["footprints"], {(r,p): [tuple(x) for x in rows] for r,p,rows in obj["pads"]})
    return source, board, contract


def rebind(board, key, net):
    board.pads[key] = [(kind,net,uid) for kind,_,uid in board.pads[key]]


def reject(source, board, contract, code):
    result = c.assess(source, board, contract)
    assert result["passed"] is False
    assert any(x.startswith(code) for x in result["issues"]), result["issues"]
    assert result["physical_shorts_closed"] is False
    assert result["holds"] == c.HOLDS


def test_reviewed_successor_projection_passes_only_logical_gate():
    s,b,k = inputs()
    r = c.assess(s,b,k)
    assert r["passed"], r["issues"]
    assert (r["common_endpoints"],r["source_only"],r["pcb_only"],r["intentional_nc"]) == (621,37,14,14)
    assert not r["source_net_splits"] and not r["pcb_net_merges"]
    assert r["physical_shorts_closed"] is False
    assert r["holds"] == c.HOLDS


@pytest.mark.parametrize("key", [("R4002","1"),("R4502","1")])
def test_each_mono_correction_is_mandatory(key):
    s,b,k = inputs(); rebind(b,key,f"unconnected-({key[0]}-Pad1)")
    reject(s,b,k,"MONO_PCB_BINDING")
    reject(s,b,k,"SOURCE_BOUND_PCB_UNBOUND")


def test_crossed_mono_summing_bindings():
    s,b,k = inputs()
    rebind(b,("R4002","1"),c.MONO[("R4502","1")]); rebind(b,("R4502","1"),c.MONO[("R4002","1")])
    reject(s,b,k,"MONO_PCB_BINDING"); reject(s,b,k,"SOURCE_NET_SPLIT"); reject(s,b,k,"PCB_NET_MERGE")


def test_intentional_mono_destination_asymmetry_cannot_be_removed():
    s,b,k = inputs(); rebind(b,("R4502","2"),"ROOT__MONO_AVG")
    reject(s,b,k,"MONO_PCB_BINDING"); reject(s,b,k,"PCB_NET_MERGE")


def test_simultaneous_source_board_topology_rewrite_not_accepted():
    s,b,k = inputs(); s.nodes[("R4502","2")] = "ROOT__MONO_AVG"; rebind(b,("R4502","2"),"ROOT__MONO_AVG")
    reject(s,b,k,"SOURCE_SIGNATURE_CHANGED"); reject(s,b,k,"MONO_SOURCE_BINDING")


def test_unexpected_endpoint_omission():
    s,b,k = inputs(); del b.pads[("R4002","1")]
    reject(s,b,k,"SOURCE_ONLY_IDENTITIES_CHANGED")


def test_joint_endpoint_omission_cannot_hide_by_matching_sets():
    s,b,k = inputs(); del s.nodes[("R4002","1")]; del b.pads[("R4002","1")]
    reject(s,b,k,"SOURCE_SIGNATURE_CHANGED"); reject(s,b,k,"PCB_TERMINAL_INVENTORY_CHANGED")


def test_ordinary_net_split():
    s,b,k = inputs(); rebind(b,("R4001","1"),"UNREVIEWED_SPLIT")
    reject(s,b,k,"SOURCE_NET_SPLIT")


def test_ordinary_net_merge():
    s,b,k = inputs(); rebind(b,("R4001","1"),"0VA")
    reject(s,b,k,"PCB_NET_MERGE")


def test_source_only_identity_replacement_even_with_same_count():
    s,b,k = inputs(); s.nodes[("H10305","2")] = s.nodes.pop(("H10305","1"))
    reject(s,b,k,"SOURCE_ONLY_IDENTITIES_CHANGED")


def test_source_only_exclusion_required():
    s,b,k = inputs(); s.components["J101"]["exclude_from_board"] = False
    reject(s,b,k,"SOURCE_EXCEPTION_INVALID")


def test_pcb_only_identity_replacement_even_with_same_count():
    s,b,k = inputs(); b.pads[("H101","99")] = b.pads.pop(("H101","4"))
    reject(s,b,k,"PCB_ONLY_IDENTITIES_CHANGED")


def test_pcb_only_retention_pad_must_remain_netless():
    s,b,k = inputs(); rebind(b,("H101","4"),"CHASSIS")
    reject(s,b,k,"PCB_EXCEPTION_INVALID")


def test_pcb_only_opa_unused_terminal_must_remain_netless():
    s,b,k = inputs(); rebind(b,("U103","1"),"0VA")
    reject(s,b,k,"PCB_EXCEPTION_INVALID")


def test_intentional_nc_cannot_be_energised():
    s,b,k = inputs(); rebind(b,("H901","6"),"0VA")
    reject(s,b,k,"NC_NOT_ISOLATED")


def test_nc_cannot_share_another_nc_name():
    s,b,k = inputs(); rebind(b,("H112","1"),s.nodes[("H112","2")])
    reject(s,b,k,"NC_NOT_ISOLATED")


def test_unrecognised_alias_rejected():
    s,b,k = inputs(); rebind(b,("R510","1"),"Net-(U501-UNKNOWN)")
    reject(s,b,k,"NET_NAME_MISMATCH")


def test_reviewed_alias_cannot_be_partial():
    s,b,k = inputs(); rebind(b,("R510","1"),s.nodes[("R510","1")])
    reject(s,b,k,"SOURCE_NET_SPLIT")


def test_reviewed_alias_may_be_replaced_by_exact_canonical_name_as_whole_net():
    s,b,k = inputs()
    for name,keys in c.ALIAS_ENDPOINTS.items():
        for key in keys: rebind(b,key,name)
    result=c.assess(s,b,k)
    assert result["passed"],result["issues"]


def test_duplicate_physical_pad_with_conflicting_net():
    s,b,k=inputs(); b.pads[("R4002","1")].append(("smd","0VA",str(uuid.UUID(int=1))))
    reject(s,b,k,"CONFLICTING_DUPLICATE_PAD_NET")


def test_board_only_mounting_hole_ownership_required():
    s,b,k=inputs(); b.footprints["MH1"].remove("board_only")
    reject(s,b,k,"BOARD_ONLY_MECHANICAL_INVALID")


def test_fixture_roundtrip_native_format_parsers(tmp_path):
    s,b,k=inputs()
    # This compact projection exercises the parsers in CI without Dropbox/KiCad.
    # It is not a board model; the local trial separately tests actual native files.
    root=ET.Element("export"); comps=ET.SubElement(root,"components"); nets=ET.SubElement(root,"nets")
    for ref,fields in s.components.items():
        comp=ET.SubElement(comps,"comp",ref=ref); ET.SubElement(comp,"footprint").text=fields["footprint"]
        if fields["exclude_from_board"]: ET.SubElement(comp,"property",name="exclude_from_board")
    groups={}
    for (ref,pin),name in sorted(s.nodes.items()):
        if name not in groups: groups[name]=ET.SubElement(nets,"net",name=name,code=str(len(groups)+1))
        ET.SubElement(groups[name],"node",ref=ref,pin=pin)
    xml=tmp_path/"netlist.xml"; ET.ElementTree(root).write(xml,encoding="utf-8",xml_declaration=True)
    q=json.dumps
    all_names=sorted({n for rows in b.pads.values() for _,n,_ in rows if n})
    for numeric in (False,True):
        codes={n:i+1 for i,n in enumerate(all_names)}
        f=["(kicad_pcb"]
        if numeric: f += [f"(net {code} {q(n)})" for n,code in codes.items()]
        for ref,attrs in b.footprints.items():
            f += [f'(footprint "Fixture" (property "Reference" {q(ref)}) (attr {" ".join(attrs)})']
            for (r,p),rows in b.pads.items():
                if r!=ref: continue
                for kind,n,uid in rows:
                    net=(f"(net {codes[n]} {q(n)})" if numeric else f"(net {q(n)})") if n else ""
                    f += [f'(pad {q(p)} {kind} rect {net} (uuid {q(uid)}))']
            f += [")"]
        f += [")"]
        board=tmp_path/f"board-{numeric}.kicad_pcb"; board.write_text("\n".join(f),encoding="utf-8")
        result=c.audit_files(xml,board)
        assert result["passed"],result["issues"]
    # The named-net syntax must not permit a net on a blank pad.
    bad=tmp_path/"invalid.kicad_pcb"; bad.write_text('(kicad_pcb (footprint "x" (property "Reference" "X") (pad "" np_thru_hole circle (net "0VA") (uuid "unique"))))',encoding="utf-8")
    with pytest.raises(c.ConnectivityError,match="unnumbered pad"): c.read_board(bad)


def test_duplicate_source_node_rejected_by_parser(tmp_path):
    xml=tmp_path/"bad.xml"
    xml.write_text('<export><components><comp ref="R1"/></components><nets><net code="1" name="a"><node ref="R1" pin="1"/><node ref="R1" pin="1"/></net></nets></export>',encoding="utf-8")
    with pytest.raises(c.ConnectivityError,match="duplicate source endpoint"): c.read_source(xml)


def test_governed_pcb_is_not_silently_certified_by_ci():
    s,_,k=inputs(); board=ROOT/"out/kicad/ProjectShellac.kicad_pcb"
    result=c.assess(s,c.read_board(board),k)
    if c.sha256(board)==c.PRODUCTION_SHA256:
        assert not result["passed"]
        for ref in ("R4002","R4502"):
            assert any(x.startswith("MONO_PCB_BINDING") and ref in x for x in result["issues"]),result["issues"]
    else:
        # A future successor in the live path cannot bypass the parity gate.
        assert result["passed"],result["issues"]


def test_native_pipeline_calls_mandatory_successor_gate(monkeypatch,tmp_path):
    called=[]
    def sentinel(board,evidence,cli):
        called.append((board,evidence,cli)); raise c.ConnectivityError("negative gate sentinel")
    monkeypatch.setattr(c,"qualify_successor",sentinel)
    with pytest.raises(c.ConnectivityError,match="negative gate sentinel"):
        pipeline.qualify_successor_candidate(tmp_path/"board",tmp_path/"evidence",tmp_path/"cli")
    assert called==[(tmp_path/"board",tmp_path/"evidence",tmp_path/"cli")]
