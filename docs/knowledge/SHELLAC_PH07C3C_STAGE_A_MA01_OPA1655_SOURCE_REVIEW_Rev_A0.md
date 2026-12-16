# Shellac — PH07C3C Stage A MA-01 OPA1655 source and static composition review

**Revision:** A0, 15 December 2026  
**Status:** MA-01 REVIEW ACCEPTED / CONTROLLED UNQUALIFIED CANDIDATE / MODEL ADEQUACY OPEN / NOT FOR FABRICATION

The user explicitly accepted the MA-01 engineering review and instructed continuation. This is a documentation-only checkpoint consolidating that accepted review, not model substitution, electrical qualification, or numerical PCB authority. Preserve the accepted SCH101 measurement-boundary, numerical reconciliation Rev A1, cumulative functional standard and source/model applicability review Rev A0 unchanged.

## 1. Evidence authority

Repository `CGShepherd/Shellac`, branch `feature/s35b-r02-seven-control-implementation`; pre-transaction HEAD `0b710fd4c0654909824898e114f1abf6cc074e20`, parent `4379d289d15d8d268de2fa471dbf7194dc59b1b6`. Working-state blob `30eb9b0555a170af810fe5eea4c577546766e554`, raw SHA-256 `2b6e14edbaf96cddb77fb5273ef69c4fa8da47a2ef11637fefd3a4ed3179e044`. Previous review blob `755eb4346367c51e1e922bee15821125970379ba`, SHA-256 `70f126eb5954260c7858b06a3cc7b1609c800f7d4b23be135171df6e1f539bd1`.

Previous checkpoint archive `S35B_R02_PH07C3C_STAGE_A_SCH101_MODEL_APPLICABILITY_CHECKPOINT_20261215T212616790995Z`, manifest SHA-256 `67ffb04d78ba0ba55ebd257e5b817370c77c14c6686f34cadc3d3691cc838f5c`. Inherited local 847 passed in 47.08 s, exact-HEAD remote CI run 49651567555/job 152925491815, 847 passed in 49.19 s, nine steps successful. Previous accepted count 327 payload occurrences / 29 archives. These are inherited, not new qualification.

MA-01 portable archive `S35B_R02_PH07C3C_STAGE_A_MA01_20261215T214458220801Z.zip` SHA-256 `8d474c87f8fe6955c27780eed42c4a474d402efa51c515b0a55f854df6f40781`; manifest SHA-256 `ce3f795679840de2fec1654a4d2e9e1e5d63bec483738396317e7a3eed6fe9de`; report `ma01_report.json` 87,833 bytes, SHA-256 `3d36c52c542f38a05eecbac33716833f1b08e066b9daa44f356745051cf8324d`; acquisition worker SHA-256 `9327d74923e17ea58b37e6ca963f7dcde6c7ba18a47048114d3cdcca6776bb76`. Exact two ZIP entries, strict JSON, payload hash and CRC, 27 source pins and six raw authority pins, no raw vendor source in portable archive. Independent review count 329 / 30 includes report and ZIP wrapper. Checkpoint archives the acquisition worker as additional project-authored recoverability evidence (not previously counted), plus six other new payload occurrences; the already-counted MA-01 wrapper is not counted again. Projected count following independent publication authentication: 336 / 31. No manufacturer payload counted.

## 2. Candidate source authority — MA01-D01/D02/D09

TI OPA1655 PSpice Rev A distribution SBOMC44A, requested `https://www.ti.com/lit/zip/SBOMC44`, manufacturer listing `https://www.ti.com/product/OPA1655`; report records HTTPS TI final endpoint and retrieval 2026-12-15T21:44:58.418218+00:00. Archive 31,672 bytes SHA-256 `17655e1722818ab57c836f52037f707a9940a4aa2b005ca423c0d414bda7b83e`; member `OPA1655.LIB`, 17,953 bytes SHA-256 `d173ffa5276403e18fcf791ddd310b4390158b7a5ca779be851741d8a4d463c9`. Header date 14 June 2022, Final 1.4, datasheet SBOS901B revised December 2021. Five-terminal order IN+, IN-, VCC, VEE, OUT. Distribution revision and model version are separate. HTTPS and first-observed hash are not manufacturer-published checksum or signature verification. Archive contains a LIBsig member; no signature verification is claimed.

Private local cache `ShellacVendorLocal/S35B_R02_PH07C3C_STAGE_A_MA01_20261215T214458220801Z`, originals `SBOMC44_download.zip` and `OPA1655.LIB`. Candidate is unmodified and unqualified. User inadvertently supplied the manufacturer ZIP in Chat, allowing independent byte/inspection replay; it is expressly excluded from governed Git, Dropbox and portable evidence. No further vendor uploads. Redistribution NOT_APPROVED. Retain exact existing OPA1656 member `9847ed60c62e792ee6f1c84899278a3c11ce71a6d21804bdd88f51199f1ba055`, OPA161x member `c86df5d4b2d26ec196c0a6158a61004a6747aec5440fcc2031674ad62a448ef7` and LT5400 full library `f2c8ec58c2573983a8211393f7bcd27792769155b9ecf494ad027155b3e1d553`. No model updates, rewriting, substitute approval or custom development. Existing two op-amp vendor bodies remain local; their comparison evidence is derived local inspection, not independent human assurance.

