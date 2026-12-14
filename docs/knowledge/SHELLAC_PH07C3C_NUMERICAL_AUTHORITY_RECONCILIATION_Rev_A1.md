# Governing numerical authority acceptance notice — 14 December 2026

**Status: NUMERICAL_SYSTEM_AUTHORITY_RECONCILIATION_ACCEPTED / PCB ALLOCATIONS UNASSIGNED / NOT FOR FABRICATION.**

The user's instruction to continue following the recommendation to accept Rev A1 and checkpoint it is taken as acceptance of that reviewed proposal. This notice governs the original, verbatim proposal below, including its proposal-only status and future-checkpoint wording. It accepts the register and its evidence-applicability/closure-planning dispositions only: 49 numerical records, all 22 AE-049 sections, 14 tracked gaps (13 open; NA-11 documentary execution-unit interpretation closed only), and the continuity-index semantic review. No new system performance limit, PCB allocation, circuit change or implementation authority. The second-pass review by the same assistant is not formal independent design assurance.

NA-11: AE-069's executed sampled quasi-static boundary is 5 Vrms equivalent (±7.071067812 V DC input samples), not ±5 V peak; ±13 V sweep extent is not a qualification envelope. Do not transfer static results to actual clipping, periodic THD or stability. AE-076A ±17 V results retain their own sampled scope. PRE90 sensitivity is not its clipping threshold. Retain RUN06 bench obligations and RUN08–RUN14 OPEN. Historical narrative and evidence are not rewritten. No new simulation or physical measurement was performed by the review.

AE-049 numerical basis and conditional predicates retained under AE-076D; historical rail/fault conditions remain to be reconciled explicitly, with no relaxation. The accepted whole-board functional standard and its GC-01..03 remain unchanged. All six R-WB risks OPEN. Existing constraints, eight witnesses, service masks, development supports, four TE columns, seven controls, H802, sole intended fitted R909 bond and all outstanding qualification/recoverability obligations remain in force. No screen selection, placement selection, geometry, stack-up, support migration, routing, layout/BOM freeze or manufacturing permission. All four release permissions FALSE.

Original proposal SHA-256: `16177CB623CE3F1C9E9363ED5046944202F4394C3E753696E42D87055DB04628`.

---

# Shellac — PH07C3C numerical system authority and evidence reconciliation

**Revision:** proposed A1 (second-pass verification), 14 December 2026  
**Status:** SECOND-PASS REVIEWED PROPOSAL / NOT ACCEPTED / NOT FOR FABRICATION  
**Baseline:** `CGShepherd/Shellac`, `feature/s35b-r02-seven-control-implementation`, `9dd6118ea1feaed1cd8c628ff12f0e1f4b64f52c`

## 1. Decision and review boundary

The completed functional review establishes what must be considered, not a PCB performance allocation. This proposal reconciles existing numerical qualification criteria and applicability of prior evidence. It does not introduce a limit, select a geometry, alter a topology, close a RUN gate, or change a release permission. The preceding independently authenticated checkpoint is retained, not rerun. The live branch was re-read and matches the pinned HEAD; the connector reports the two expected documentation paths in its commit. No repository or Dropbox write has been performed. No new test, simulation, extraction, or physical measurement is claimed.

The working-state document (2,474 numbered lines in the retrieved representation) and cumulative standard (952 lines) are the reviewed continuity sources. The earlier turn reviewed the cumulative standard and the newer historical sections; the continuation reviewed the older historical sections through the end and revisited earlier placement-history interpretations. This is a semantic review of the continuity index, not an audit of every linked historical payload. Earlier checkpoint authentication of 235 payloads across 24 archives and 847 exact-head CI passes remains inherited. Connector-reported Git blob identities and the prior accepted raw SHA-256 authentication are distinguished; no new local raw-byte SHA-256 replay is asserted.

### Classification vocabulary

- **B** — existing binding engineering qualification criterion within its defined scope; not a released manufacturing specification.
- **P** — preferred objective, review trigger or conditional optimisation criterion; not an unconditional pass/fail limit.
- **C** — controlled configuration, test condition, or methodological requirement; not a performance allocation.
- **H** — historical/superseded configuration or criterion wording; retained provenance, not current authority.
- **D** — demonstrated result within an explicitly stated test/model/native/physical evidence domain.
- **A** — nominal analytical result or illustrative calculation; no hardware or statistical qualification.
- **U** — unresolved numerical authority, applicability, measurement definition, or verification. An unresolved definition must not be replaced by an invented limit.

A record may contain more than one class where a criterion and its preferred objective or evidence boundary coexist. B may identify a conditional binding predicate; its trigger and exception must be preserved. P does not mean that a source-mandated trade study or explicit review may be omitted. Existing hard qualification criteria retain precedence over optimisation. Device absolute maxima are survival boundaries, not recommended operating targets. Physical evidence, simulation, analysis, executable regression, and authority authentication are separate evidence domains.

## 2. Source and precedence reconciliation

AE-076D retains AE-048/049/050 as historical methodology/execution and numerical basis, with no relaxation of performance criteria. Apply AE-076A nominal ±17 V; AE-064 current source identities; AE-074 branch-local DC block; AE-076C/E-B personality implementation; AE-075G 25 Ω/leg typical output semantics and PRE90 discriminator; and later accepted functional clarifications. The current decision index and live release hold govern their own scope; the S14 selected-next specification is a dated snapshot, not proof of current implementation. The accepted whole-board standard governs the interpretation of original proposal text reproduced below its acceptance notices. Historical working-state headings and next-action instructions cannot grant authority.

### Pinned source references

All paths below are relative to the baseline repository; Git blob IDs are connector-reported unless specifically described as inherited. The listed evidence records are the controlled narrative or configuration sources inspected, not a representation that every referenced simulation JSON or external archive was newly replayed.

