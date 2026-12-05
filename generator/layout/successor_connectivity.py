"""PH07C1B successor source-to-native-PCB connectivity gate.

Logical endpoint assurance, NOT DRC, mechanical, routing or release authority.
The PH07C1 migration contract is deliberately versioned and fail-closed; any
legitimate source/terminal/inventory change requires a reviewed contract update.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET

CONTRACT = Path(__file__).with_name("s35b_r02_successor_connectivity.json")
PRODUCTION_SHA256 = "063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B"
MONO = {
    ("R4002", "1"): "Net-(U401A-IN-)", ("R4001", "1"): "Net-(U401A-IN-)",
    ("U401", "1"): "Net-(U401A-IN-)", ("U401", "2"): "Net-(U401A-IN-)",
    ("R4002", "2"): "ROOT__MONO_AVG",
    ("R4502", "1"): "Net-(U401B-IN-)", ("R4501", "1"): "Net-(U401B-IN-)",
    ("U401", "6"): "Net-(U401B-IN-)", ("U401", "7"): "Net-(U401B-IN-)",
    ("R4502", "2"): "ROOT__MONO_R_LEG",
    ("SW501", "C3"): "ROOT__MONO_R_LEG", ("TP506", "1"): "ROOT__MONO_R_LEG",
    ("SW501", "P1-3"): "ROOT__MONO_AVG", ("SW501", "P2-3"): "ROOT__MONO_AVG",
    ("SW501", "P3-3"): "ROOT__MONO_AVG", ("TP503", "1"): "ROOT__MONO_AVG",
}
ALIASES = {
    "/SCH105 Channel Mode Matrix/MODE_L_BUFFER_INPUT": "Net-(U501A-IN)",
    "/SCH105 Channel Mode Matrix/MODE_R_BUFFER_INPUT": "Net-(U501B-IN)",
}
ALIAS_ENDPOINTS = {
    "/SCH105 Channel Mode Matrix/MODE_L_BUFFER_INPUT": {("R510", "1"), ("SW501", "C1"), ("U501", "3")},
    "/SCH105 Channel Mode Matrix/MODE_R_BUFFER_INPUT": {("R520", "1"), ("SW501", "C2"), ("U501", "5")},
}
HOLDS = {"final_routing": False, "layout_freeze": False, "bom_freeze": False, "manufacturing_release": False}


class ConnectivityError(ValueError):
    pass


def need(ok, message):
    if not ok:
        raise ConnectivityError(message)


def sha256(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest().upper()


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=True, separators=(",", ":"), sort_keys=True).encode()).hexdigest().upper()


def endpoint_rows(nodes):
    return [[r, p, n] for (r, p), n in sorted(nodes.items())]


def key_rows(keys):
    return [list(k) for k in sorted(keys)]


def disconnected(name):
    return not name or name.startswith("unconnected-")


@dataclass
class Source:
    components: dict
    nodes: dict


@dataclass
class Board:
    footprints: dict
    pads: dict


def read_source(path):
    root = ET.parse(path).getroot()
    need(root.tag == "export", "not a native KiCad XML netlist")
    need(len(root.findall("components")) == len(root.findall("nets")) == 1, "missing/duplicate XML containers")
    components, nodes, net_names, codes = {}, {}, set(), set()
    for c in root.findall("./components/comp"):
        ref = c.get("ref")
        need(bool(ref) and ref not in components, f"missing/duplicate source reference {ref}")
        props = [p.get("name") for p in c.findall("property")]
        components[ref] = {"footprint": c.findtext("footprint", ""), "exclude_from_board": "exclude_from_board" in props}
    for net in root.findall("./nets/net"):
        name, code = net.get("name"), net.get("code")
        need(bool(name) and name not in net_names, f"missing/duplicate XML net name {name}")
        need(bool(code) and code not in codes, f"missing/duplicate XML net code {code}")
        net_names.add(name); codes.add(code)
        for n in net.findall("node"):
            key = (n.get("ref"), n.get("pin"))
            need(key[0] in components and bool(key[1]) and key not in nodes, f"invalid/duplicate source endpoint {key}")
            nodes[key] = name
    need(bool(components) and bool(nodes), "empty source export")
    return Source(components, nodes)


# Parse full nested S-expressions, retaining raw quoted tokens until required.
# No substring matching across pads/footprints and no guessed numeric net names.
_TOKEN = re.compile(r'\s+|[()]|"(?:\\.|[^"\\])*"|[^\s()"]+')


def sexpr(text):
    stack, roots, end = [], [], 0
    for match in _TOKEN.finditer(text):
        need(match.start() == end, "invalid S-expression token")
        end = match.end(); token = match.group()
        if token.isspace():
            continue
        if token == "(":
            node = []
            (stack[-1] if stack else roots).append(node); stack.append(node)
        elif token == ")":
            need(bool(stack), "unmatched closing parenthesis"); stack.pop()
        else:
            need(bool(stack), "atom outside S-expression"); stack[-1].append(token)
    need(end == len(text) and not stack and len(roots) == 1 and isinstance(roots[0], list), "incomplete S-expression")
    return roots[0]


def val(token):
    need(isinstance(token, str), "unexpected nested atom")
    return json.loads(token) if token.startswith('"') else token


def children(node, tag):
    return [n for n in node[1:] if isinstance(n, list) and n and n[0] == tag]


def one(node, tag, required=True):
    found = children(node, tag)
    need(len(found) <= 1 and (found or not required), f"missing/duplicate {tag} expression")
    return found[0] if found else None


def read_board(path):
    root = sexpr(Path(path).read_text(encoding="utf-8-sig"))
    need(root and root[0] == "kicad_pcb", "not a native KiCad PCB")
    declared = {"0": ""}
    for n in children(root, "net"):
        need(len(n) == 3 and n[1].isdigit(), "unrecognised root net expression")
        code, name = n[1], val(n[2])
        need(code not in declared or (code == "0" and name == ""), f"duplicate root net code {code}")
        need(code == "0" or bool(name), "empty assigned root net")
        declared[code] = name
    need(len(set(declared.values())) == len(declared), "duplicate root net name")

    def pad_net(pad):
        n = one(pad, "net", False)
        if n is None:
            return ""
        if len(n) == 2 and n[1].startswith('"'):
            return val(n[1])  # KiCad 10 native name form
        if len(n) in (2, 3) and n[1].isdigit():
            need(n[1] in declared, f"unknown numeric PCB net code {n[1]}")
            name = declared[n[1]]
            need(len(n) == 2 or val(n[2]) == name, f"numeric PCB net name/code mismatch {n[1]}")
            return name
        raise ConnectivityError("unrecognised pad net expression")

    footprints, pads, uuids = {}, defaultdict(list), set()
    for f in children(root, "footprint"):
        refs = [val(p[2]) for p in children(f, "property") if len(p) >= 3 and val(p[1]) == "Reference"]
        need(len(refs) == 1 and refs[0] and refs[0] not in footprints, f"missing/duplicate PCB reference {refs}")
        ref = refs[0]; attr = one(f, "attr", False)
        footprints[ref] = sorted(val(a) for a in attr[1:]) if attr else []
        for p in children(f, "pad"):
            need(len(p) >= 4, f"malformed pad {ref}")
            number, kind = val(p[1]), val(p[2]); net = pad_net(p)
            uid = one(p, "uuid", False)
            if uid is None:
                uid = one(p, "tstamp", False)
            need(uid is not None and len(uid) == 2 and bool(val(uid[1])), f"missing pad UUID {ref}.{number}")
            identity = val(uid[1]); need(identity not in uuids, f"duplicate pad UUID {identity}"); uuids.add(identity)
            need(bool(number) or not net, f"net assigned to unnumbered pad {ref}")
            pads[(ref, number)].append((kind, net, identity))
    need(bool(footprints) and bool(pads), "empty PCB")
    return Board(footprints, dict(pads))


def source_signature(source):
    return digest({"components": source.components, "nodes": endpoint_rows(source.nodes)})


def inventory_signature(board):
    # No position/rotation/UUID freeze here: placement and legitimate replacement
    # identities are governed separately. Preserve exact terminal multiplicity/type.
    return digest([[r, p, sorted(Counter(x[0] for x in records).items())] for (r, p), records in sorted(board.pads.items())])


def make_contract(source, board, source_only, pcb_only, nc, board_only):
    return {
        "schema": 1, "authority": "S35B-R02 PH07C1 migration connectivity contract; not release authority",
        "source_signature": source_signature(source),
        "native_inventory_signature": inventory_signature(board),
        "source_only": endpoint_rows({k: source.nodes[k] for k in source_only}),
        "pcb_only": key_rows(pcb_only), "nc": endpoint_rows({k: source.nodes[k] for k in nc}),
        "board_only_refs": sorted(board_only),
        "common_endpoint_count": len(source.nodes.keys() & {k for k in board.pads if k[1]}),
        "source_component_count": len(source.components), "source_endpoint_count": len(source.nodes),
        "board_footprint_count": len(board.footprints), "physical_pad_count": sum(map(len, board.pads.values())),
    }


def assess(source, board, contract):
    issues = []
    def verify(condition, message):
        if not condition:
            issues.append(message)
    verify(contract.get("schema") == 1, "CONTRACT_SCHEMA")
    src = source.nodes; native = {k: rows for k, rows in board.pads.items() if k[1]}
    source_only = set(src) - set(native); pcb_only = set(native) - set(src); common = set(src) & set(native)
    expected_source_only = {(r, p): n for r, p, n in contract["source_only"]}
    expected_pcb_only = {tuple(row) for row in contract["pcb_only"]}
    expected_nc = {(r, p): n for r, p, n in contract["nc"]}
    expected_board_only = set(contract["board_only_refs"])
    verify(source_signature(source) == contract["source_signature"], "SOURCE_SIGNATURE_CHANGED")
    verify(inventory_signature(board) == contract["native_inventory_signature"], "PCB_TERMINAL_INVENTORY_CHANGED")
    verify(len(source.components) == contract["source_component_count"] and len(src) == contract["source_endpoint_count"], "SOURCE_COUNT_CHANGED")
    verify(len(board.footprints) == contract["board_footprint_count"] and sum(map(len, board.pads.values())) == contract["physical_pad_count"], "PCB_COUNT_CHANGED")
    verify(len(common) == contract["common_endpoint_count"], "COMMON_ENDPOINT_COUNT_CHANGED")
    verify(source_only == set(expected_source_only), f"SOURCE_ONLY_IDENTITIES_CHANGED missing={key_rows(set(expected_source_only)-source_only)} extra={key_rows(source_only-set(expected_source_only))}")
    verify(pcb_only == expected_pcb_only, f"PCB_ONLY_IDENTITIES_CHANGED missing={key_rows(expected_pcb_only-pcb_only)} extra={key_rows(pcb_only-expected_pcb_only)}")
    verify(set(source.components)-set(board.footprints) == {r for r,p in expected_source_only}, "SOURCE_ONLY_REFERENCE_SET_CHANGED")
    verify(set(board.footprints)-set(source.components) == expected_board_only, "BOARD_ONLY_REFERENCE_SET_CHANGED")
    for k, n in expected_source_only.items():
        c = source.components.get(k[0], {})
        verify(src.get(k) == n and c.get("exclude_from_board") is True and c.get("footprint") == "", f"SOURCE_EXCEPTION_INVALID {k}")
    for k in expected_pcb_only:
        rows = native.get(k, [])
        verify(len(rows) == 1 and rows[0][1] == "", f"PCB_EXCEPTION_INVALID {k}")
    for r in expected_board_only:
        attrs = set(board.footprints.get(r, [])); rows = [(k,p) for k,p in board.pads.items() if k[0] == r]
        verify({"board_only", "exclude_from_bom", "exclude_from_pos_files"} <= attrs and bool(rows) and all(not k[1] and all(x[0] == "np_thru_hole" and not x[1] for x in p) for k,p in rows), f"BOARD_ONLY_MECHANICAL_INVALID {r}")
    actual_nc = {k: src[k] for k in common if disconnected(src[k])}
    verify(actual_nc == expected_nc, "NC_IDENTITY_OR_NAME_CHANGED")
    source_counts, board_counts = Counter(src.values()), Counter(row[1] for rows in native.values() for row in rows)
    for k,n in expected_nc.items():
        rows = native.get(k, [])
        verify(src.get(k) == n and bool(n) and source_counts[n] == 1 and len(rows) == 1 and rows[0][1] == n and board_counts[n] == 1, f"NC_NOT_ISOLATED {k}")
    for k,n in MONO.items():
        verify(src.get(k) == n, f"MONO_SOURCE_BINDING {k} expected {n}")
        verify(bool(native.get(k)) and all(row[1] == n for row in native[k]), f"MONO_PCB_BINDING {k} expected {n}")
    # Exact reviewed aliases are accepted for precisely their three endpoints;
    # also accept the native schematic name if all endpoints use it consistently.
    for n, keys in ALIAS_ENDPOINTS.items():
        verify({k for k in common if src[k] == n} == keys, f"ALIAS_ENDPOINT_SET_CHANGED {n}")
    s2p, p2s = defaultdict(set), defaultdict(set)
    for k in sorted(common):
        n = src[k]; names = {row[1] for row in native[k]}
        verify(len(names) == 1, f"CONFLICTING_DUPLICATE_PAD_NET {k}")
        if disconnected(n):
            continue
        expected = {n}
        if k in ALIAS_ENDPOINTS.get(n, set()):
            expected.add(ALIASES[n])
        for q in sorted(names):
            if disconnected(q):
                issues.append(f"SOURCE_BOUND_PCB_UNBOUND {k} expected {n}")
                continue
            verify(q in expected, f"NET_NAME_MISMATCH {k} source={n} pcb={q}")
            s2p[n].add(q); p2s[q].add(n)
    splits = {n: sorted(v) for n,v in sorted(s2p.items()) if len(v)>1}
    merges = {n: sorted(v) for n,v in sorted(p2s.items()) if len(v)>1}
    verify(not splits, f"SOURCE_NET_SPLIT {splits}")
    verify(not merges, f"PCB_NET_MERGE {merges}")
    return {"classification": "SUCCESSOR_LOGICAL_CONNECTIVITY_ONLY_NOT_FOR_FABRICATION",
            "passed": not issues, "issues": issues, "common_endpoints": len(common),
            "source_only": len(source_only), "pcb_only": len(pcb_only), "intentional_nc": len(actual_nc),
            "source_net_splits": splits, "pcb_net_merges": merges, "holds": dict(HOLDS),
            "physical_shorts_closed": False}


def audit_files(source_xml, board_path, contract_path=CONTRACT):
    contract = json.loads(Path(contract_path).read_text(encoding="utf-8"))
    source = read_source(source_xml); board = read_board(board_path)
    report = assess(source, board, contract)
    report.update(source_xml_sha256=sha256(source_xml), board_sha256=sha256(board_path), contract_sha256=sha256(contract_path))
    if report["board_sha256"] == PRODUCTION_SHA256:
        report["issues"].append("UNCHANGED_PRODUCTION_PCB_NOT_A_SUCCESSOR")
        report["passed"] = False
    return report


def require_parity(source_xml, board_path, contract_path=CONTRACT):
    report = audit_files(source_xml, board_path, contract_path)
    need(report["passed"], "successor connectivity rejected: " + "; ".join(report["issues"]))
    return report


def qualify_successor(board_path, evidence_dir, kicad_cli, contract_path=CONTRACT):
    """Generate live source and export native XML before evaluating a candidate.

    Call from the governed source checkout/worktree. Use a NEW external evidence
    directory; never import/update/overwrite the native PCB. Native DRC and other
    release gates remain independent. The transaction caller authenticates Git.
    """
    from generator.dispatch import build_project_from_model, shellac_builder_registry
    from generator.model.shellac import build_shellac_model
    board_path = Path(board_path).resolve(strict=True)
    evidence_dir = Path(evidence_dir).resolve(); kicad_cli = Path(kicad_cli).resolve(strict=True)
    evidence_dir.mkdir(parents=True, exist_ok=False)
    marker = evidence_dir / "INCOMPLETE.txt"; marker.write_text("Not qualified.\n", encoding="utf-8")
    board_hash = sha256(board_path)
    version = subprocess.run([str(kicad_cli), "version"], capture_output=True, text=True, timeout=60, check=True)
    need(re.search(r"\b10\.0\.7\b", version.stdout) is not None, "unexpected KiCad toolchain")
    generated = evidence_dir / "generated"; generated.mkdir()
    results = build_project_from_model(build_shellac_model(), shellac_builder_registry(), out_dir=generated, project_name="ProjectShellac")
    need(bool(results), "empty live model generation")
    root = generated / "ProjectShellac.kicad_sch"; xml = evidence_dir / "native_netlist.xml"
    need(root.is_file(), "missing freshly generated root schematic")
    result = subprocess.run([str(kicad_cli), "sch", "export", "netlist", "--format", "kicadxml", "-o", str(xml), str(root)], cwd=generated, capture_output=True, text=True, timeout=300)
    (evidence_dir / "native_netlist.log").write_text(result.stdout + "\n" + result.stderr, encoding="utf-8")
    need(result.returncode == 0 and xml.is_file(), "native XML export failed")
    report = audit_files(xml, board_path, contract_path)
    need(sha256(board_path) == board_hash, "PCB bytes changed during gate")
    report["kicad_version"] = version.stdout.strip()
    report["fresh_source_export"] = True
    report["generated_source_signature"] = source_signature(read_source(xml))
    (evidence_dir / "CONNECTIVITY_REPORT.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    need(report["passed"], "successor connectivity rejected; see CONNECTIVITY_REPORT.json")
    marker.unlink()
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--board", required=True, type=Path)
    parser.add_argument("--evidence-dir", required=True, type=Path)
    parser.add_argument("--kicad-cli", required=True, type=Path)
    args = parser.parse_args()
    report = qualify_successor(args.board, args.evidence_dir, args.kicad_cli)
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
