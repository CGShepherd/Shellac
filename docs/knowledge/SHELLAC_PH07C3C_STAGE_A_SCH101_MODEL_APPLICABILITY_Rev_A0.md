# Shellac — PH07C3C Stage A SCH101 source/model applicability preflight review

**Revision:** A0, 15 December 2026  
**Status:** PREFLIGHT REVIEW ACCEPTED / MODEL ADEQUACY OPEN / NOT FOR FABRICATION / NO PCB ALLOCATION

The user explicitly accepted the preflight review and instructed continuation. This record consolidates the accepted review and the MA-01 through MA-03 investigation sequence; it is a documentary checkpoint, not verbatim chat transcription, model substitution approval, numerical authority or design change. The next transaction is MA-01 only, after independent checkpoint authentication and exact-HEAD CI. Retain accepted Stage A measurement-boundary Rev A0, numerical reconciliation Rev A1, and cumulative whole-board functional standard unchanged.

## 1. Evidence and provenance

Repository `CGShepherd/Shellac`, branch `feature/s35b-r02-seven-control-implementation`, pre-transaction HEAD `4379d289d15d8d268de2fa471dbf7194dc59b1b6`, parent `60bc604346702096b07eb9d3481f563399993d7c`. The live branch was independently identical at review. Stage A accepted working-state raw SHA-256 `0D6F18ACFB48B3EF67520101D9C4BCD209F4AD68356F0FC375B97CE3099ED3BF`; measurement-boundary raw SHA-256 `58E335A18E2F3AA5FA644BDA2B400FD74E2B9B3E594C65A9DF81044D22AA82AD`; original boundary proposal suffix `F39BC877B5E0221ED28C27E63FDEBF768C20511FEE64EBAE0EDA7893350072A9`.

Preflight `S35B_R02_PH07C3C_STAGE_A_SCH101_MODEL_APPLICABILITY_PREFLIGHT_20261215T203420478215Z.zip`:
- ZIP SHA-256 `11760ED887514E74DE9B2D24806109AF3D47E4B195510412B73D900C1293F550`.
- Manifest SHA-256 `44DB530758590E8C8361D906A27B812FDDFC0F6D0816323B6AFA1542D0871ADA`.
- Worker SHA-256 `745A6CC9F33E25AC4CBF3899FCD1F2876A56875478A752330C9FDA872C71A8C3`.
- Report SHA-256 `73F7DC883A0312AEF9005A02F9D54648005D0C52341823FD52F0DA8E446DAC40`.
- Exact 26 manifest-listed payloads, 25 pinned project source blobs, 701,076 source bytes, five raw pins, three supplemental libraries, strict JSON, exact ZIP scope and source-record bijection. Inherited 294 payload occurrences across 27 archives; authenticated preflight adds 26 plus its ZIP wrapper, giving 321 across 28. Count the original preflight wrapper only once when it is copied into this checkpoint.
- Local vendor inspection is user-executed evidence. Vendor originals are deliberately absent from the portable package. Report metadata and project source provenance were authenticated in Chat; the vendor bytes were not independently re-inspected in Chat. No formal independent human design assurance, new simulation or hardware measurement. No acquisition performed. Prior exact-HEAD CI run 49401445995/job 152052083272, 847 passed in 33.53 s, nine successful steps; prior local regression 847 passed in 105.70 s. These are inherited, not new qualification.

Supplemental Git pins: `simulation/models/qualification/sch101_sch103_ae066.lib` = `7b8237dcca24c314bc8c3264dfd887aba0705262`; `simulation/models/wrappers/lt5400_7_shellac.lib` = `a630e1e65b9d761687f55c65ac03de88ecba20e8`; `simulation/models/integrated/shellac_top_ae065.lib` = `710dd19d1ab4263e248571fb7cb8fa0f2acab3c3`. Raw hashes are recorded in the preflight manifest/report.

## 2. SA-04 — LT5400 EP9

The installed library SHA-256 `f2c8ec58c2573983a8211393f7bcd27792769155b9ecf494ad027155b3e1d553` matches AE-064; selected LT5400-7 extraction matches `259c543f774e7467ebf522c3345e6b7bfccdf35ce43d2373355d0b2b5d183671` using LF with final EOL. Selected subcircuit: nine terminals, four resistors, 14 capacitors, eight capacitors directly attached to terminal 9, no resistive EP9 attachment, no unclassified active statements and no external includes. Static connectivity is established within local inspection scope. The wrapper passes pin 9 unchanged; historical AE-065/066 use NC101, current generator uses quiet 0VA. This is an electrical modelling discrepancy under AC excitation. In an isolated capacitive star the floating pad voltage is sum(C_i V_i)/sum(C_i), and eliminating the floating node yields mutual capacitance C_i C_j/sum(C_k); grounding the pad ideally instead makes these capacitances shunts to reference. This derivation is not extracted numerical vendor data. ADI 5400fc guidance supports the existing physical bond. Preserve LT5400BIMS8E-7#PBF and quiet 0VA; reuse the existing vendor model with bonded EP9 in a new qualification fixture and floating EP9 as comparator. No replacement macro-model. Actual bond impedance, real package parasitics and uncertainty, B-grade mismatch, CMRR and quantitative gain/phase effect remain open. SA-04 OPEN.

## 3. SA-03 — OPA1655 versus OPA1656

OPA1656 exact local member SHA-256 `9847ed60c62e792ee6f1c84899278a3c11ce71a6d21804bdd88f51199f1ba055`; 17,885 bytes, 26 declared subcircuits, 206 main active statements, 36 capacitors, 101 resistors, 29 E/G sources, 28 X instances, no external includes, controlled five-terminal order. The direct port census leaves 29 statements unclassified. Header revision not established by the token inspection. Markers for noise, finite gain/phase, common-mode, bias/offset, input/output and saturation mechanisms are syntactic indicators only (some only in comments). They do not certify behaviour. Dual package correlation, supply/thermal coupling, stability, CMRR, noise, output impedance, overload and recovery remain unqualified. Historical nominal gain evidence retains its scope.