| Source path | Git blob |
|---|---|
| PROJECT_GUIDANCE.md | 4ffdb4d40f10b220f9a4b80c915f013fde25f956 |
| PROJECT_SHELLAC_WORKING_STATE.md | c6da6855a4063a7018830d74182585e45756ffa6 |
| docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_SCH107_SCH108_SCH109_MECHANICAL_ONLY_WHOLE_BOARD_Rev_A0.md | e8cd11e9b6cdace45dd7b58cc7ac28413c3cc3ee |
| docs/knowledge/ONE_OFF_BUILD_RECOVERABILITY_STANDARD.md | 473ee7446cdaa9aab8028c6aab615dcce75c3e8f |
| docs/specifications/SHELLAC_CURRENT_TECHNICAL_SPEC_Rev_A0.md | 61aa151c8b8f6475b1983f0db0bd4bed3442672e |
| config/decisions/current_spec_manifest.yaml | 604490dfc466b1ce31295b107a176ffb35dd38f9 |
| config/decisions/current_decision_index.yaml | 100f80b073e4c3d5ff26970f8c2601a9f9b50b6c |
| config/decisions/ae076c_cartridge_personality.yaml | 54378e8cd8f65cc4803fd4c28c850e6ad6a4e344 |
| config/decisions/ae076d_qualification_delta.yaml | 99f29b2bc488d49d1cdaa7b5ac0dfbfc014f2497 |
| config/release/ae071_prerouting_hold.yaml | cf5420872f182bdae92bab0dbd3191f8de91733f |
| docs/design_pack/AE-042_SCH101_Pre-SPICE_Interim_Design_Authority_Rev_A0.md | 9f64224eb464aa05b816b4eecaedb4de1093d8cc |
| docs/design_pack/AE-047_System_Headroom_Power_Ground_Pre-SPICE_Reconciliation_Rev_A0.md | 788c893aff9239b7dc005c0ef3be4aeabc312e0d |
| docs/design_pack/AE-048_Shellac_Full_System_SPICE_Qualification_Matrix_Rev_A0.md | 0a68409ec551c8f44d697f12b7c98a939923d5b5 |
| docs/design_pack/AE-049_Shellac_SPICE_Numerical_Acceptance_Criteria_Rev_A0.md | 361b5ed282594bb9c715f2ee08f23878b77a9b83 |
| docs/design_pack/AE-050_Shellac_SPICE_Execution_Package_Rev_A0.md | 8feb810e776d26f33344a02c8d44325fdf5205ad |
| docs/design_pack/AE-064_Cartridge_Behavioural_Model_Qualification_and_Integrated_Source_Gate_Closure_Rev_A0.md | b76a14841332c2dd98bf96d427d8ad09fc27fa0c |
| docs/design_pack/AE-066_Integrated_AC_RUN01_RUN03_and_Infrastructure_Rev_A0.md | 061bbdd9e6ac273799a09f3fdfabaf8d26839a9c |
| docs/design_pack/AE-067_RUN04_DR039_SCH107_LF_Trade_Evidence_Rev_A0.md | 1d21841b11fdb4e92a4696328e3468548b1cda98 |
| docs/design_pack/AE-068_RUN05_SCH104_SCH105_Matrix_Evidence_Rev_A0.md | 0e3188b9b6d6be68a0def6ae8440466644756503 |
| docs/design_pack/AE-069_RUN06_SCH108_Nominal_Output_Evidence_Rev_A0.md | 80faebeba08943cf4cd466174c6e12a17ac2ee88 |
| simulation/scripts/ae069_run06.py | d6223796376448cf33182099f82b5aab565ee9e5 |
| simulation/config/ae069_run06_output.yaml | 42c405f66653275ec53dfb9258f8270733409818 |
| simulation/results/run06_output/ae069_run06.json | d5580e139bfc5cff21eaa2d9617fef9171e21791 |
| simulation/results/ae076a_17v/ae076a_output_pre90_17v.json | 038a2ac5978d92ce0fed835e69f0de8517635ee5 |
| docs/design_pack/AE-070_RUN07_End_to_End_Nominal_Chain_Evidence_Rev_A0.md | 2a9fecf74c59a54929937813c511351d4e49b091 |
| docs/design_pack/AE-073_PSU_Long_Settle_Discriminator_Rev_A0.md | 99a5ee82811e1a83250fc651b0c200822f00e8f3 |
| docs/design_pack/AE-075G_SCH108_Output_Interface_and_PRE90_Compatibility_Reconciliation_Rev_A0.md | b350236ce9d379cac53c11bf4eead150ac82820a |
| simulation/config/ae075g_pre90_output.yaml | 58970e9d1995a661825a96801579f319ab2c5405 |
| docs/design_pack/AE-076A_17V_Rail_Authority_Migration_and_Requalification_Rev_A0.md | d15ad456bbea4b6870d72d585b0933b8d0150414 |
| docs/design_pack/AE-076D_Executable_Authority_and_Qualification_Delta_Reconciliation_Rev_A0.md | 1f3c2090c9456b12b544e56552a7c31388e5e82d |

Inherited raw-byte pins: working-state SHA-256 `3966EBC56DA5B862E50ACE1364126643060E237BC80BAD32A2520DE8DA35EE66`; cumulative standard SHA-256 `E0DB57B5DA0CEA8C702D6984BE21FB97AFCC11513EDC1ECAEC4DFB921F9989A1`. Direct parent `602a6f3e7f30548772ebbed327366e25982a1676` is inherited from the authenticated preceding checkpoint; the live commit connector did not expose a parent field in its response. Prior checkpoint archive `S35B_R02_PH07C3C_WHOLE_BOARD_FUNCTIONAL_AUTHORITY_CHECKPOINT_20261214T200648406267Z`, manifest `183C46199BCBAB052CE27B9A090A9AB354E89C1547535222ECC2C65AAE447733`; prior executed worker `E134CADA64E4E94765AD1A0ED6FEB7C7AA9B1BD09949EEC74740B4820863A534`.

## 3. Numerical requirement and evidence register

Each row retains the source's comparison boundary. All allocations are UNASSIGNED. Source sections refer to AE-049 unless stated. “Owner/gate” identifies the affected function and future verification, not a new release gate. Detailed evidence restrictions in §4 and numerical gaps in §5 apply to every row. This register covers AE-049 §§1–22 and the directly related controlled configuration/application deltas; it is not a claim of exhaustive rediscovery of every historical product requirement or component rating.

