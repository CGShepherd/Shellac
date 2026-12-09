# Shellac PCB Layout and Placement Design Standard — SCH101 increment Rev A0

**Status: FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN. NOT FOR FABRICATION.** User accepted engineering dispositions on 9 December 2026. This document is a partial developing standard, not project-wide or binding numerical authority. The acceptance notice and clarifications govern the interpretation of the original proposal reproduced below.

Source baseline: `95c35c717c8acaff52819bfd0e59f2b964af892e`; archived review: `S35B_R02_PH07C3C_SCH101_AUTHORITY_REVIEW_PROPOSED_20261209T173830778243Z`; manifest SHA-256 `269726D43FCCBDD1E2F9AAF2DCC57E4F6F311D82C83F0ECFA38131ADE5DD4F96`. All 51 components, 170 named terminals, 74 inherited edges, eight unnumbered pad occurrences and twelve supplementary requirements are covered. Original registers and all eight witnesses retained.

## Acceptance clarifications — 9 December 2026

- 47.4 kΩ is the nominal differential resistance at the internal load nodes. At DC, the cartridge interface sees approximately 47.6 kΩ including both 100 Ω series resistors, neglecting other impedances. Neither value is the frequency-dependent cartridge source impedance.
- The LOW and HIGH contact-resistance derivatives in analysis.json are **absolute** nominal leg-gain derivatives per ohm. For relative gain-mismatch/CMRR budgets divide each by its nominal leg gain; approximately +0.000451/Ω LOW and −0.000423/Ω HIGH. These are local sensitivities, not allowable contact resistance, and do not assign a CMRR error budget.
- Class B placement edges are eligible for subsequent quantitative investigation, not pre-authorised candidates for relaxation. Retain all 74 SCH101 inherited distance limits exactly, including Class B edges.

Acceptance scope: functional characterisation and proposed mechanism-based placement requirements only. Quantitative authority, verification and release remain open; not PASS_FOR_LAYOUT. Sensitivity classes do not establish numerical limits. Retain all other inherited constraints, mechanical, physical, connectivity, service, test-point and release gates. The twelve supplementary requirements are accepted as review dispositions, not new independently qualified binding numerical limits.

## Authenticated original proposal (verbatim)

# Shellac PCB Layout and Placement Design Standard — proposed SCH101 increment

Status: PROPOSED / NOT FOR FABRICATION / no binding rule changes. This increment is not complete project-wide authority. Existing electrical edges, anchors, mechanical gates, masks, release holds, eight witnesses and physical/connection qualification remain unchanged.

## Rule architecture
- Mandatory: topology, mechanical/service/fabrication, and previously authorised safety/physical gates. Conjunctive; never traded against scores.
- Performance-derived: demonstrate with actual function, impedance, frequency, return, coupling, tolerance and verification. Sensitivity A/B/C/D is a separate dimension, not a millimetre allowance. A = critical; B = performance sensitive; C = locality objective; D = electrically tolerant (may still be physically mandatory).
- Optimisation: routability, loop locality or symmetry only as useful proxies. Preference: visual arrangement, pitch, markings. Neither supersedes mandatory gates.
- Each requirement identifies terminal(s), actual topology, source provenance, mechanism, evidence, unknowns, verification and approval status. Existing geometry is a conservative inherited gate, not proof of an electrical limit. New binding numerical requirements require approved allocation and verified translation to routable geometry.

## SCH101
1. Entry: retain floating balanced signal and local CHASSIS shield bond; no new 0VA–CHASSIS link. The 100R series and 47p RF shunts are a coupled network. Minimise RF return loop; pair sensitive signal paths; control chassis and differential capacitance, not simply pad-centre distances.
2. Input loading: preserve 23.7k each leg, local quiet returns, paired H120/H220 no-card BASE and matched +47/+100pF cards. Preserve diagonal pin pairing; no series signal path. Analyse common-mode separately from floating differential source model. Avoid aggressive signals, leakage and asymmetry. Do not presume equal length guarantees matched capacitance.
3. Gain legs: 999R fixed RF, 1k fixed RG, 332R LOW branch and 866R HIGH branch. Separate inverting-node sensitivity from low-Z output segment. Analyse both open branch stubs and installed contacts in all states. Park remains electrically inert. Preserve all existing limits while branch/contact/return sensitivity is quantified.
4. Converter: LT5400-7 ratio and SOIC OPA1655 pin mapping, two physical branches at each amplifier junction, quiet EP9 shield and pin5 reference. Control parasitic imbalance, series resistance, noise-gain and loop stability. Distinguish local output feedback from low-Z downstream PRE_EQ. Verify NC lands and unnumbered pad layer construction.
5. Supplies: actual +17/0VA/-17 V. Each 100n HF bypass uses short rail AND return path; effective capacitance at 17V, ESR/ESL, via and plane impedance, package current and shared-reference injection to be qualified. No automatic split plane or plane cutout. Preserve rail/headroom and RUN13/RUN14.
6. Interference: control output/input field coupling, cross-channel coupling at shared gain headers, return transfer impedance, thermal gradient and leakage; quantify with actual stackup, routing, mated connectors, component parasitics and approved models. No distance-only waiver.
7. Verification: no new placement search or routing in this phase. Review proposal first; then approve budgets and rule metrics. RUN09/10/13, loop stability, RF/EMC and residual physical checks remain open. Distinguish model evidence from measured hardware. For pre-fab uncertainties apply one-off recoverability standard.

## Open numerical authority
Provisional AE-042 CMRR 70 dB through 1 kHz and 60 dB at 20 kHz is a system/block target, not assigned to a single mechanism. AE-075B network residual alone 0.00006 (84.44 dB) does not qualify the full chain. Need complex error budget including cartridge/cable common-mode source, input loading, gain ratios/contacts, LT5400 arms, OPA input capacitances and PCB coupling; stackup and effective C/R/L extraction; approved tolerance/stability/noise acceptance. Analytical sensitivity examples in analysis.json are deliberately not binding limits.

## Proposed record semantics
source_facts = unmodified archived record; engineering_judgement = proposed role/requirements; existing_limit retained verbatim; proposed_limit_mm null. Source metadata may be stale (e.g. 4x gain annotation). Terminal profile assignments are tied to exact reference/pin/net and verified against authenticated inventory. No component-type-only numerical inference. All other functional blocks and anchors remain unreviewed in this increment.