Current converter U103/U203 is OPA1655; gain legs OPA1656. Legacy models use OPA1656 in all three instances. No OPA1655 candidate found in bounded local search, not proof of machine-wide absence. TI shared family data and separate PSpice distributions SBOMC44A / SBOMAW6C motivate targeted acquisition of the official OPA1655 distribution. Existing OPA1656 model revision is not inferred from current website listing. Preserve existing OPA1656/OPA1612 exact sources; no update, substitute approval or custom op-amp macro-model. Inspect archive/member provenance, interface and hierarchy, compare helper subcircuit/model namespaces across all three models; do not assume composition from individual smoke tests. SA-03 OPEN.

## 4. SA-10 — legacy integrated model and receiver

OPA1612 (`OPA161x`) exact local member SHA-256 `c86df5d4b2d26ec196c0a6158a61004a6747aec5440fcc2031674ad62a448ef7`; 17,278 bytes, 26 declared subcircuits, 191 main active statements, 33 capacitors, 28 X instances, no external includes; five-terminal mapping matches. Static inspection is not receiver admittance qualification.

Current PRE_EQ_L/R drives SCH103 LF non-inverting input U301/U351 directly, TP301/TP351 on the net, no intentional lumped termination or input coupling capacitor. Separate converter LT5400 internal feedback load, OPA1612 receiver input, and physical trace/testpoint/package parasitics. Preserve receiver feedback network; effective input admittance can depend on differential/common-mode impedance and closed-loop response. No arbitrary resistor or fixed capacitor substitution without evidence. Historical AE-066 RUN02 is unloaded at ±18 V, parameterised gain and ideal card capacitance; AE-076A RUN00 at ideal ±17 V uses legacy DEFAULT-only SCH101, NC101, OPA1656 converter, nominal OPA161x receiver via zero-V series current probes, no physical card/program stubs or local bypass representation. RUN00 retains nominal DC/structural sanity scope; it is not current complete-stage qualification. SA-10 OPEN.

## 5. Accepted proportionate investigation sequence

MA-01: acquire only the official TI OPA1655 model as an unqualified local candidate. Establish source URL/identity, archive and member hashes, model revision if supported, exact interface, dependencies and helper-name compatibility with the exact existing OPA1656/OPA1612 files. No vendor bytes in Git, Dropbox, portable evidence or chat. No silent changes to historical sources or qualification statuses. A namespace conflict is an open finding, not permission to rewrite originals. No SPICE run in MA-01.

MA-02 (separate bounded transaction): targeted model execution/composition, bias and offset, finite gain/phase, explicit DM/CM stimulus, complex SCH103 receiver admittance, voltage/current noise checks as applicable; separate stability and large-signal checks before relying on those domains, consistent with RUN08/09. Model presence is not quantitative validity. No new binding criteria in this review.

MA-03 (separate bounded transaction): controlled 2x2x2 comparison, DEFAULT gain, nominal ±17 V, fixed measurement boundaries and other conditions. Measure complex differential and common-mode conversion, not only CMRR dB, to distinguish interactions and cancellation. All other fixture conditions held constant and recorded. Select a declared SCH103 state when present. No physical PCB parasitic values allocated. Cases:

| Case | Converter | EP9 | SCH103 receiver |
|---:|---|---|---|
| 0 | OPA1656 | Floating | Absent |
| 1 | OPA1655 | Floating | Absent |
| 2 | OPA1656 | Quiet 0VA | Absent |
| 3 | OPA1656 | Floating | Present |
| 4 | OPA1655 | Quiet 0VA | Absent |
| 5 | OPA1655 | Floating | Present |
| 6 | OPA1656 | Quiet 0VA | Present |
| 7 | OPA1655 | Quiet 0VA | Present |

Case 0 is legacy-like at current nominal rails, not reproduction of historical ±18 V RUN02. Case 7 represents nominal current topology, not complete current physical model or qualification. Expand to LOW/HIGH where justified before separate current-condition sensitivity proposal covering all three gain states. Do not repeat 45 historical cases or placement searches absent identified gap. GC-01 analytical bounds first where sufficient; targeted simulation where consequential. No full RUN10 yet. Preserve MB101-02c to loaded MB101-04 as formal stage boundary, intrinsic and installed fixtures separately. MA-02/03 details require separate review based on MA-01 evidence.

## 6. Retained obligations

SA-01/02 remain closed only within historical interpretation; SA-03..10 OPEN. All 13 numerical gaps and six whole-board risks OPEN; NA-11 documentary-only closure unchanged. Preserve all 170 edges, 42 anchors, eight witnesses, 28 masks, TP floors, case 1 and alternate case 8 neither selected, TP503/C5093 gap, eight development supports and four TE columns, seven controls, H802, current production and rollback PCB identities, six/eight and NKK/C&K discrepancies, screening GC-01..03 (including separate permanent lands and no-frame/no-lid, frame-only, complete-can comparisons), R909 sole intended fitted bond, C909/D901/D902 DNP, RUN06 bench and RUN08–14, service/assembly/DFM, independent assurance, lean pack/clean-room and one-off recoverability. Retain existing electrical, mechanical, physical and connectivity obligations in full. No changes to source models, schematic, part selection, PCB, screening, placement, routing or stack-up; no new numerical allocation. Final routing FALSE, layout freeze FALSE, BOM freeze FALSE, manufacturing release FALSE. No vendor model redistribution. Standard Chat only. Next action MA-01 after exact-HEAD remote authentication and CI.