| ID | Source | Existing criterion or controlled condition | Class | Applicability, evidence, remaining action / owner |
|---|---|---|---|---|
| NA-R01 | §1 | Precedence: safety/absolute maximum; function; stability; headroom; symmetry/CMRR; response; noise; switching; value engineering | C | No trade against higher criterion. All blocks. |
| NA-R02 | §2 | Absolute RIAA error ≤0.10 dB, 20 Hz–20 kHz relative to 1 kHz; preferred ±0.05 dB; 0.05–0.10 dB warning band | B/P | Loaded terminal-to-balanced output boundary in RUN07; distinguish isolated SCH103 check and intentional rumble transfer. AE-066 nominal true RIAA error 0.008280 dB. RUN10/11 integrated response and bench. WB-03/05/06/07/09. |
| NA-R03 | §2 | RIAA L/R ≤0.10 dB; preferred ≤0.05 dB, 20 Hz–20 kHz | B/P | Equal states and stimulus; nominal symmetry is not tolerance evidence. RUN10/11. WB-07/09. |
| NA-R04 | §3 | Named historical EQ ±0.50 dB, 30 Hz–15 kHz; preferred ±0.25 dB; informative 20 Hz–20 kHz check; explicit documented source exception only | B/P/C | AE-066 nominal worst named error 0.031294 dB. No invented named curve for arbitrary combinations. RUN10/11. WB-03/05/06/09. |
| NA-R05 | §3 | Historical L/R ≤0.25 dB; preferred ≤0.15 dB | B/P | Compare like EQ states; confirm exact tracking band in execution contract rather than silently widen/narrow. RUN10/11. |
| NA-R06 | §3 | Unnamed states valid, monotonic/stable as intended, no unintended resonance/discontinuity; no historical target-error criterion | B/C | All 25 per channel. Interpret monotonicity relative to intended transfer; do not reject intentional composite shape. AE-066 nominal only. |
| NA-R07 | §4 | LOW 14, DEFAULT 18, HIGH 22 dB; absolute gain error ≤0.10 dB | B | SCH101 differential input/output at defined gain-test reference; historical RUN02 1 kHz gains 13.9372/18.0209/21.9780 dB. Current topology and conditions must be used. RUN10/11. |
| NA-R08 | §4 | Gain L/R mismatch ≤0.10 dB, preferred ≤0.05 dB | B/P | Ratio/contact/thermal tracking. RUN10/11. WB-05/07/09. |
| NA-R09 | §5, SCH101 clarification | 47.4 kΩ internal differential nominal, ±2% unless cartridge-specific tighter requirement; mismatch contribution ≤0.05 dB in-band | B/P | 23.7 kΩ each leg; approximately 47.6 kΩ cartridge-interface DC incl. 100 Ω each leg. Mismatch criterion source says 'should'; preserve as design requirement/objective, not unreviewed hard-limit upgrade. Frequency-dependent cartridge impedance distinct. RUN01/10. |
| NA-R10 | §5, AE-076C/E-B | BASE/+47/+100 pF differential service states; fixed 47 pF each leg to CHASSIS; 100 Ω each signal leg | C | Actual H120/H220 paired card parasitics open. Card states not universally suitable. No card BASE; audio path not through card. RUN01/10. |
| NA-R11 | §5 | Unintended peaking ≤+1.0 dB below 20 kHz; ≤+2.0 dB below 50 kHz unless documented cartridge/load exception | B | AE-066 45 cases, AT within 100–200 pF bookkeeping envelope passed; nominal Grado 78C BASE/100 pF passes lower-band criterion; extended R-L-only finding OPEN, not waived. RUN10/source-model or measurement. WB-03/06/07/SCR-01. |
| NA-R12 | §6, AE-042 | Complete SCH101 CMRR ≥70 dB 20 Hz–1 kHz; ≥60 dB at 20 kHz; preferred ≥75 dB midband | B/P | Source/common-mode stimulus and normalization must be defined. AE-066 nominal 120.90/118.45/96.08 dB at 20 Hz/1 kHz/20 kHz; AE-075B network-only 84.44 dB separate. No interpolation into invented midband hard limit. RUN10/11. WB-03/06/07/SCR-01. |
| NA-R13 | §7, SCH107 clarification | Fourth-order Butterworth nominal 15 Hz; half-power cutoff 15 Hz ±5% | B/C | Integrated filter/direct comparison; half-power −3.0102999566 dB reproduction convention. AE-067 15.044700 Hz historical model; accepted nominal ideal 15.041036 Hz. RUN10/11. |
| NA-R14 | §7 | Filter response at 20 Hz ≥−0.60 dB, 30 Hz ≥−0.10 dB, 10 Hz ≤−13.5 dB, 5 Hz ≤−36 dB | B | Integrated branch-local DR-039; nominal 20 Hz historical −0.460963 dB. Timing tolerance and L/R tracking open. RUN10/11. |
| NA-R15 | §7 | Peaking ≤+0.10 dB above 20 Hz; L/R ≤0.10 dB 10 Hz–20 kHz | B | Not guaranteed by ≤1% corresponding-component matching intent. RUN10/11. |
| NA-R16 | §8 | BYPASS loss at 20 Hz ≤0.20 dB maximum, preferred ≤0.10 dB; 50 Hz ≤0.05 dB preferred; no unintended LF resonance/interaction | B/P | Selected 1 µF/330 kΩ direct-only branch; AE-067 nominal −0.002524 dB at 20 Hz. Rejected common topology −1.08 dB result is historical, not current failure. RUN09/10/12. |
| NA-R17 | §9 | Equal-input L+R average; absolute insertion error ≤0.10 dB, preferred ≤0.05 dB | B/P | Local matrix boundary; not whole output-chain insertion. AE-068 −0.018608 dB at 1 kHz nominal; RUN07 integrated paired comparison. RUN10. |
| NA-R18 | §9, AE-068 | Mono mean-normalised weighting mismatch ≤0.25%, preferred ≤0.10%; derived pair matching criterion same numbers retained | B/P | Pair matching is not automatically identical to assembled weighting after contact/temperature/finite gain/load effects. Ideal 0.1% opposite corners consume 0.20 percentage points. RUN10/11. |
| NA-R19 | §9 | Direct-path insertion ≤0.01 dB | B | AE-068 local worst 0.000861 dB; measurement boundary needs explicit reconciliation with downstream R511/R521 and finite driver input. RUN10/08. |
| NA-R20 | §§9–10 | No intentional resistive L/R bridge outside D3; stereo separation ≥70 dB at 1 kHz, ≥60 dB at 20 kHz; preferred ≥80 dB at 1 kHz | B/P/C | No invented continuous curve between checkpoints. Exclude deliberate duplication, but assess dormant input separately. AE-068 5 pF lumped bracket 98.02/72.00 dB; not actual switch/PCB capacitance. RUN10/11. WB-02/04/06/07. |
| NA-R21 | §11 | DEFAULT/RIAA A-weighted output noise comfortably below −90 dBu if model supports calculation | P/U | Provisional absolute target, not a qualified universal ceiling; define source termination, load, bandwidth, gain, weighting and hum treatment. RUN09. WB-02/03/04/08/10/SCR-01. |
| NA-R22 | §11 | Comparative integrated 20 Hz–20 kHz output-noise RMS increase >1.0 dB requires explicit benefit if absolute model criterion unavailable | B/C | Comparative value-engineering rule; not an absolute noise budget. RUN09. |
| NA-R23 | §11 | Individual optimisation ≤0.25 dB increase generally acceptable with meaningful benefit; 0.25–0.75 dB trade study; >0.75 dB reject unless compelling benefit | B/P/C | Preserve conditional logic; no stacking multiple allowed increases without system review. Boundary at 0.25 dB overlaps wording, apply review if consequential. RUN09/10. |
| NA-R24 | §12, AE-047/048/050 | Nominal qualified operation ≥3 dB to first clipping; preferred ≥6 dB | B/P | Actual cartridge × gain × EQ × load; node-by-node. HIGH may be restricted; 3.21/6.42 Vrms legacy local severe constants are not universal input limits. RUN08. |
| NA-R25 | §12, AE-050 | Hot-record test no earlier-stage clipping before defined threshold; determine first material clipping every gain/representative EQ; nominal/2×/4× and clipping sweep | B/C/U | Hot-record amplitude and clipping metric definition require current operating envelope. Historical 10 Vrms differential design ceiling retained as design datum; not proven physical loaded clipping. RUN08. |
| NA-R26 | §12 | 10× nominal burst recovery to within 1% in 100 ms unless physically required LF exception documented and judged audibly benign; no absolute maximum exceedance | B/C | No blanket extension based on RUN04 internal settling. RUN08/12. |
| NA-R27 | §13 | RUN XLR differential DC ≤25 mV, preferred ≤10 mV; common-mode ≤250 mV, preferred ≤100 mV; no downstream saturation | B/P | Define VDM=V+−V−, VCM=(V++V−)/2 against declared reference. AE-069 model DC pass only. RUN08/12/13/bench. |
| NA-R28 | §14 | With MUTE differential XLR transient ≤250 mV peak, preferred ≤100 mV | B/P | Actual load, contact BBM/bounce and pole skew; mute cannot protect upstream. RUN12. |
| NA-R29 | §14 | Live switching: no saturation or instability; ≤1 V peak preferred; >1 V requires review | B/P/C | Not an unconditional 1 V maximum; normal MUTE-change-RUN preserved. RUN12. |
| NA-R30 | §14 | Matrix/mute settling within 1% in 100 ms except documented DR-039 LF transient | B | Define stimulus and settling observable, including zero-input cases; no generic exception. RUN12. |
| NA-R31 | §15 | Normal balanced loads 100k/20k/10kΩ; differential gain variation ≤0.10 dB; no oscillation; peaking ≤0.10 dB 20 Hz–20 kHz | B/C | AE-069 historical 0.038809 dB gain variation/0.000419 dB peaking; load/cable stability and periodic THD not closed. RUN06 bench and RUN08/10. |
| NA-R32 | §15 | 600 Ω stress stable; record droop and distortion; normal performance not required if outside product requirement | B/C | AE-069 −0.6880…−0.6873 dB modeled droop; quasi-static harmonic estimate ≠ periodic THD. No absolute THD number assigned here. RUN06 bench. |
| NA-R33 | AE-075G/config, AE-076A | PRE90 2 kΩ balanced, insertion loss vs 100 kΩ ≤0.30 dB; peaking ≤0.10 dB; 100/500/2000 pF per-leg model cable brackets | B/C | Separate from normal load set. Targeted ±17 V requalification 0.209239 dB worst loss; prior ±18 V peak 0.000409 dB. Model-only, retain actual cable/stability/high-level bench. |
| NA-R34 | AE-075G/076A, SCH108 clarification | PRE90 published 9.3 Vrms sensitivity at 0 dB; 10 Vrms Shellac differential design ceiling; 25 Ω/leg, 50 Ω differential typical | C/U | Sensitivity not clipping limit, ceiling not open-circuit redefinition, typical impedances not independent tolerances. Current model high output 9.071872 Vrms; 0.2157 dB to sensitivity. RUN08/10/commissioning. |
| NA-R35 | §16, AE-076A/D | ±17 V current nominal; historical ±17.5…±18.5 V primary sweep around ±18 V not current envelope | C/H/U | Actual band, extrema and asymmetric corners OPEN. Do not simply translate historical band. RUN13. |
| NA-R36 | §16 | Rail-induced gain change ≤0.05 dB; RIAA response change ≤0.02 dB; no stability change/material DC offset increase | B/U | Retain performance criteria; sweep condition and 'material' DC definition open. RUN13. WB-04/09. |
| NA-R37 | §16 | At least ±0.5 V mismatch test in AE-049; common-mode and distortion acceptable | C/U | Retain existing test predicate without relaxation; reconcile exact convention, safe current range and pass/fail observables. Any changed predicate requires explicit authority. No claim that ±0.5 V is the current maximum allowed mismatch. RUN13. |
| NA-R38 | §17 | 100 Hz representative rail ripple; output artefact ≥80 dB below nominal 1 kHz reference where model supports comparison; at minimum no visible gain modulation, rectified DC shift or instability | P/B/U | Ripple amplitude/phase, reference, measurement bandwidth and qualitative predicate resolution OPEN. RUN13/RUN09. WB-04/08. |
| NA-R39 | §18 | Powered/unpowered mandatory; no THAT1646 pin or any IC rail above actual absolute maximum; clamp pulse/energy and regulator reverse limits; no electrolytic reverse/overvoltage or unsafe component dissipation | B | Nonideal supply, actual S1G, stored charge and feed current separately. No generic 1N4004 model transfer. RUN14. WB-04/11. |
| NA-R40 | §18 | AE-049 legacy +18 V context: ≤19 V preferred rail peak; >19 V explicit margin review; ≥20 V presumptive fail unless all connected-device limits prove safety | P/B/C/H/U | Preserve the review and presumptive-failure predicates without waiver until expressly reconciled. Do not treat 19 V or 20 V as a safe current rail limit or automatically translate them by 1 V. Actual absolute maxima and recommended operating envelope take precedence. RUN14. |
| NA-R41 | §19 | No sustained oscillation; ≥45° phase/≥6 dB gain margin where obtainable; ringing monotonically decays or demonstrably benign; alternative transient/load/cap sweep plus bench if model inadequate | B/P/C | Numerical loop-margin wording 'should' and conditional method retained; not a substitute for actual integrated stability. RUN06/08/10/12/13. WB-01/03/05/06. |
| NA-R42 | §20 | Sensitivity before component tolerance selection; loosen absolute tolerances only with margin; matching/low TCR and hand-selection only where justified; no premium for insensitive values | C | AE-049 A/B/C tolerance categories distinct from layout terminal A/B/C/D sensitivity. RUN10. |
| NA-R43 | §21, AE-050 | Selected high-leverage Monte Carlo ≥1000 runs where practical; zero Cat-A safety/function failures; ≥99% should meet performance; tail failures explained and controlled | B/P/C | Not a replacement for deterministic safety/worst-case bounds, or proof of production yield. Do not Monte Carlo every state. RUN11. |
| NA-R44 | §22 | Bench correlation minimum gain, RIAA, representative historical EQ, noise, rumble, mono balance, crosstalk, mute/matrix transient, DC, load stability | C | Mandatory correlation; no fabrication release inferred. Add already retained periodic THD, PSU/grounding and specific physical obligations. |
| NA-R45 | AE-064/066, AE-076D | Grado Prestige 78C primary 475 Ω/45 mH, 5 mV nominal at 1 kHz/5 cm/s; AT-VM95SP secondary/compatibility 485 Ω/550 mH, 2.7 mV nominal, 100–200 pF recommended; Gold/8MZ 660 Ω/50 mH non-gating LP model | C/U | Controlled behavioural values, not actual HF acoustic or common-mode model. Older Grado 78E name/co-equal intent not current execution authority. 50/100/150/200/300 pF historical sweep not a blanket permitted cable envelope. RUN01/08/09/10. |
| NA-R46 | AE-076A/073, SCH106/109 clarifications | ±17 V nominal; 470 µF/rail entry reservoir, 22 kΩ bleeds, retained 8.2 kΩ 1% LED resistors with 2.4 V design Vf | C/A | LED 1.780488 mA nominal, BOM 1.9 mA annotation debt. 81.35 mA typical idle estimate and 51.5/103 mA test loads planning only. PSU thermal/dropout/current/transient capability OPEN. RUN13/14. |
| NA-R47 | accepted standard, release hold | Sole intended fitted R909 0 Ω 0VA–CHASSIS; C909/D901/D902 DNP; local XLR pin1/shell to CHASSIS; no local 0VA bond | C | Historical alternate-bond options not authorised; chassis/PE safety integrity separate. No new bond. RUN13/14/installed continuity and RF/EMC. |
| NA-R48 | AE-069 execution YAML/runner, AE-076A results | Local quasi-static compression fraction ≤0.01 relative to local low-level transfer | C/D | Historical execution predicate, not a universal first-clipping or THD definition. AE-069 sampled 0.321/3.21/5 Vrms equivalent amplitudes; AE-076A targeted high-state sample 4.66 Vrms. RUN08 must define integrated first material clipping and recovery. |
| NA-R49 | AE-069 execution YAML | Historical transient diagnostic late peak-to-peak fraction maximum 0.01; 10 mV step, 50 ns edge, 2 nF cable per leg, 70–90 µs late window | C/U | Retain diagnostic conditions and nonreproducibility; no claim of complete transient-stability pass, no new general ringing criterion. RUN06 bench and RUN10 model adequacy. |

