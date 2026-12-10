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

---

## Governing SCH105 acceptance notice — 10 December 2026

**Status: FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN. NOT FOR FABRICATION.** User approved the SCH105 R2 functional authority proposal and governed checkpoint on 10 December 2026. All accepted SCH101/SCH103/SCH104 text and clarifications are preserved byte-for-byte above; the earlier standard files remain unchanged. The original authenticated SCH105 proposal increment follows verbatim. This notice supersedes its proposal-only status and historical coverage/next-action statements for functional characterisation only; it does not establish compliance, numerical allocation, layout acceptance or release authority.

Source baseline `b377dedb4107e12ad8d6860b67787f5df67605e1`; proposal archive `S35B_R02_PH07C3C_SCH105_AUTHORITY_REVIEW_PROPOSED_20261210T132642740135Z`; manifest SHA-256 `8FE5813AB1E8CB6A8C73D8CB725EA65A1BADB655BCBDDA34D77CFA7314C8305C`; executed R2 worker SHA-256 `35AC302346C21415F44939C2B6059167A90A8C58334DB19214A13B3A3DF930E4`. All eleven SCH105 supplementary requirements accepted as requirements and open verification obligations. Scope: 17 components; 46 named terminals (42 common, three intentional NC, one source-only); sensitivity A/B/D 24/21/1; 12 inherited edges (A/B 6/6); six associated TP anchors; 11 external interfaces; 24 shared-context components and 59 nested terminal records (context is not additional accepted coverage). Cumulative 161/286 components and 418/672 named terminals. Original inventory, all 170 edges, 42 anchors and eight witnesses unchanged.

Retain exact source topology and direct follower feedback before the 100R isolators; retain intentional NCs and logical-only control alias. Actual BBM timing, bounce, pole synchronisation, low-level contact performance and contact operating envelope remain OPEN. The 162 ordered ideal transition combinations are a bracket, not dynamic simulation or physical qualification. Ideal 64 resistor corners and resistive loading examples are not compliance claims. The 0.05 percentage-point mono arithmetic margin is not a PCB allocation; integrated loading, gain, headroom, upstream bias, return, PDN, extracted parasitics and finite amplifier stability remain OPEN. Manufacturer typical examples are not guaranteed limits. Exact selected-part qualification and NKK/C&K mute authority discrepancy remain OPEN; no substitution. All previous SCH104 qualifications remain in force. TP503/C5093 projected gap ~0.1983 mm remains OPEN. Case 1 provisional preference; case 8 alternative; neither selected. No new binding numerical limit, relaxation, waiver, routing, layout/BOM freeze, manufacturing release or PCB change. All four permissions false.

### Authenticated original SCH105 proposal increment (verbatim)

---

## SCH105 functional layout authority — proposed increment

**PROPOSAL ONLY — NOT ACCEPTED AUTHORITY — NOT FOR FABRICATION.**

Baseline `b377dedb4107e12ad8d6860b67787f5df67605e1`. Accepted SCH101/SCH103/SCH104 prefix preserved byte-for-byte. Proposed coverage 17 components / 46 named terminals (42 common, 3 NC, 1 source-only), 12 inherited edges, six TP anchors, 11 external terminal interfaces and 24 shared-context components. Cumulative if subsequently accepted: 161/286 components and 418/672 named terminals. Current accepted coverage stays 144/286 and 372/672.

No binding numerical limits, constraint changes, placement acceptance, candidate selection or release authority.

### SCH105-F01 — Topology and source authority

Preserve SW501 three commons, 12 throws and D1 DUAL L / D2 STEREO / D3 L+R / D4 DUAL R. Pole C joins right mono leg only D3; physical NC P3-1/-2/-4 not grounded. H10505/SW903 logical only. P14 static continuity is not timing, installed contact or angular qualification.

Basis: P14; mode_matrix.py; te_mrje3404_terminal_map.py.
Qualification OPEN: Verify as-built mapping, numbering, direction, BBM and contact qualification; retain mechanical service gates.

### SCH105-F02 — Follower topology

