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


---

## Governing SCH103 acceptance notice — 9 December 2026

**Status: FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN. NOT FOR FABRICATION.** User accepted the SCH103 functional review after independent archive and analytical verification. The preceding SCH101 standard is preserved byte-for-byte. This cumulative document incorporates its accepted scope without modifying the original SCH101 file. The authenticated original SCH103 proposed increment is reproduced verbatim below; this acceptance notice supersedes its proposal-only status for functional characterisation only. It does not supersede any existing physical, electrical, numerical or release constraint.

Source baseline: `d13eeada63bb614e2166b60836e7a4b72aac4bb6`; review archive: `S35B_R02_PH07C3C_SCH103_AUTHORITY_REVIEW_PROPOSED_20261209T200032714142Z`; manifest SHA-256 `D5337810A8B39473C1E7844D9447EBE8B0EEDDC3B3047B31B393EE1DAF5E4080`. Coverage: 80 components, 174 named terminals, 16 unnumbered pad occurrences, 16 inherited edges, 10 associated TP anchors, 14 external terminal interfaces and six shared control components, 11 supplementary requirements, 25 ideal EQ states. Four Class D named terminals are logical hierarchy endpoints only; neither intentional NC treble throw is Class D. Unnumbered mechanical pads retain mandatory physical/no-net authority. No automatic Class B relaxation.

Acceptance is limited to functional engineering dispositions, not numerical layout authority or PASS_FOR_LAYOUT. All 170 edges, 42 anchors, eight retained witnesses and original source facts remain unchanged. Ideal analytical verification of 375 sampled responses is not finite-amplifier, parasitic, transient or integrated qualification. Exact MPN/dielectric/availability, NKK suffix/contact and dynamic parasitics, rail/return loops, allocated error budgets, overload and stability, native physical/probe/DRC and all remaining system qualification stay open. No candidate selected, no new binding limits, no waiver, no routing and all four release permissions false.

### Authenticated original SCH103 proposal increment (verbatim)


---

## SCH103 replay equalisation — proposed functional increment (not accepted authority)

The accepted SCH101 text above is reproduced byte-for-byte as a prefix. This increment does not revise its dispositions. No new binding numerical placement limits, candidate selection, routing or release are authorised. Source facts are copied from pinned original registers; engineering judgement is separately recorded. Class A is critical, B performance sensitive, C locality objective, D electrically tolerant (may still be physically mandatory); this is not constraint authority and never relaxes inherited geometry. All 170 edges, 42 anchors, original registers and eight witnesses are retained unchanged.

### Topology and engineering principles
- Preserve 25 intentional combinations per channel: independent five-position bass and treble; only RIAA/RIAA implements canonical RIAA. LF fixed feedback 100k/2.70k; selected complete RS/C branch parallel to RF, FLAT direct through contact. During BBM fixed feedback remains (38.037 ideal DC gain). Treble is 750 ohm and selected shunt C; FLAT is intentional NC. Recovery is 11k/10k (2.1). Do not invent source-only hierarchy routes or duplicate switches.
- Treat LF sum and recovery sum as sensitive feedback nodes; localise RF/RG and common/return connections, minimise capacitance/leakage and coupling. Distinguish output-side low-Z segments from summing nodes. Include all inactive RC banks, contact capacitance, adjacent throws, dry-contact variability and BBM/bounce charge. No assumed mm rule.
- Keep passive HF resistor, shunt selector/bank, quiet 0VA return and recovery input coherent. Timing values, parallel members, dielectric, matching, temperature and source availability require independent qualification. Exact 120n C0G procurement is unresolved; no substitution authority. Keep intentional NC unconnected.
- Supply bypass and bulk are different functions. Both 100n HF bypasses require compact rail AND reference loops per TI OPA1612 guidance; actual effective C, ESR/ESL, vias, return impedance and coupling require extraction. Existing long projected limits are not proof of electrical adequacy. Nominal +/-17V gives 34V total; verify PSU extrema against 36V recommended and 40V absolute maximum total supply. Do not use absolute maximum as a working rating. Preserve 0VA topology, no new chassis bond or arbitrary split.
- Preserve quiet reference paths, separation of driven outputs from high sensitivity nodes, opposite-channel coupling control and integrated SCH101 load. POST_EQ drives both SCH107 branches continuously; branch-local DC block is SCH107. Both same-net recovery/POST TPs remain distinct physical access. Probe loading/clearance and hardware brackets are separate mandatory physical concerns.
- Four physical NKK EQ selectors, fixed mechanical interface. Indexed NR01 manufacturer information supports nonshorting gold contacts but does not qualify actual contact at audio zero crossings, off capacitance, bounce or exact suffix hardware. Unnumbered pads remain no-net, no new shield/ground ties. Retain all mechanical, native, copper, probe, marking, control, service, DRC and release gates.