## 4. Demonstrated evidence applicability ledger

All 'PASS' classifications below refer to the stated domain only. Prior historical investigations remain closed within their tested scope. Where design-driving use requires current model input or detailed result identity, retrieve the exact relevant structured payload rather than repeat a complete run indiscriminately.

| Evidence | Class and scope | Not established / next use |
|---|---|---|
| AE-064 cartridge smoke | D: model execution and R-L Thevenin terminal magnitude agreement at 1/20 kHz into 47.4 kΩ | Acoustic/HF response, magnetic nonlinearity, body isolation or actual common-mode source. |
| AE-066 RUN01 | D: 45 historical source/cable/service cases; partial Grado extended-band OPEN | Current mated-card parasitics, universal cable/card suitability. |
| AE-066 RUN02 | D: historical nominal gain/CMRR model, ±18 V campaign | Complete current tolerance/CMRR; network-only 84.44 dB not full-stage floor. |
| AE-066 RUN03 | D: nominal all 25 EQ states, 0.001118 dB model/analytical agreement; 0.008280 dB true RIAA; 0.031294 dB worst named error | Actual timing tolerance, parasitics, thermal tracking, unequal stereo switching, overload. |
| AE-067 RUN04 | D: historical branch-local selection; 15.044700 Hz cutoff, −0.460963 dB at 20 Hz, −0.002524 dB bypass; 3.788 mV internal selector peak; 1.592235 s internal step settling | Not balanced-output switching; full noise/tolerance/installed correlation. Selected topology implemented by AE-074; alternatives remain rejected. |
| AE-068 RUN05 | D: historical steady-state matrix, 0.000861 dB direct, −0.018608 dB mono, 5 pF bracket 98.02/72.00 dB separation | Actual contact, off-capacitance, timing/BBM, tolerance; no 5 pF allocation or switch spec. |
| P14 TE sample | D: user-reported static progression and isolation, approximately 0.15 Ω two-wire reading | Dynamic BBM, calibrated contact resistance, installed operating stress. No need to repeat static sequence without contradictory evidence. |
| AE-069 RUN06 | D: historical nominal AC/DC/quasi-static/HF small-signal model domains. 600 Ω harmonic estimate explicitly quasi-static. Vendor detailed ferrite model 1 MHz–3 GHz small-signal zero DC bias only | No periodic large-signal THD, reproducible transient load stability or true clipping. Actual ferrite selection open. NA-11 execution-unit ambiguity resolved by the pinned runner, YAML and JSON: 5 Vrms equivalent sinusoidal amplitude is sampled at ±7.071067812 V DC, not ±5 V DC. Narrative inconsistency retained as historical provenance; finite sampled quasi-static model validity only. |
| AE-070 RUN07 | D: historical nominal representative integrated AC; loaded cartridge terminal-to-XLR replay and EMF-to-XLR separately; phase sidecar | THAT1646 surrogate cannot prove DC, common-mode, noise, stability, THD, overload, switching or fault. Nominal L/R ≠ tolerance. |
| AE-073 PSU | D: long-settle model resolves false 400 ms ceiling; target-17 late +16.8434/−16.8045 V, raw ±19.16 V, ~2.3 V mean regulator differential | Powered setpoint/dropout ripple trough/temperature/startup/overshoot not qualified; 2735/2691 Ω investigative values not frozen; no renewed LF353 model search absent discrepancy. |
| AE-075G | D: historical ±18 V 2 kΩ load discriminator; 0.209239 dB loss, high 9.098397 Vrms; source semantics correction | Historical level not current; bench load/cable/high-level and THD retained. |
| AE-076A | D: current nominal ±17 V integrated RUN00 and targeted output requalification; 0.209239 dB loss, 3.9128 dB local severe margin, 9.071872 Vrms high output | Not current full RUN01–07 replay or RUN08–14 closure; not powered PSU evidence or PRE90 actual clipping. |
| Accepted block analytical archives | A: ideal SCH101 contact derivatives, SCH103 ideal EQ, SCH104/105 resistor corners, SCH106 idle/fault examples, SCH107 ideal corners, SCH108 divider/mode conversion, SCH109 fixed Vf | Retain exact accepted clarifications. No residual PCB budgets, actual MPN guarantees, temperature/ageing, current or fault survival claim. |
| PH07C3A/B candidate_07 | D: development-board nominal native/local qualification; 85 DRC findings, zero physical shorts and solder-mask bridges, 490 unrouted MST; 42/42 nominal probe accesses | Not clean DRC, not production or eight-witness native pass, not routed parasitics, not actual assembly clearance. |
| PH07C3C eight selective witnesses | D: exact finite projected marking-conditional compatible cases, retained 170/42 and spacing | No marking waiver, no candidate selected, no actual native/DRC/probe/physical qualification. |
| Whole-board checkpoint | D: documentation/functional coverage and 847-test regression, prior independent exact-head remote CI | Not numerical authority, performance or fabrication. |