U501.1→.2 and .7→.6 are direct local feedback junctions before 100R R511/R521; output current path is distinct from feedback sense. Preserve routing topology and minimise pre-isolation capacitive load and loop coupling.

Basis: SCH105 source inventory; generator/blocks/mode_matrix.py; TI SBOS901C.
Qualification OPEN: Extract and verify finite loop stability and transient response with actual layout/load. 20 MHz typical unity-gain bandwidth, not 53 MHz at gain 100; typical 100 pF load drive is not an allocation.

### SCH105-F03 — Switch-open bias and dynamics

2.2 Mohm 1% returns define DC reference during BBM, not immediate settling. Pole skew, bounce, charge, leakage and voltage-dependent input capacitance can produce temporary wrong-channel/mono states. Mute before selection is operational mitigation only; it cannot protect U401/U501. U401 upstream open-input bias remains open.

Basis: AE-046; AE-068; P14; TI SBOS901C.
Qualification OPEN: RUN12 all adjacent transitions both directions, asynchronous poles, BBM, bounce, real signal phase/amplitude, mute and recovery; measure actual timing and settling.

### SCH105-F04 — Mono weighting

Retain 4.7k 0.1% legs before SCH104 100R. Mean-normalised opposite corners consume 0.20 percentage points of 0.25% criterion; 0.05 pp remaining arithmetic margin is NOT PCB budget. Preferred 0.10% not achieved by tolerance corners. Contact C resistance adds to right summing leg; other mechanisms remain.

Basis: AE-049; accepted SCH104 clarification; ideal sensitivity calculation.
Qualification OPEN: RUN10 matching, temperature tracking, contact resistance/leakage, finite amplifier and actual load across relevant operating cases. No BOM change.

### SCH105-F05 — Isolation and coupling

No intentional resistive interchannel bridge outside D3. Inactive mono and throw stubs remain electrically relevant. Off-contact capacitance, leakage, board fields, probe loading, PDN and reference transfer impedance affect stereo rejection. Historical RUN05 5pF lumped bracket is not manufacturer actual capacitance or a layout limit.

Basis: AE-049; AE-068; TE product data.
Qualification OPEN: Extract and assess across frequency, all detents, relevant tolerances and physical switching; verify 70dB/1kHz and 60dB/20kHz minimum stereo separation per system target; 80dB/1kHz preferred.

### SCH105-F06 — Contact operating envelope

TE MRJE3404 / 1825537-3 lists 20 VAC, 20 VDC, 0.4 A and gold switch-contact plating. Opposed 10Vrms sources give 20Vrms differential/28.284V peak; actual individual contact stress in detents and switching must be verified against applicable ratings, neither proven violation nor margin. P14 ~0.15 ohm two-wire sample is uncertain, not compliance with reported 30mohm initial specification. Low-level/dry contact behaviour not guaranteed by load rating.

Basis: TE product 1825537-3; P14; accepted SCH104 clarification.
Qualification OPEN: Obtain exact drawing and application-specific contact data; verify voltage/current, low-level resistance, lifetime, insulation, timing and environmental conditions. No switch substitution.

### SCH105-F07 — Downstream loading and headroom

Separate matrix insertion at U501 input/follower output from 100R output attenuation into actual SCH108 THAT1646 input in RUN. THAT1646 4k minimum/5k typical input resistance examples give ~0.2145/0.1720dB additional loss, not assured upper/lower bounds; verify precise AE-049 measurement boundary and integrated gain. 6.42Vrms SCH105 historical local stress is not identical to SCH104 3.21Vrms or SCH108 10Vrms differential ceiling. No headroom closure from local-only calculation.

Basis: AE-046; AE-049; AE-068; THAT 600078; generator/blocks/balanced_output.py.
Qualification OPEN: Reconcile node-specific amplitude, load, gain tolerance, driver output swing, operating rails, clipping and recovery in RUN08/09 and integrated test.

### SCH105-F08 — Supply and reference

Nominal ±17V = 34V total, 36V recommended maximum, 40V absolute maximum. 10Vrms demands 14.142V peak; nominal upper common-mode endpoint 14.75V gives only 0.608V margin before DC and rails/tolerance. Preserve C5091/2 HF rail/reference loops and C5093/4 bulk polarity. No added chassis bond or plane split; retain R909 single link and PDN/return authority.