### Evidence and qualification
AE-049 targets remain applicable as system/block criteria, not PCB error budgets: RIAA +/-0.10 dB 20Hz–20kHz normalised at 1kHz, L/R <=0.10dB; historical named +/-0.50dB 30Hz–15kHz, L/R <=0.25dB; unnamed states require stable intended response, no invented target. Stereo separation >=70dB at 1kHz, >=60dB at 20kHz. Nominal headroom >=3dB, 6dB preferred. Loop margin >=45 degrees/6dB where measurable. Muted output transient <=250mV peak, 100mV preferred. Confirm actual source, gain/personality and load envelope, rail extrema, temperature, noise, overload, recovery, switching and integrated performance. Historical AE-066 RUN03 nominal evidence is not current full qualification. Analytical examples in analysis.json are ideal, single-variable, sampled sensitivity calculations and do not establish any layout limit.

All 625 independent stereo EQ pairs and 10,000 shared control contexts (before gain/source/personality) are recognised; not claimed simulated. Test unequal EQ/phase with mono and duplicate modes, both rumble states and downstream mute. MUTE/change/RUN is normal procedure but mute cannot protect upstream stage overload. Allocate parasitic error budgets, obtain actual MPN datasheets and contact/PDN models, verify extracted routes and bench evidence before proposing binding quantitative limits. No new placement trial or PCB candidate in this phase. Overall placement remains OPEN, all four release permissions false.


---

## Governing SCH104 acceptance notice — 10 December 2026

**Status: FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN. NOT FOR FABRICATION.** User accepted the SCH104 functional review and three peer-review clarifications. Accepted SCH101/SCH103 text is preserved byte-for-byte above; their original files remain unchanged. The authenticated SCH104 proposal increment follows verbatim. This notice supersedes its proposal-only status for functional characterisation only; no existing physical, electrical, numerical or release constraint is superseded.

Source baseline `8435f118563ec547eeafe59ecb314694f4933494`; review archive `S35B_R02_PH07C3C_SCH104_AUTHORITY_REVIEW_PROPOSED_20261209T205629206185Z`; manifest SHA-256 `888B01FD39E1C1AD5B25924A1B6001F32B13744D19F2BD0E077BD8F11B1B1437`. Scope: 13 components, 28 common named terminals, 10 inherited edges, eight associated TP anchors, 18 external signal interfaces, 16 shared-context components and 71 nested terminal records, 11 supplementary requirements. Terminal A/B 14/14; edge A/B 6/4. Cumulative reviewed 144/286 components and 372/672 terminals.