## 5. Numerical gaps and proposed closure ownership

The following gaps are review findings, not newly imposed criteria. Classification is a proposed recoverability treatment where design-driving; a specific escape route requires a separate proposal with non-degradation evidence. Installed-only evidence is deferred to its proper separately authorised build/commissioning gate rather than demanded before a prototype can exist.

| ID | Unresolved numerical authority / discriminator | Proposed owner and gate |
|---|---|---|
| NA-01 | Absolute noise, measurement termination/source/gain/load, weighting and integration band; separate coherent hum/RF artefacts and stochastic noise. −90 dBu provisional; no allocation from it alone. | RUN09; design-driving uncertainty CLOSE_BEFORE_FAB; installed correlation after authorised build. |
| NA-02 | Current ±17 V operating and asymmetry envelope, recommended versus absolute ratings, external PSU setpoint/load/temperature/mains/startup. Historical ±18 V band not adopted. | SCH106/PSU RUN13, CLOSE_BEFORE_FAB for design-driving extrema. |
| NA-03 | Qualified cartridge and cable envelope, common-mode/body isolation, self-capacitance/HF model validity, actual H120/H220 card load and matching. | SCH101 RUN01/10; close design-driving parasitics; actual body/isolation bench with no speculative respin. |
| NA-04 | Complete CMRR source and measurement conditions, component/ratio/contact/temperature residuals and coupling allocation; no full system limit assigned to LT5400 or PCB. | SCH101 RUN10/11, WB-03/06/07, CLOSE_BEFORE_FAB. |
| NA-05 | Exact matrix insertion measurement points versus R511/R521 finite THAT1646 load; mono weighting convention and pair vs system criterion. | SCH104/105/108 RUN05 evidence interpretation and RUN10. Resolve before allocation; no gain or resistor change. |
| NA-06 | Loaded 10 Vrms design ceiling versus clipping onset; define hot-record/first material nonlinearity, correlated node amplitudes, actual contact stress, PRE90 sensitivity vs overload. | RUN08; CLOSE_BEFORE_FAB for design-driving envelope, high-level commissioning retained. |
| NA-07 | Ripple amplitude, phase/correlation, reference level, artefact definition, material DC/gain modulation and acceptable common-mode/distortion in rail asymmetry. | RUN13/09; derive from actual PSU conditions. |
| NA-08 | Current fault envelope including specified phantom feed and external stored-charge cases, actual clamps/links/capacitor/regulator pulse and reverse ratings. Legacy 19/20 V review and presumptive-failure predicates preserved pending explicit current-condition reconciliation; neither is a safe current limit. | RUN14; CLOSE_BEFORE_FAB for survival design, no uncontrolled physical fault test. |
| NA-09 | Actual BBM/pole skew/bounce/open-input bias, transient stimulus and settlement; upstream U401 unresolved; NKK/C&K authority discrepancy. | SCH104/105/107/108/109 RUN12/10, CLOSE_BEFORE_FAB for respin drivers. |
| NA-10 | Finite amplifier/load/loop margins; component values/MPNs/temperature and parasitic envelope; distinguish typical data from limits. | RUN06/08/10/12/13. Model adequacy and targeted extraction if consequential. |
| NA-11 | RESOLVED within historical execution-unit scope: AE-069 runner converts 5 Vrms equivalent to ±7.071067812 V DC; YAML and structured results agree. Historical narrative ±5 V wording remains contradictory and is not governing execution-unit evidence. Current ±17 V results retain their own sampled evidence boundary. Physical clipping, large-signal dynamics, temperature/load tolerance and wider model applicability remain OPEN under NA-06/10 and RUN08. | No repeat RUN06 for this unit discrepancy. Preserve historical bytes; retain physical qualification. See §9. |
| NA-12 | No binding THD ceiling or RF/EMC susceptibility/field level identified in the reviewed numerical basis. AE-049 requires stress distortion record, not a THD maximum; other historical requirements may exist. Clarify intended performance/measurement authority rather than invent a number. | RUN06 bench/RUN08 and WB-08/11/SCR; if design-driving close authority before irreversible decisions. |
| NA-13 | EQ historical tracking band and normalization, full-chain replay versus source loading and intentional filter loss; gain/phase measurement semantics in unmatched independent states. | SCH101/103/107 RUN10/11; use AE-070 paired tests and confirm exact run contracts where needed. |
| NA-14 | Screening comparison disturbance and acceptance definition (noise/hum/rejection, common-mode loading, frequency, temperature, return/field/penetration). | SCR-01 WB-02/03/06/07/08/09/11; no-frame/no-lid, frame-only, complete can and land contribution; partitions reserve and SCH103 conditional. CLOSE_BEFORE_FAB if design-driving; no screen hardware or bond selected. |