Basis: TI SBOS901C; AE-076A; component_selection.py.
Qualification OPEN: Actual MPN/effective C, ESR/ESL, temp, supply tolerance, current/ripple, transient charging, extracted return and stability; RUN13/14.

### SCH105-F09 — Shared controls and downstream mute

SW801 physical DPDT BBM function routes driver input to 0VA in MUTE; not matrix-output short or upstream protection. Current decision/release C&K 7201SYCBE conflicts with NKK UB226SKG03N-5C in current BOM, source SCH109 and SCH108 symbol family. Preserve discrepancy, do not substitute or unilaterally decide. Four independent EQ selectors and rumble/mute interact with all four modes; 625 EQ pairs x4x2x2 = 10000 control contexts before gain/source/personality.

Basis: current_decision_index.yaml; shellac_bom.yaml; ae071_prerouting_hold.yaml; balanced_output.py; inventory.
Qualification OPEN: Resolve authoritative actual part, native pin/throw, latching, contact ratings, switch travel, assembly and release evidence separately; validate muted/unmuted transitions, reference and driver input.

### SCH105-F10 — Physical access and constraints

Retain all 12 SCH105 inherited edges and six TP anchors, global 170/42, all eight witnesses, 28 service masks, 8 supports, 4 TE columns, seven controls, H802 and original physical/connectivity constraints. TP503/C5093 projected gap ~0.1983mm remains open. Case 1 provisional preference, case 8 alternative, neither selected. No relaxation or waiver.

Basis: Authenticated original inventory and witness registers; accepted checkpoint.
Qualification OPEN: Later actual native/probe/DRC/assembly/marking/service qualification, not performed in this review.

### SCH105-F11 — Parts, tolerances and qualification

OPA1656 SOIC-8 identity and source passive value/tolerance/footprint retained; exact resistor series and HF/bulk capacitor MPNs not frozen. 100n C0G/X7R 50V min; 10u low ESR electrolytic 35V min ±20%; 2.2M and 100R 1%; 4.7k 0.1% inherited. Typical data are not worst-case guarantees; no new numerical limit.

Basis: TI SBOS901C; component_selection.py; source register.
Qualification OPEN: Exact part procurement/datasheet, voltage coefficient, tracking, noise, parasitic and thermal qualification; all relevant integrated RUN and bench gates remain open.

### Preserved inherited edges

| Terminals | Existing limit (mm) | Sensitivity |
|---|---:|---|
| C5094.2 / C5092.2 | 23.71840003035618 | B |
| C5094.2 / U501.4 | 21.636766163176965 | B |
| C5091.1 / U501.8 | 2.576751831279079 | A |
| C5092.2 / U501.4 | 2.729404696998979 | A |
| R510.1 / U501.3 | 22.715845378281657 | A |
| R511.1 / U501.1 | 29.562652642312056 | B |
| R511.1 / U501.2 | 29.59399654068372 | B |
| R520.1 / U501.5 | 7.6794649064892635 | A |
| R521.1 / U501.6 | 6.798042457207801 | B |
| R521.1 / U501.7 | 7.999586317429173 | B |
| SW501.C1 / U501.3 | 38.765930936326036 | A |
| SW501.C2 / U501.5 | 37.006029053892554 | A |

### Preserved associated TP anchors

| Terminals | Existing limit (mm) |
|---|---:|
| TP501.1 / R4001.2 | 10 |
| TP502.1 / R4501.2 | 14.789613120362546 |
| TP503.1 / R4002.2 | 3.5875000000000057 |
| TP504.1 / R511.2 | 3.0413812651491097 |
| TP505.1 / R521.2 | 3.640054944640259 |
| TP506.1 / R4502.2 | 5.5312888416715325 |

All four release holds remain false. Overall placement acceptance OPEN. Original registers and eight witnesses unchanged. Case 1 provisional preference; case 8 alternative, neither selected. Next action: independent proposal review and separate user decision.