1. OPA1656 bandwidth: TI SBOS901C (September 2022), section 6.6, pp. 6–7, distinguishes typical 53 MHz gain-bandwidth product at gain 100 from 20 MHz unity-gain bandwidth. Typical capacitive-load drive is 100 pF under datasheet conditions. These are not guaranteed application limits or allocated trace/capacitance budgets. Use the unity-gain follower conditions and extracted load in stability assessment. Source: https://www.ti.com/lit/ds/symlink/opa1656.pdf .
2. Mono weighting: ideal opposite 0.1% resistance corners consume 0.20 percentage points of the 0.25% maximum mean-normalised mismatch criterion. Remaining arithmetic margin 0.05 percentage points is not a PCB allocation; contact imbalance, thermal tracking, finite amplifier response and other mechanisms remain. Preferred 0.10% is not met at these corners. Consider matching/tighter tolerances in RUN10; no BOM change.
3. TE MRJE3404 / 1825537-3 product data lists 20 VAC, 20 VDC and 0.4 A contact rating, gold switch-contact plating (https://www.te.com/en/product-1825537-3.html). Illustrative opposed-phase 10 Vrms sources can present 20 Vrms differential (28.284 V peak). Actual voltage across individual contacts in all detents and transitions requires verification against applicable ratings. This comparison is neither proof of violation nor proof of positive margin. No substitution.

All eleven functional supplementary requirements accepted; all 170 edges, 42 anchors, eight retained witnesses and source records unchanged. Independent ideal nodal calculation reproduced 256 corners, maximum coefficient difference 2.22e-16, insertion difference 1.93e-15 dB and mismatch difference 1.17e-14 percentage points. These results do not qualify finite amplifier, switching, return, parasitics, actual parts, operating envelope or native layout. Overall placement OPEN; no selection, waiver, relaxation, new numerical limit, routing or release; all four permissions false.

### Authenticated original SCH104 proposal increment (verbatim)


---

## SCH104 proposed functional authority increment — NOT FOR FABRICATION

Status: PROPOSED_FUNCTIONAL_REVIEW_NUMERICAL_AUTHORITY_OPEN. Accepted SCH101 and SCH103 text and dispositions are retained byte-for-byte above. This increment is not accepted authority until a separate governed checkpoint. Overall placement acceptance OPEN.

SCH104 is the dual OPA1656 unity-gain post-EQ isolation buffer. U401A pins 1/2 and U401B pins 7/6 form direct output-to-inverting feedback loops; pin 3 and pin 5 are selected upstream signals. Preserve feedback before the isolation and mono branches, with no load current routed through the feedback sense branch. Both 100 ohm direct resistors are outside feedback; both 4.7 kohm 0.1% mono legs originate before 100 ohms. Preserve separate MONO_AVG and MONO_R_LEG outside D3.

SW501 detents: D1 dual left, D2 stereo, D3 L+R, D4 dual right. Only D3 closes pole C to join the right mono leg; two 2.2 Mohm returns load the bus in mono, and one/two load each selected direct source in stereo/duplicate. Ideal equal-input mono source 2350 ohms and load 1.1 Mohm; insertion approximately -0.0185 dB. Direct-path nominal insertion approximately -0.000395 dB in stereo and -0.000790 dB in duplicate. Opposite 0.1% resistor corners give 0.2% weighting mismatch on mean-normalised definition, before contact and other errors. No intentional resistive L/R bridge outside D3; off-contact leakage/capacitance, PCB fields and supply/return coupling remain. The ideal model is not physical isolation or loop qualification.

Retain the actual OPA1656 SOIC-8 identity, shared +/-17 V rails, C4091/C4092 100 nF HF bypasses and C4093/C4094 10 uF bulk reservoirs. Preserve both local rail/reference loops, correct negative-rail polarity, continuous controlled return, and separation of charging currents from quiet signal reference. Effective C at bias, ESR/ESL, via/plane/trace transfer impedance, exact MPNs and temperature/ripple ratings remain open. No new chassis bond or arbitrary plane split. 34 V nominal total supply versus TI 36 V recommended maximum; 40 V absolute maximum is not operating authority. 10 Vrms design ceiling is not guaranteed swing: 14.142 V peak, approximately 0.608 V nominal margin to positive common-mode range endpoint before tolerance/DC; actual rail and load envelope required. Phase-opposed 10 Vrms sources give ideal 2.128 mA RMS bridge current and about 21.3 mW per mono resistor; actual switch voltage and transient envelope require verification.

Upstream: SCH107 selects the 1 uF DC-block/330k direct branch or active rumble output with 100R isolation. During BBM, U401 input may lack a defined DC bias path. Downstream 2.2M returns at U501 do not supply this path. Assess both states and transitions, leakage, charge injection, recovery and upstream finite output impedance. Downstream U501 unity buffers have their own 100R output isolation; SW801 mute selects reference at driver input, not U401/U501.

AE-049 criteria: mono insertion <=0.05 dB preferred/0.10 maximum; weighting mismatch <=0.10% preferred/0.25% maximum; direct insertion <=0.01 dB; stereo separation >=70 dB at 1 kHz and >=60 dB at 20 kHz (80 dB at 1 kHz preferred), excluding deliberate duplicate signals. These are system requirements, not allocated parasitic or geometric limits. Historical RUN05 model and P14 static contact checks are limited evidence; TE MRJE3404/1825537-3 actual low-level contact, capacitance, BBM timing and assembled response remain open. Control BOM references NKK UB226SKG03N-5C whereas release hold references C&K 7201SYCBE; defer reconciliation to shared-control authority review, not an implicit substitution.

The 13 component, 28 named terminal, 10 inherited edge and eight associated TP anchor records, 18 direct external signal terminal interfaces and shared-context records are proposed, independently traceable to pinned source facts. Class A/B denotes sensitivity, not authority to relax, waive, or derive distance from component type. All 170 inherited edges, 42 TP anchors, eight witnesses, mechanical/service/connectivity constraints, existing physical/native qualification and all four release holds remain unchanged. No numerical placement limit is introduced. No routing, placement search, PCB change, selection or new waiver. See supplemental requirements and analytical records in proposal archive.