## 6. Historical semantic disposition

The historical index is not rewritten. Review chronology by evidence scope and governing acceptance, not by the word CURRENT in retained historical paragraphs.

| Working-state range / family | Retain | Superseded, limited or outstanding |
|---|---|---|
| 1–130, functional checkpoints and inventory | 286/286 components, 672/672 terminals, accepted block-local and whole-board rules, exact registers and witnesses | Earlier proposal status, partial counts and next-block instructions historical. No numerical or implementation acceptance. |
| 131–330, selective placement and floorplanning | Finite-domain results, exact accepted deltas, eight witness identities, original rejection evidence | Rejected finite grids are not continuous infeasibility; no repeated broad search; projections and native nominal diagnostics not installed clearance. 0.18 mm is diagnostic, not native netclass rule. Earlier 5 mm L/R minimum/10 mm preference not replacements for retained later 5.976524910 mm and 3.5 mm floors. |
| 331–847, PH07C2 through PH06D/E/F | Qualified local trial lineage; PH07C1 corrected R4002/R4502 both terminals; permanent candidate-bound connectivity guard; native 196-solid identity closure | Candidate_07 isolated rollback; production board still not a qualified successor. Historical physical shorts removed in later candidate only. Remaining marks, footprints, courtyard, native/service/assembly gates retained. No renewed OEM/model acquisition absent gap. |
| 848–1207, PH06C/B, H901, PH05C | Native binding shadow geometry, eight-hole bijection, exact datum registration, later PH05C lid and PH06C extraction evidence | H901 production binding, physical seating/polarisation and FCStd persistence open; historical failed API/registration attempts not new physical failures. Do not impose 0.085 mm model offset on source. |
| 1208–1602, PH05B/PH05 V4/PH04/PH03/PH02 | Eight development supports, four independent TE columns; nominal selected-next screen and interim 220×148 four-hole source; seven controls | Earlier six/three and 17/20/30 mm studies historical. Nine PH05B hits not all real physical collisions; no PH05B lid samples; later evidence scoped. 1.51 mm mechanical substrate separate from 1.60 mm nominal source. Four historical regression failures addressed by PH06B interim audit reconciliation; not a reason to rerun CI repair or assert physical mechanical pass. |
| 1603–1847, R02 implementation, symbols and regression | Source 15-terminal TE and six NKK physical schematic migrations, explicit NCs; TE 1.30 mm development pad and 0.762 mm nominal drill; H802 retained | 1.42 mm P18 pad preserved historical; geometry/DFM and installed mapping not qualified. Production 256-footprint board separate from 263-footprint shadow. BOM NKK vs release C&K discrepancy persists. |
| 1848–1979, P21/P19/P17/P18/P16/P14/S14 | P14 static truth table, correct TE part, source-relative geometry/anti-mirroring, S14 historical selected-next specification | Older CURRENT and 220×140 implementation snapshots historical; later native 220×148 interim authority and selected-next eight/four architecture distinct. No three-post fallback development absent rationale. Approximate physical measurements not manufacturer tolerances. |
| 1980–2269, F7H/F7G | H802 selected lead, authentic source identities, G1 datum and nominal geometry evidence, harness pin contract, R909, historical PR integration | Old six/three support, 17 mm stack, 228×156 handwell, 13.9 mm datum and earlier clearance hypotheses not current limits. H802 service and full physical assembly open. Historical ROUTING_RELEASED quarantined. |
| 2270–2474, interaction/workspace and October history | Standard Chat only, local engineering checkout, recoverability, final block assurance, clean-room pack | Historical instruction sequence superseded; C&K switch text and alternative C909/D901/D902 population not current approval. Older 20/30 mm spacers, three-post keepouts, historical 5 mm etc. not current limits. KiCad toolchain migration evidence remains scoped; no deletion or cleanup authority. |