## 3. Static review — MA01-D03/D04/D05/D06

| Metric | OPA1655 | OPA1656 | OPA1612 (OPA161x) |
|---|---:|---:|---:|
| Global subcircuits | 26 | 26 | 26 |
| Local .MODEL declarations | 8 | 8 | 9 |
| Global .MODEL declarations | 0 | 0 | 0 |
| X instances | 28 | 28 | 28 |
| Unresolved X references | 0 | 0 | 0 |
| External dependencies | 0 | 0 | 0 |
| Main active statements | 206 | 206 | 191 |

78 distinct global subcircuit identities. Each of OPA1655/OPA1656, OPA1655/OPA1612, OPA1656/OPA1612 has zero shared global subcircuit names; six shared local model names, 14 declaration-pair overlaps, ten equal and four differing normalised definitions. Aggregate 42 overlaps (30 equal, 12 differing), all local. Static global namespace check PASS; actual local scope isolation OPEN. Do not rename models unless demonstrated necessary. This lexical inspection does not fully resolve .MODEL references, function/parameter semantics, simulator elaboration or behaviour.

OPA1655 and OPA1656 each have 206 main active statements, 101 resistors, 36 capacitors, 29 E/G controlled sources and 28 X instances. Normalisation of whitespace, case and principal device-name token yields 176 equal statements and 30 in replacement regions per model (85.44% textual correspondence); not equal bodies and not an electrical similarity metric. Helper-name and parameter differences remain possible; no surrogate equivalence or invalidation of historical evidence implied. Manufacturer coverage includes bias/offset, noise, CMRR/PSRR, high-frequency gain, slew and overload-related mechanisms; presence/intended scope is not quantitative verification.

Reporting semantics defect: all three reports have `declared_interface_matches_controlled: false` because the optional explicit expected-pins argument was not supplied, while `legacy_five_port_order_match: true` records the actual order comparison. Not a detected mismatch. Retain original worker/report bytes, distinguish NOT_PERFORMED from FAIL in future reporting; no acquisition rerun. Checkpoint may explicitly check the declared five-port sequence against the controlled expectation without altering original report.

## 4. Accepted MA-02 scope — MA01-D07/D08

MA-02A next, only after independent checkpoint authentication. A1 isolated OPA1655, A2 isolated OPA1656, A3 isolated OPA1612, A4 all three normal include order, A5 all three reversed include order; same corresponding electrical fixture conditions. Compare operating point and complex AC outputs per device across isolated/composed cases, not process exit alone. Define numerical comparison tolerances, frequency grid, observables and diagnostic limits in the bounded fixture proposal before execution; these are investigation thresholds, not binding PCB allocations. Test LTspice local model scope and order dependence without vendor modifications.

MA-02B: at nominal +/-17 V, check bias and offset (input currents, output offset, rail currents), complex closed-loop differential and common-mode response, input differential/common-mode admittance, output impedance, frequency gain/phase, against manufacturer conditions and typical versus guaranteed data. Distinguish model suitability for a defined comparison from general physical accuracy.

MA-02C: no receiver vs actual first SCH103 OPA1612 LF stage and its feedback network; calculate complex input admittance I_IN/V_IN. Preserve direct PRE_EQ boundary and actual receiver topology; no arbitrary termination. Physical interconnect parasitics deferred. No simplified equivalent until supported.

MA-02D deferred to required decisions: voltage/current noise before RUN09, clipping/recovery before RUN08, stability and capacitive-load behaviour before stability allocation, PSRR/rail modulation before RUN13/14 reliance, temperature and parameter correlation before relevant worst-case conclusions. Apply GC-01 proportionate analysis; no comprehensive unneeded simulation. No MA-02 simulation in this checkpoint.

MA-03 remains the previously accepted eight-case converter/EP9/receiver factorial discrimination, DEFAULT and nominal +/-17 V, with complex DM/CM outputs and fixed boundaries. Subsequent justified LOW/HIGH and separate current-condition sensitivity before any allocation. No new criteria, gap closure or substitution.

## 5. Retained obligations — MA01-D10

SA-01/02 historical interpretation only; SA-03..10 OPEN. 13 numerical gaps and six whole-board risks OPEN; NA-11 documentary-only closure unchanged. Preserve all functional, mechanical, screening, connectivity, serviceability, test-point, one-off recoverability, DFM and independent assurance obligations from preceding cumulative authorities. No changes to generator, schematic, selected components, BOM, PCB, screening, placement, stack-up, routing, simulation libraries or vendor originals. No release permissions: final routing FALSE, layout freeze FALSE, BOM freeze FALSE, manufacturing release FALSE. Standard Chat only. One next bounded transaction MA-02A after independent Git, Dropbox and exact-HEAD CI authentication.