Specific live contradictions/debt already retained: six/eight support index inconsistency; NKK/C&K source-versus-hold inconsistency; LED 1.9 mA annotation; actual rails and RUN08–14; upstream BBM. NA-11 is now resolved within the historical execution-unit scope; physical applicability remains open. No repeat of the completed RUN06 campaign is justified by this documentary inconsistency. No additional placement/mechanical investigation is justified solely by historical snapshots. The index review obligation can be proposed for closure within this scope, subject to independent review of coverage. No claim that all historical linked source documents have been freshly reread or every numeric value in the project corpus exhaustively audited.

## 7. Proposed next gate and method (not allocation)

1. Accept the reconciliation and gap ledger independently before a documentation-only checkpoint. Preserve all source records and their history. If a material omission is found, revise this proposal first.
2. In a separately governed phase, establish current system reference operating conditions and intrinsic-circuit uncertainty. Prioritise RUN08/09/10 and consequential rail/source boundaries. Apply the corrected NA-11 evidence boundary in §9 before using quasi-static results.
3. For each credible error mechanism, establish actual aggressor amplitude/spectrum, victim impedance and transfer, tolerances/correlation, measurement reference, intrinsic and non-PCB contributions, then unassigned residual margin. Combine coherent complex errors appropriately; combine uncorrelated noise powers only when justified; account for correlations and avoid double-counting. Do not subtract dB or allocate a full system limit to a single coupling path indiscriminately.
4. Apply GC-01 conservative analytical bound first; escalate consequential uncertainty to targeted model/extraction. Use GC-02 screening comparisons and GC-03 separately authorised non-binding feasibility iteration. No universal spacing, capacitance, trace resistance or impedance limit yet.
5. Apply one-off recoverability: CLOSE_BEFORE_FAB for consequential irreversible decisions; any escape route must have a specific uncertainty, default, trigger, method, access, penalties and post-rework verification; BENCH_ONLY_ACCEPTABLE requires realistic non-respin correction or benign outcome. No new prototype permission or circular pre-fabrication bench condition.

## 8. Invariants and release

All six R-WB risks remain OPEN. Preserve 170 electrical edges, 42 anchors, eight witnesses (0:111,1:114,8:327,9:330,16:579,17:582,24:813,25:816), 28 masks, 3.5 mm any TP and 5.976524910 mm L/R floors, eight development supports, four independent TE columns, seven controls and H802. Case 1 provisional preference, case 8 alternative, neither selected. TP503/C5093 projected gap ~0.1983 mm OPEN. Preserve current production PCB and isolated rollback identities; no candidate generation or selection. R909 sole intended fitted 0VA–CHASSIS link. Nominal ±17 V, rail tolerance OPEN. Preserve all earlier qualification, service, assembly, procurement, DRC, connectivity, independent assurance and final lean design-pack/clean-room obligations. No screening hardware, footprint, stack-up, bond, support migration, routing, numerical binding allocation or release.

```
final_routing = false
layout_freeze = false
bom_freeze = false
manufacturing_release = false
```

**Proposed disposition:** NUMERICAL_SYSTEM_AUTHORITY_RECONCILIATION_PROPOSED / HISTORICAL_INDEX_SEMANTIC_REVIEW_PROPOSED_COMPLETE / PCB_BUDGETS_UNASSIGNED / ALL RELEASE HOLDS RETAINED. Second-pass source cross-check completed in this chat; this is not independent human design assurance. Explicit user acceptance of this revised proposal remains required before persistent Git checkpoint. This file is a review artefact only and has not been installed as repository authority.

## 9. Second-pass review record and targeted NA-11 resolution

**Review input:** exact A0 bytes SHA-256 `7CD98AC98148FCF8EB36335DBF6111ECB9766D8C92876DA26AA715FEC785458A`. Branch HEAD re-read at `9dd6118ea1feaed1cd8c628ff12f0e1f4b64f52c`; two expected changed documentation paths. No Git writes.

A second-pass review compared the register against all 22 sections of AE-049, the AE-076D qualification delta and narrative, the accepted whole-board governing notices, and the relevant AE-069 and AE-076A structured evidence and configuration. This is a separate verification pass by the same assistant, not an independent reviewer or a substitute for formal independent design assurance. Source blob identities are connector-reported. No simulation was rerun.

### Review findings

| ID | Finding | Disposition in proposed A1 |
|---|---|---|
| PR-01 | The comparative noise rule and mandatory optimisation review triggers were labelled only P, risking treatment as optional preferences. | Preserve conditional requirements and exceptions explicitly in NA-R22/23 and classification definitions. |
| PR-02 | Legacy fault-screen and asymmetry wording could imply that existing predicates may be discarded without authority. | Clarify NA-R37/40 and NA-08. Do not waive predicates, imply safe voltage limits or translate them automatically. |
| PR-03 | NA-11 historical AE-069 prose conflicts with structured execution units. | Resolve execution-unit interpretation by source inspection below; retain current applicability and hardware qualification OPEN. |
| PR-04 | AE-069 local compression and transient diagnostic predicates not explicit in original register. | Add NA-R48/49, strictly scoped to historical execution. No new system criterion. |
| PR-05 | Minor ambiguity in signed absolute-error notation and historical range boundary. | Correct NA-R02/07 notation, include line 2270 in index range, retain all original identifiers. |
| PR-06 | Review acceptance and formal independent design assurance are distinct. | Explicitly distinguish second-pass checking from independent human assurance; no release change. |

### NA-11 evidence chain

- `simulation/config/ae069_run06_output.yaml`: `headroom_input_rms_v: [0.321, 3.21, 5.0]`, `quasistatic_validated_input_rms_v_max: 5.0`, `distortion_input_rms_v: 5.0`, `dc_transfer_input_limit_v: 13.0`, `dc_transfer_step_v: 0.02`. The vendor model limitation disposition explicitly restricts the quasi-static interpretation to 5 Vrms.
- `simulation/scripts/ae069_run06.py`, function `quasistatic_transfer_case`, lines 443–555: multiplies each RMS-labelled amplitude by sqrt(2) before measuring differential XLR output at positive and negative DC input. Builds a DC sweep from −13 V to +13 V; wider sweep extent is not an accepted amplitude envelope. Converts half the difference of the two output values back to equivalent RMS by division by sqrt(2). Samples 64 sinusoidal phase points using the same sqrt(2) conversion for the transfer-derived harmonic estimate. This is neither a periodic transient calculation nor actual measured RMS of an arbitrary distorted waveform.
- `simulation/results/run06_output/ae069_run06.json`, `execution` and `analysis.quasistatic_large_signal`: all four ferrite/load combinations retain sampled amplitudes 0.321, 3.21, 5 Vrms. For the 60 Ω ferrite bracket and 10 kΩ load, 5 Vrms input yields +14.0351617037 V and −14.0430771496 V differential output at the two DC samples. Equivalent RMS = (14.0351617037 + 14.0430771496)/(2 sqrt(2)) = 9.92715654847 V. The 64-point harmonic result is labelled NOT_A_DYNAMIC_1KHZ_TRANSIENT_RESULT. No first >1% compression sample identified; null is not a clipping threshold.
- `simulation/results/ae076a_17v/ae076a_output_pre90_17v.json`: targeted ±17 V reuse with high-gain 4.66 Vrms input (6.590235 V equivalent peak), 9.071871970964262 Vrms output at 2 kΩ, zero reported quasi-static compression and 0.21572072100175202 dB margin to published 9.3 Vrms sensitivity. This is not margin to actual PRE90 clipping. The result retains RUN06 load/cable stability and dynamic THD, RUN08, RUN13, RUN14 and powered PSU gates.

**Conclusion:** the intended and executed historical sampled boundary is 5 Vrms equivalent (±7.071067812 V DC input for the extreme samples), not ±5 V peak. The 3.0103 dB ambiguity is documentary, not an observed performance fault. No evidence of an incorrect RMS conversion in the inspected runner. The wider DC sweep and static transfer are not evidence of actual overload capability. NA-11 execution semantics CLOSED IN PROPOSAL; actual model/hardware qualification remains OPEN. Retain original historical source unchanged.

### Coverage and review boundary

A1 retains all 47 existing record identities, adds two source-derived execution predicates and retains all 14 numerical gap identities (13 open, NA-11 documentary semantics resolved only). All 22 AE-049 section references remain covered. No new allocation, no candidate choice and no release permission. No claim that every historical linked payload was reauthenticated. The next transaction after explicit acceptance is a documentation-only checkpoint, with clean baseline preflight, exact allowed-path diff, full applicable regression, push and independent remote CI verification. Do not commence allocation until that checkpoint is authenticated.
