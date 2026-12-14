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

---

## Governing SCH106 acceptance notice — 10 December 2026

**Status: FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN. NOT FOR FABRICATION.** User approved SCH106 R1 and the three acceptance clarifications on 10 December 2026. All accepted SCH101/SCH103/SCH104/SCH105 text and clarifications are preserved byte-for-byte above; earlier standard files remain unchanged. The original authenticated SCH106 proposal increment follows verbatim. This notice supersedes its proposal-only status and historical coverage/next-action statements for functional characterisation only; it does not establish compliance, numerical allocation, layout acceptance or release authority.

Source baseline `fb34e1817f3495fa86e9f21c7a06bbbb9ce8223b`; proposal archive `S35B_R02_PH07C3C_SCH106_AUTHORITY_REVIEW_PROPOSED_20261210T164856645156Z`; manifest SHA-256 `97C36EC6CE2B86B698BEB68D9DC67B1CE77DE02FE25DF8D9491C73AAC81629E7`; executed R1 worker SHA-256 `FE83B2E2B1D4D61EEC8BE3A9027C68F98C4B89317A3BAC86890EC99021327D73`. All twelve SCH106 supplementary requirements accepted as requirements and open verification obligations. Scope: 22 components (19 PCB-native, three source-only); 45 named terminals (37 common, one intentional NC, seven source-only); sensitivity A/B/D 26/17/2; zero inherited SCH106 electrical edges; four TP anchors; 176 external interfaces; 116 shared-context components and 338 nested terminal records (context is not additional accepted coverage). Cumulative 183/286 components and 463/672 named terminals. The two unnumbered H901 locator pads remain mechanically mandatory. Original inventory, 170 edges, 42 anchors and eight witnesses unchanged.

### Acceptance clarifications

1. PSU loading: the 81.35 mA typical idle estimate and historical 51.52/103.03 mA test loads are planning evidence, not qualified current limits or demonstrated operating margin. The higher resistive load is approximately 26.6% above the illustrative idle estimate only; signal-dependent loading, temperature, variation, asymmetry and transients remain open.
2. Fault-energy absorption: the ideal 2.128 V rise per injected millicoulomb illustrates reservoir sensitivity only. It does not establish acceptable fault charge, permissible rail excursion or regulator survival.
3. Grounding and testing: the sole intentional R909 bond governs 0VA–CHASSIS connectivity. Test equipment, downstream interconnected equipment and PSU grounding must be included in system-level verification without compromising protective-earth integrity.

Retain ±17 V nominal, actual rail tolerance band OPEN; historical ±18 V criteria are not silently adopted. R901/R902 are entry links, not fuses; R909 sole intended fitted signal-reference/chassis link, C909/D901/D902 DNP. No hot-plug permission, no alternative bond population, no extra bond or arbitrary plane split. Preserve negative-rail reservoir polarity and distributed HF bypass loops. Exact part selection, actual rail current, return transfer impedance, PDN extraction, loaded regulation, RUN13/RUN14 and fault-energy survival remain OPEN. All previous functional, numerical, physical and release qualifications remain in force. TP503/C5093 projected gap ~0.1983 mm remains OPEN. Case 1 provisional preference; case 8 alternative; neither selected. No new numerical limit, relaxation, waiver, routing, layout/BOM freeze, manufacturing release or PCB change. All four permissions false.

### Authenticated original SCH106 proposal increment (verbatim)

## SCH106 — Functional layout authority increment (PROPOSED; NOT ACCEPTED)

Source baseline fb34e1817f3495fa86e9f21c7a06bbbb9ce8223b. Existing accepted standard remains byte-identical. No new numerical placement authority, design changes or release permissions. Scope: 22 components, 45 named terminals, zero inherited electrical edges, four inherited TP anchors. External context: 176 terminals, 116 components, 338 nested terminal records, not additional accepted coverage.

### Proposed component functional dispositions

- **C901:** Positive rail 470 uF reservoir, 25 V electrolytic, positive terminal 1.
- **C902:** Positive rail 1 uF/25 V intermediate bypass, Film/X7R source option.
- **C903:** Positive rail 100 nF/50 V HF bypass, Film/X7R source option.
- **C904:** Negative rail 470 uF reservoir, 25 V electrolytic, positive terminal 1 at 0VA.
- **C905:** Negative rail 1 uF/25 V intermediate bypass, Film/X7R source option.
- **C906:** Negative rail 100 nF/50 V HF bypass, Film/X7R source option.
- **C909:** DNP 100 nF/100 V optional bond capacitor; no fitted parallel bond.
- **D901:** DNP optional bond clamp, cathode 0VA and anode CHASSIS.
- **D902:** DNP opposed optional bond clamp, cathode CHASSIS and anode 0VA.
- **H901:** Native Mini-Fit Jr supply interface, four active circuits, reserved 5 and NC 6; two NPTH locator pads.
- **J901:** Panel NC5MD-LX-B supply interface, source-only in PCB census; pin 1 isolated from shell, pin 4 chassis.
- **PWR901:** Positive rail schematic ERC power declaration only.
- **PWR902:** Negative rail schematic ERC power declaration only.
- **R901:** Fitted zero-ohm positive input-to-distribution link; not a fuse.
- **R902:** Fitted zero-ohm negative input-to-distribution link; not a fuse.
- **R903:** Positive rail 22 kohm 1% bleed, not pulse protection.
- **R904:** Negative rail 22 kohm 1% bleed, not pulse protection.
- **R909:** Fitted zero-ohm sole intended 0VA to CHASSIS bond; not protective earth conductor.
- **TP901:** Positive input rail, upstream of R901.
- **TP902:** Global 0VA diagnostic reference, not a separate return domain.
- **TP903:** Negative input rail, upstream of R902.
- **TP904:** CHASSIS diagnostic access.

### Supplementary functional requirements (engineering judgement; verification open)

#### SCH106-01 — Rail authority and topology
Preserve +17V/0VA/-17V nominal. R901/R902 links separate input and distributed rail identities. PWR901/902 are logical ERC declarations. No new voltage tolerance band.
Source basis: AE-076A; current technical spec; power_entry.py; AE-076E.
Verification obligation: RUN13 approved rail envelope, rail asymmetry, startup and loaded regulation; no inferred compliance.

#### SCH106-02 — Entry interfaces and harness
J901 panel NC5MD-LX-B to H901 Mini-Fit Jr 5566-06A2 / 39-29-9063. Pins 1 return, 2 positive, 3 negative, 4 chassis, 5 reserved, H901.6 NC. Preserve pin/shell isolation and existing locator pads. Exact mating housing, terminals, current derating and mated geometry not qualified.
Source basis: Source register; BOM; prior mechanical authority; Neutrik and Molex product pages.
Verification obligation: Verify actual connector and loom part identities, crimp/wire size, keying, continuity, retention, contact resistance, simultaneous loaded circuits, fault and transient voltage. No hot-plug permission.

#### SCH106-03 — Series links and distribution
R901/R902 0R fitted links are not fuses or regulators. Source 1% entry does not define meaningful zero-ohm tolerance. Actual resistance, pulse, current and temperature ratings required. Preserve power distribution and return path.
Source basis: Source register; engineering judgement.
Verification obligation: Calculate and measure loaded IR drop, current densities, thermal rise and startup/fault pulse stress using exact parts and stackup.

#### SCH106-04 — Bulk and bypass network
470u/25V per rail plus 1u/25V and 100n/50V Film/X7R bypass. Preserve negative rail polarity: C904 pin 1 0VA. Actual technology/MPN, biased capacitance, tolerance, ESR/ESL, ripple, life and geometry open. Existing 10u local capacitor policy is not authority to substitute these parts.
Source basis: Source register; power_entry.py.
Verification obligation: Qualify effective impedance versus frequency and bias; verify startup, reverse polarity, fault peaks, ripple heating and tolerances. Model antiresonance and regulator/cable interaction.

#### SCH106-05 — Return currents and PDN
Control current-loop impedance, shared 0VA transfer impedance, rail drop and field coupling to low-level input/feedback. Bulk is not a substitute for distributed HF bypass. No arbitrary plane split or new net. Do not infer cancellation of asymmetric rail currents.
Source basis: Accepted SCH101/103/104/105 standard; engineering judgement.
Verification obligation: Derive current spectra and impedance/coupling budget, extract actual copper/return geometry, evaluate load steps, PSRR, ripple, and noise across blocks.

#### SCH106-06 — Single intentional bond
R909 fitted sole intended 0VA-CHASSIS bond. C909/D901/D902 DNP. Historical AE-047 parallel capacitor population is superseded by current source. DNP lands are retained; no alternate population, ground lift or extra bond approved. Distinguish chassis/PE safety path from signal-reference bond.
Source basis: Current decision index; source register; AE-047 historical.
Verification obligation: Verify no unintended parallel bond through connectors, panel, carrier, spacers, screws, shields, test equipment or PSU. Check bond impedance, RF/ESD and fault paths without assuming safety certification.

#### SCH106-07 — Loading and bleeders
22k 1% bleeds and rail LED load retained. Ideal calculations in analysis are examples, not discharge guarantees or approved current budgets. Exact device current, load, tolerance and temperature remain open.
Source basis: Source register; TI/THAT typical device data; engineering judgement.
Verification obligation: Establish actual idle/active/asymmetric/overload rail current, startup slew and discharge, regulator and harness margins. Verify with measured PSU and actual load.

#### SCH106-08 — RUN13 and PSU behaviour
AE-076E explicitly leaves current robustness band open; AE-049 historical ±17.5 to ±18.5 V is not silently adopted. Preserve gain/RIAA/stability/offset criteria, separate asymmetry and 100 Hz ripple tests where applicable. AE-073 target-17 simulation and nominal RUN00 are not powered-system qualification.
Source basis: AE-049; AE-073; AE-076A; AE-076E.
Verification obligation: Approve current rail envelope and test loads; verify dropout, regulation, output ripple, startup/shutdown asymmetry, thermal limits and noise with actual supply and representative loading.

#### SCH106-09 — RUN14 fault energy
SCH108 S1G clamps share rails. Model powered/unpowered faults, polarity, asymmetric loading, rail excursions, capacitor energy, actual diode and resistor pulse capability and regulator reverse paths. D901/D902 DNP are not these clamps. Do not use an ideal rail as the sole fault model. Historical 19/20V screening is not a new current numerical limit.
Source basis: AE-049; AE-076E; accepted standard.
Verification obligation: Demonstrate absolute maximum and component survival across specified faults; verify electrolytic reverse/overvoltage, connector, links and regulator reverse current. No safety or compliance claim.

#### SCH106-10 — Test access and native constraints
Retain all four SCH106 TP anchors and all global 170 edges, 42 anchors and eight witnesses. No SCH106-specific inherited electrical edge exists. TP distances are not rail loop impedance. TP902 global 0VA and TP904 chassis must not be confused.
Source basis: Authenticated placement register and witnesses.
Verification obligation: Retain 28 masks, 8 supports, 4 TE columns, seven controls, H802, 3.5 mm/5.976524910 mm inherited TP constraints, physical/service qualification. TP503/C5093 open. No candidate selected.

#### SCH106-11 — Part evidence and operating conditions
Connector identity is supported; product page ratings are conditional. No exact capacitor, zero-ohm link, optional diode or resistor MPN selected by this review. 34 V nominal rail-to-rail requires verification of device and connector stress, including transient/asymmetric states.
Source basis: Current BOM; component source; manufacturer product pages.
Verification obligation: Acquire exact ordering codes and datasheet conditions, temperature/current/pulse/voltage derating, mechanical envelope, footprint and model validity. Preserve all release holds.

#### SCH106-12 — Shared context and pending authority
176 terminal interfaces and 116 shared-context components are evidence only. Do not advance other block acceptance. Preserve upstream BBM bias open and NKK/C&K shared-control authority discrepancy. Case 1 provisional preference, case 8 alternative, neither selected.
Source basis: Accepted standard; original registers.
Verification obligation: Review SCH106 proposal independently and obtain separate user acceptance before documentation-only checkpoint. No inventory reconstruction, placement search, candidate generation, routing, waiver or PCB change.

### Inherited anchors (unchanged; mm)

- TP901.1 / H901.2: 12.3384601956646 mm (full precision retained in JSON source record).
- TP902.1 / H901.1: 5.10015686033282 mm (full precision retained in JSON source record).
- TP903.1 / H901.3: 58.3082326948777 mm (full precision retained in JSON source record).
- TP904.1 / H901.4: 56.4 mm (full precision retained in JSON source record).

### Authority and release boundary
Current accepted coverage remains 161/286 components and 418/672 terminals. Only after separate acceptance could it become 183/286 and 463/672. All inherited constraints and original witnesses remain unchanged. All four release permissions false. No PCB or repository mutation.

## Governing SCH107 acceptance notice — 10 December 2026

**Status: FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN. NOT FOR FABRICATION.** User explicitly accepted the SCH107 proposal and four peer-review clarifications on 10 December 2026. All previously accepted text remains byte-for-byte above and the original authenticated SCH107 proposal increment follows verbatim. This governing notice supersedes the proposal-only status, historical coverage and next-action statements in that increment for functional characterisation only. Numerical allocation, placement compliance, layout acceptance and release remain open.

Baseline ab9548e07046498f43a694f1eb9bdc3d1b52b862; proposal archive S35B_R02_PH07C3C_SCH107_AUTHORITY_REVIEW_PROPOSED_20261210T182301738068Z; manifest SHA-256 E17426B779BC80300DEDA7BE517E714551F51655CAEB6515553E756EC47B4BFB; executed worker SHA-256 3611DE7ABE852939F484FFAFE95ADFB3A53B70330CA937AE550E36574ACA67FF; proposed cumulative standard SHA-256 B39F81160C189108BD8EBD44ED38A69D7409E9B5E3988926955877E75126BB1F. All eight SCH107 supplementary requirements accepted as requirements and open verification obligations. Scope: 42 components (41 native, one logical), 91 named terminals (90 common, one source-only), 28 inherited edges, eight TP anchors, 176 external interfaces, 114 shared-context components, 309 nested terminal records. Terminal A/B/D 66/24/1; edge A/B 24/4. Cumulative 225/286 components and 554/672 named terminals; context not additional coverage. All 170 inherited edges, 42 anchors and eight witnesses retained; no new numerical limit.

### Accepted peer-review clarifications

1. Cutoff definition: the archived ideal cutoff uses the half-power amplitude criterion −3.0102999566398125 dB (1/√2), not exactly −3.000 dB. Nominal half-power cutoff 15.041036215752719 Hz; exactly −3.000 dB gives 15.050083860319614 Hz. This does not change AE-049 or the archive; use the half-power definition for reproduction.
2. Absolute tolerance versus matching: source corresponding-component L/R matching intent ≤1% is not proof of the ≤0.10 dB integrated L/R criterion. Independent ±1% capacitor/±0.1% resistor corners give 0.7358476937916141 dB sampled spread; the illustrative coherent ±0.5% capacitor and ±0.1% resistor split gives 0.4013702954809286 dB at 10 Hz. RUN10 shall discriminate absolute accuracy, corresponding L/R matching, within-section relationships, temperature/ageing tracking and assembled response. Measured part selection may be economical, but no procurement or numerical matching allocation is approved. Retain current values and technology; quantitative allocation CLOSE_BEFORE_FAB.
3. Stage B peaking and headroom: nominal isolated Stage B peaks at approximately 17.82 Hz, gain 1.4129 (+3.0021 dB) relative to Stage B input, not POST_EQ. Stage A attenuates in this region. RUN08 shall assess correlated internal-node amplitudes, finite amplifier behaviour and tolerance-dependent response, not multiply unrelated worst-case stage gains. No new signal or rail limit.
4. Loading and bias: ideal calculations assume ideal source/followers and exclude external load effects; both filter sections remain driven, but equal loading in both actual switch states is not established. Include actual SCH104 input capacitance, leakage, selector resistance, off-contact coupling and BBM in operating/parasitic qualification. Upstream BBM bias remains OPEN; no new resistor, discharge network or topology change approved.

All earlier acceptance notices, numerical criteria and obligations remain in force. Retain ±17 V nominal; actual rail tolerance OPEN. NKK/C&K shared-control authority, upstream BBM bias, RUN08–RUN14, actual part and PDN qualifications, system grounding and fault-energy survival remain OPEN. Case 1 provisional preference; case 8 alternative; neither selected. TP503/C5093 projected gap ~0.1983 mm remains OPEN. Preserve 28 service masks, eight supports, four TE columns, seven controls, H802, all mechanical/native/connectivity/DRC/probe/assembly/service obligations, final lean design pack and clean-room reproducibility. No placement search, inventory reconstruction, candidate/PCB modification, routing, relaxation, waiver, layout/BOM freeze or manufacturing release. All four release permissions false.

### Authenticated original SCH107 proposal increment (verbatim)


## SCH107 — proposed functional authority increment (NOT ACCEPTED)

Classification: FUNCTIONAL_REVIEW_PROPOSED_NUMERICAL_AUTHORITY_OPEN. Source HEAD ab9548e07046498f43a694f1eb9bdc3d1b52b862. Proposal only; separate independent review and user acceptance required before any governed Git checkpoint. Not PASS_FOR_LAYOUT.

Scope: 42 components (41 native, one logical), 91 named terminals (90 common, one source-only), 28 inherited electrical edges, eight TP anchors, 176 external same-net terminals, 114 shared-context components, 309 nested terminals. Context is not additional coverage. Accepted 183/286 and 463/672; if accepted 225/286 and 554/672.

### SCH107-F01 — Topology

Proposed functional authority: Retain two unity-gain Sallen–Key sections per channel; preserve actual C1/C2/R1/R2 and U700/U750 identities; follower feedback 1–2 and 7–6, output isolation outside feedback.

Open verification: Verify source/native and routed continuity; finite amplifier response and load stability.

### SCH107-F02 — Direct-only DR-039

Proposed functional authority: C30060/C35060 1 µF PET class, R30060/R35060 330 kΩ 1%; no common pre-split or post-selector capacitor; both filters continuously driven.

Open verification: Verify LF response, capacitor insulation/leakage/charge and actual downstream bias/loading; RUN09/10/12.

### SCH107-F03 — Switch and bias

Proposed functional authority: SW1071 FILTER 1–2/4–5, DIRECT 1–3/4–6. H10703 and ROOT__RUMBLE_BYPASS logical context only. Actual NKK/C&K control discrepancy remains open. BBM may float U401 inputs; downstream 2.2 MΩ paths do not cure upstream BBM.

Open verification: Establish physical pin mapping, contact voltage/current and dry-circuit limits, timing/bounce/off capacitance, transition states, actual U401 bias, mute sequence and RUN12 at balanced output. No substitution.

### SCH107-F04 — Timing and matching

Proposed functional authority: 470 nF film timing capacitors, 0.1% resistors; source L/R capacitance matching ≤1% intent is not absolute capacitance tolerance. Do not equate body envelope with approved MPN.

Open verification: RUN10/11: actual dielectric, tolerance, tempco, ageing, measurement conditions, pair selection/tracking and correlated vs independent variations; integrated response and noise.

### SCH107-F05 — Parasitic mechanisms

Proposed functional authority: Protect capacitor midpoints, noninverting nodes, feedback loops, quiet R2/bias returns and switched commons from output/rail/chassis/control coupling; driven nodes have finite impedance. No arbitrary clearance or plane cuts.

Open verification: Extract mutual and shunt capacitances, leakage, common impedance, trace R/L and finite source/output impedance; allocate approved error budget then derive geometry.

### SCH107-F06 — PDN and headroom

Proposed functional authority: ±17 V nominal, tolerance open; 34 V nominal total; preserve HF 100 nF and bulk 10 µF, negative electrolytic polarity, short HF supply/return loop; no additional 0VA/CHASSIS bond.

Open verification: Verify rail extrema against manufacturer recommended operation, actual decoupling impedance, current/headroom, recovery, PSRR and fault energy. RUN08/13/14 and accepted SCH106 qualifications remain open.

### SCH107-F07 — Acceptance criteria

Proposed functional authority: Retain AE-049 §7–8 integrated limits and DR-039 branch-local selection. Ideal model and RUN04 evidence do not substitute for current integrated qualification.

Open verification: Verify all relevant cartridge/gain/EQ/filter/matrix/load/rail states and sampled/continuous response, L/R, noise, transient, overload and recovery against approved criteria.

### SCH107-F08 — Inherited constraints

Proposed functional authority: Retain 28 SCH107 edges, eight TP anchors and all global 170/42/eight witnesses; no proposed distance changes. Sensitivity A/B/D is not numerical authority.

Open verification: Preserve 28 service masks, eight supports, four TE columns, seven controls, H802, native/mechanical/physical/DRC/probe/assembly/service obligations and four release holds; no selection or waiver.

### Existing numerical authority — unchanged

AE-049 §7: integrated filter cutoff 15 Hz ±5%; 20 Hz ≥ −0.60 dB, 30 Hz ≥ −0.10 dB, 10 Hz ≤ −13.5 dB, 5 Hz ≤ −36 dB; peaking ≤ +0.10 dB above 20 Hz; L/R mismatch ≤0.10 dB from 10 Hz to 20 kHz. §8: bypass loss at 20 Hz preferred ≤0.10 dB, hard ≤0.20 dB; at 50 Hz preferred ≤0.05 dB; no LF interaction. No new limits proposed. Source-model assertions are nominal analytic checks, not new acceptance authority.

### Analytical results and evidence boundary

For ideal unity followers, H(s)=s²/[s²+s(C1+C2)/(R2 C1 C2)+1/(R1 R2 C1 C2)]. f0=1/(2π√(R1R2C1C2)); Q=√(R2/R1)√(C1C2)/(C1+C2). Stage A 20.8 kΩ/24.3 kΩ; stage B 8.66 kΩ/59 kΩ; each 470 nF/470 nF. Cascade H_A H_B. Direct H=sRC/(1+sRC), ideal τ=0.33 s.

Ideal nominal cutoff 15.041036 Hz; at 20 Hz -0.459623 dB; direct at 20 Hz -0.002525 dB. AE-067 historical RUN04: cutoff 15.044700 Hz, 20 Hz −0.460963 dB, direct −0.002524 dB; internal selector 3.788 mV peak, conservative 250 mV step 1% settlement 1.592235 s. Different ideal vs simulation conditions; no balanced-output RUN12 closure.

Analytical archive includes sampled independent ±1/5/10% capacitor, ±0.1% resistor corners; no exact part tolerance is inferred. Opposite-channel spread without matching is not matched-pair qualification. No finite source/follower, thermal, rail, switch bounce, off-contact capacitance, leakage, board extraction or load model included. Treat high-frequency 22.6 kΩ resistive input asymptote only as ideal approximation; actual input load complex. R1/R2 thermal noise and direct 330 kΩ open-circuit noise require full transfer weighting.

Independent ±1% capacitor corners yield 0.7358 dB maximum sampled interchannel spread; ±5% yield 3.4124 dB. A hypothetical coherent ±0.5% capacitor split with ±0.1% resistor split yields 0.4014 dB at 10 Hz. Neither independence nor coherent signs are actual measured pairing. Existing ≤0.10 dB L/R criterion requires RUN10 sensitivity and actual matching allocation. The ±1% bracket reaches −0.107886 dB at 30 Hz, outside the −0.10 dB criterion.

At 20 Hz the ideal input impedance magnitude is about 25.67 kΩ; at 20 kHz about 22.63 kΩ; both branches draw current. Loading_samples includes complex POST_EQ, stage A and stage B feedback currents per volt, excluding external loads and rail current. A 10 Vrms illustrative input implies ~0.442 mArms POST_EQ load at 20 kHz and 14.142 V peak signal; this is not an approved maximum. Stage B high Q requires internal-node and overload assessment, actual switch contact voltage/current, output compliance, common mode, rail asymmetry, temperature and transient recovery. The 330 kΩ open-circuit Johnson noise at 293 K is about 73.1 nV/√Hz; not the in-circuit noise. Example 1 pF at 20 kHz and 10 Vrms injects 1.257 µArms displacement current; resulting error depends on complex victim impedance, including unselected throws and BBM. No parasitic budget assigned.

Component evidence: OPA1656 SOIC-8 identity, TI product/datasheet conditions; 53 MHz GBW at gain 100 is not 20 MHz unity-gain bandwidth. 36 V recommended supply maximum and 40 V absolute maximum are not interchangeable; actual ±17 V rail tolerance remains open. WIMA MKS2 0.47 µF 63 V body class 7.2×3.5 mm P5; direct 1 µF 63 V footprint 7.2×5 mm P5, actual exact MPN and tolerance remain open. NKK UB226SKG03N-5C BOM versus C&K 7201SYCBE release hold remains open; no physical contact ratings adopted. Source builder logical symbol metadata does not itself qualify actual native hardware.

All accepted SCH101–106 dispositions and clarifications remain in force, including SCH106 PSU loading, fault-energy, system-grounding qualifications and open RUN13/RUN14, part and PDN obligations. Preserve case 1 provisional preference, case 8 alternative, neither selected; TP503/C5093 projected gap ≈0.1983 mm remains open. Preserve all release holds, Node.js CI warning deferred, final lean design pack and clean-room reproducibility. No placement search, inventory reconstruction, PCB/candidate modification, routing, relaxation, waiver or manufacturing authority.

## Governing SCH108 acceptance notice — 11 December 2026

**Status: FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN. NOT FOR FABRICATION.** User explicitly accepted the SCH108 proposal and five peer-review clarifications on 11 December 2026. All previously accepted text remains byte-for-byte above and the original authenticated SCH108 proposal increment follows verbatim. This governing notice supersedes the proposal-only status, historical coverage and next-action statements in that increment for functional characterisation only. Numerical allocation, placement compliance, layout acceptance and release remain open.

Baseline 791540109a6f4cd036735849dd0901498a694a61; proposal archive S35B_R02_PH07C3C_SCH108_AUTHORITY_REVIEW_PROPOSED_20261211T062321644061Z; manifest SHA-256 DF0BFAD3170FFB6A26A8D046C963EC5BEEEEAD050F1AC7C10A7C752785D7136B; executed worker SHA-256 4D29CDBEBA737999CC478C811D5710FF3E3C192633955E8B4623BCA083FD32EC; proposed cumulative standard SHA-256 228D4582B761F8A7CE5D0DE2A92861C5FB873AA437F6C9E2B215922BF912C0D3. All nine SCH108 supplementary requirements accepted as requirements and open verification obligations. Scope: 44 components (41 native, three source-only), 101 named terminals (90 common, seven source-only, four PCB-only mechanical retention pads), 30 inherited edges, eight TP anchors, 177 external interfaces, 116 shared-context components, 320 nested terminal records. Terminal A/B/D 72/24/5; edge A 30. Cumulative 269/286 components and 655/672 named terminals; context not additional coverage. All 170 inherited edges, 42 anchors and eight witnesses retained; no new numerical limit.

### Accepted peer-review clarifications

1. Output impedance and matching: the datasheet 40–60 ohm differential range does not imply independent 20–30 ohm per-leg tolerances. RUN10 shall discriminate differential impedance, individual leg impedance and correlation, ferrite DCR/impedance matching, RF shunt capacitance matching and harness/PCB imbalance. Retain nominal 25 ohm per-leg model; no new matching tolerance.
2. Passive mode conversion: define VDM=V+−V− and VCM=(V++V−)/2. Archived DM-to-CM ratio uses resulting differential output as denominator; CM-to-DM uses applied common-mode voltage. Do not interchange normalisations or infer actual THAT1646 CMRR. Ideal common AC reference for chassis and signal is a model assumption, not a physical bond.
3. Loaded versus open-circuit ceiling: the analytical 10 Vrms source is open circuit, not a redefinition of the governed system output ceiling. At 50 ohm differential source impedance and 2 kohm load, 10 Vrms open circuit gives 9.756098 Vrms loaded; 10 Vrms loaded requires 10.25 Vrms open circuit in this ideal model. RUN08 shall establish actual loaded compliance, internal amplitudes, current capability, clipping and recovery.
4. PRE90 operating envelope: AE-076A nominal ±17 V result 9.071872 Vrms versus published 9.3 Vrms sensitivity (0.215720693 dB margin). Sensitivity is not an authenticated absolute clipping limit; cartridge, gain tolerance and recording level may be material. Preserve gain architecture and high-gain operating-envelope verification; no attenuation or gain change without RUN08/RUN10 evidence.
5. Fault charge and energy: time to add 1 V assumes constant initial current; resistive feed current decreases with rising rail voltage. Do not apply feed-current limitation to stored external capacitor discharge without establishing its separate discharge impedance. RUN14 shall discriminate continuous feed, stored-charge injection, regulator reverse behaviour and rail peak/duration. Pre-fabrication obligation only; no fault-survival claim or uncontrolled physical fault-test permission.

All earlier acceptance notices, numerical criteria and obligations remain in force. Retain ±17 V nominal; actual rail tolerance OPEN. NKK/C&K shared-control authority, upstream BBM bias, RUN08–RUN14, actual part and PDN qualifications, system grounding and fault-energy survival remain OPEN. Case 1 provisional preference; case 8 alternative; neither selected. TP503/C5093 projected gap ~0.1983 mm remains OPEN. Preserve 28 service masks, eight supports, four TE columns, seven controls, H802, all mechanical/native/connectivity/DRC/probe/assembly/service obligations, final lean design pack and clean-room reproducibility. No placement search, inventory reconstruction, candidate/PCB modification, routing, relaxation, waiver, layout/BOM freeze or manufacturing release. All four release permissions false.

### Authenticated original SCH108 proposal increment (verbatim)


## SCH108 — proposed functional authority increment (NOT ACCEPTED)

Classification: FUNCTIONAL_REVIEW_PROPOSED_NUMERICAL_AUTHORITY_OPEN. Source HEAD 791540109a6f4cd036735849dd0901498a694a61. Proposal only; independent review and separate explicit user acceptance required before checkpoint. Not PASS_FOR_LAYOUT.

Scope: 44 components (41 native, three source-only), 101 named terminals (90 common, seven source-only, four PCB-only named mechanical retention pads), 30 inherited electrical edges, eight TP anchors, 177 external same-net terminals, 116 shared-context components, 320 nested terminals. Context not additional coverage. Accepted 225/286 and 554/672; if accepted 269/286 and 655/672.

### SCH108-F01 — Driver and feedback topology

Proposed functional authority: Retain U8001/U9001 THAT1646 SOIC-8, exact pin mapping, +6.021 dB nominal differential gain, 25 ohm per-leg/50 ohm differential typical source model, and four OUT-to-SNS capacitors on the driver side of the beads. No remote sense after protection.

Open verification: Verify finite driver input/output impedance, actual pin mapping, gain, DC, signal balance, common-mode loop, stability and current/voltage headroom; AE-069/070 model boundary retained.

### SCH108-F02 — Mute and upstream interface

Proposed functional authority: SW801 RUN 1-3/4-6; MUTE 1-2/4-5 to quiet 0VA; preserve H10803 logical alias only. R511/R521 100 ohm isolation preceding finite THAT1646 input. NKK/C&K hardware discrepancy remains OPEN.

Open verification: RUN12: actual BBM, bounce, leakage, contact mapping and dry-circuit rating, both channel transition orders, offset and balanced-output transient with real load. Do not assume upstream BBM is cured by the downstream mute or internal input resistance. Preserve MUTE-select-RUN operating rule.

### SCH108-F03 — Sense capacitor and common mode

Proposed functional authority: Retain Panasonic ECEA1VN100U 10 uF 35 V bipolar, D5 x H11 mm P2, exact AE-075A footprint. Short local OUT/SNS loops, protect sense nodes from connector-side RF/fault current and do not turn retention pads into nets.

Open verification: RUN06/09/10/12: assess actual leakage, ESR/loss, capacitance mismatch, temperature/ageing, common-mode/DC, noise, low-frequency single-ended response and transient stress; check 11 mm body/service clearance.

### SCH108-F04 — Ferrites and RF return

Proposed functional authority: Retain four 0805 series ferrite placeholders and four connector-side 100 pF C0G 100 V minimum shunts to CHASSIS. Final ferrite MPN open. Preserve physical separation of protected/unprotected routes, low-inductance RF chassis return and closely matched HOT/COLD path impedances.

Open verification: RUN10: discriminate actual candidates over specified frequency, DCR, current/bias, pulse rating, temperature, tolerance, clamp parasitics and cable loading; vendor MHz models only in declared domain. Extract return path and RF differential/common-mode conversion; no arbitrary plane split or new chassis bond.

### SCH108-F05 — Output clamps and fault current

Proposed functional authority: Retain eight Vishay S1G SMA clamps, cathode pin 1; positive clamp K to +17 V/A to protected output, negative K to protected output/A to -17 V. Keep fault loops local and segregated from sense/quiet reference; no generic 1N4004 substitution.

Open verification: RUN14: realistic powered/unpowered, one/both-leg, make/break and asymmetric faults with stored charge; measure pin/rail voltage, pulse current/energy, reverse regulator behaviour, capacitor polarity, opposite-channel coupling and all device limits. S1G surge rating is not system survival.

### SCH108-F06 — Balanced harness and chassis

Proposed functional authority: Retain H801/H802 Molex 5055780221, 5055700201, 5055721200; pin 1 HOT, pin 2 COLD; pads 3/4 unconnected retention. Short twisted HOT/COLD pair; J8001/J9001 NC3MD-L-B-1, pin 1 and shell explicit local CHASSIS bond; no 0VA conductor or incidental anodised-panel bond.

Open verification: Verify connector orientation, harness strain relief, insertion/removal/retention/clearance, H802, chassis continuity, actual loop geometry and native/routed mapping. Preserve R909 sole intended 0VA-CHASSIS link; no new bond.

### SCH108-F07 — PRE90 and loading

Proposed functional authority: AE-075G 2 kOhm application compatibility and AE-076A +/-17 V targeted requalification retained, distinct from AE-049 normal load set. High-gain operating margin remains small; 9.3 Vrms at 0 dB is sensitivity, not demonstrated absolute overload threshold.

Open verification: RUN08 and commissioning: confirm actual high-gain operating envelope, gain/EQ/cartridge state, PRE90 settings and load, clipping/recovery; retain RUN06 load/cable stability and dynamic THD bench gates.

### SCH108-F08 — PDN and headroom

Proposed functional authority: Retain +/-17 V nominal, actual rail tolerance OPEN; 100 nF local HF and 10 uF bulk per rail/driver, negative electrolytic polarity. Protect quiet reference from output/fault return currents. Recommended +/-18 V maximum and +/-20 V absolute ratings are distinct; 18 Vrms datasheet performance is not current system headroom.

Open verification: RUN08/13/14: actual rails/asymmetry/start-up/load, supply current, impedance and fault-energy interactions; preserve accepted SCH106 PSU and grounding obligations. Unbalanced/grounded-leg swing is not symmetric balanced swing.

### SCH108-F09 — Numerical and physical boundary

Proposed functional authority: Retain all 30 local inherited edges, eight anchors and global 170 edges/42 anchors/eight witnesses. A/B/D sensitivity is qualitative, no new distance limit. Preserve all prior standards, masks, supports, control/connector service and placement obligations.

Open verification: Complete routed extraction, native/physical/DRC/service/probe/assembly and system qualification before release. No placement selection, geometry relaxation, waiver or routing authority.

### Existing numerical authority — unchanged

AE-049 §13: XLR differential DC preferred <=10 mV, maximum 25 mV; CM DC preferred <=100 mV, maximum 250 mV. §14 mute transient preferred <=100 mV peak, max 250 mV; live switching preferred <=1 V peak, >1 V requires review, no saturation/instability. Settle within 1% in 100 ms except documented DR-039 LF transient. §15 100k/20k/10k balanced normal loads gain variation <=0.10 dB, peaking <=0.10 dB 20 Hz–20 kHz, stable; 600 ohm stress stable, record gain droop/distortion. AE-075G distinct 2k PRE90 discriminator <=0.30 dB insertion vs 100k and <=0.10 dB peak; AE-076A current nominal rail requalification. §18 all device, rail, clamp, capacitor and regulator survival constraints; historical +18 V wording not silently adopted. §19 stability and >=45 degree/6 dB margin where obtainable, otherwise appropriate transient and bench evidence. No new limits.

### Analytical and manufacturer evidence boundary

THAT 600078 Rev05 specifies 4k minimum/5k typical input, 40/50/60 ohm differential source impedance, recommended +/-4 to +/-18 V, +/-20 V absolute rails, tests predominantly +/-18 V and 600 ohm at 25 C. Retain the controlled 25 ohm/leg typical semantics; no per-leg tolerance correlation implied. Figures 5/8 support the sense capacitors and connector-side ferrite/RF/clamp arrangement. Panasonic exact product: 10 uF +/-20%, 35 V bipolar, D5 x H11 mm P2, 85 C category, max listed leakage 13.5 uA and loss angle 0.15 under manufacturer conditions; 43 mArms at 120 Hz, 2000 h endurance test. Not a guaranteed in-circuit noise, ESR or service-life bound. Vishay S1G 400 V, 1 A average, 40 A nonrepetitive 8.3 ms half-sine at datasheet conditions; not a generic arbitrary-pulse rating. Exact order suffix open.

AE-075G historical +/-18 V result: worst 2k insertion vs 100k 0.209239 dB, high-gain 9.098397 Vrms. AE-076A current +/-17 V targeted result: same loss 0.209239 dB, severe margin 3.9128 dB, high-gain output 9.071872 Vrms at 4.66 Vrms driver input; recomputed margin to 9.3 Vrms 0.215721 dB. Not absolute overload or commissioning closure. RUN06 historical normal-load simulation, RUN07 nominal AC surrogate only; no large-signal periodic THD, noise, transient stability or fault transfer of qualification.

Analytical archive: simple differential resistive dividers at 40/50/60 ohm; 100 ohm upstream isolation with 4k/5k driver input; 8/10/12 uF ideal capacitor reactance; passive two-leg sensitivity with hypothetical shunt and DCR mismatch, matched cable capacitance and ideal AC reference. These are not actual ferrite part parameters or the THAT1646 common-mode servo; no quantitative allocation. Fault charge illustrations use hypothetical 48 V/6.81k feed, fixed 0.7 V drop, initial 17 V rail, ideal 470/940 uF reservoir, constant initial current/no sink. Stored external capacitor energy is separate, not a predicted injected waveform. No physical fault test permission.

All earlier accepted dispositions and qualifications remain in force, including ±17 V nominal, rail tolerance OPEN, NKK/C&K discrepancy, upstream BBM bias, RUN08–RUN14, actual parts, PSU, grounding, PDN and fault energy. Case 1 provisional preference, case 8 alternative, neither selected. TP503/C5093 projected gap ~0.1983 mm OPEN. Preserve 28 service masks, eight supports, four TE columns, seven controls, H802, all four holds, Node.js warning deferred, final lean design pack and clean-room reproducibility. No placement search, reconstruction, PCB/candidate modification, routing, relaxation, waiver, layout/BOM freeze or manufacturing release.


---

## Governing SCH109 acceptance notice — 11 December 2026

**Status: FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN. NOT FOR FABRICATION.** User explicitly accepted SCH109 after independent proposal review on 11 December 2026. All nine supplementary requirements and four governing clarifications are accepted as functional dispositions only. The original proposal is reproduced verbatim below; its proposed wording is historical and governed by this notice.

Proposal archive: `S35B_R02_PH07C3C_SCH109_AUTHORITY_REVIEW_PROPOSED_20261211T141541447367Z`; manifest SHA-256 `4AE96F879A67911D1C726B8AC6D37F23BC8231BA340CF9A66DECCD9A16308118`; proposal standard SHA-256 `8C53CFA294469BD845FB483608054006F0D623291E9E95EB92B5D858E7AA2DFC`. Independent review: 14 payload hashes, 689 source-record occurrences, 39 Git source blob identities, seven logical interfaces, 36 analytical comparisons and 1,696 witness comparisons.

### Governing clarifications

- LED current authority: retain 8.2 kOhm / 1% and AE-076A fixed 2.4 V design assumption at nominal 17 V (1.780488 mA). BOM 1.9 mA is approximately 6.7% above this calculation and is documentation debt, not a resistor change. Actual LED I-V, rail extrema and temperature remain OPEN.
- Indicator return impedance and dynamics: equal branch currents cancel algebraically only at an ideal common reference. For signed branch-current magnitudes the victim disturbance is Z_v+(f) I_+(f) - Z_v-(f) I_-(f); cancellation depends on both currents and transfer impedances. Matching resistors alone is insufficient. Vishay 83029 typical 50 pF at zero reverse bias and 1 MHz is not the installed forward-biased incremental capacitance or a guaranteed maximum. Retain actual LED dynamics, harness parasitics and distributed transfer impedance for whole-board review; no allocated limit.
- Fault and assembly recoverability: reverse overstress is possible despite current limiting. Verify polarity, actual termination, insulation, strain relief and service arrangement. Replacement of either indicator without board respin or destructive modification is a controlled recoverability objective, not approval of connectors, protection circuitry or PCB features. TP9901/TP9902 remain diagnostic nodes, not approved flying-lead solder terminations.
- Control authority discrepancy: separately reconcile intended final NKK/C&K part designation, source/BOM/current-facing records, actual native footprint/contact mapping and installed physical/electrical qualification. None is closed by functional acceptance. TE MRJE3404 / 1825537-3 remains sole selected matrix part; no substitution or reopening.

Accepted cumulative coverage 282/286 components, 672/672 named terminals. Four mechanical-only records MH1–MH4 remain. All inherited constraints, witnesses, existing numerical authority and four release holds remain unchanged. No new numerical limit, PCB change, selection, waiver, routing, layout/BOM freeze or manufacturing release. Overall placement acceptance OPEN.

### Authenticated original SCH109 proposal (verbatim)


---

## SCH109 proposed functional authority increment — NOT FOR FABRICATION

Classification: FUNCTIONAL_REVIEW_PROPOSED_NUMERICAL_AUTHORITY_OPEN. Independent review and separate explicit user acceptance required. The complete previously accepted standard is retained byte-for-byte.

13 components (4 native, 9 source-only), 17 terminals (6 common, 11 source-only), 0 inherited edges, 2 anchors, 192 external interfaces, 124 shared-context components and 341 nested context terminals. Logical control declarations and electrical off-board hardware are distinct. Proposed terminal class B 10 / D 7, anchor B 2; classes are not numerical authority. If accepted, 282/286 components and 672/672 named terminals; four mechanical-only records remain.

### SCH109-F01 — Logical versus physical control identity

All seven ROOT__ control nets are source-only command representations, not additional electrical copper or additional switches. Reconcile exact logical endpoints and retain physical contact authority in SCH103/SCH105/SCH107/SCH108.

Qualification OPEN: Verify logical-to-physical mapping, source/native ownership, exact installed MPNs, contact/pad and detent maps, and seven-control assembly. No additional circuitry or duplicated physical hardware.

### SCH109-F02 — Indicator circuit and polarity

Retain R906 and R907 8.2 kOhm 1%, both off-board TLLG4401 indicators and controlled +17 V / 0VA / -17 V topology; LED901 A at positive drive, K at 0VA; LED902 A at 0VA, K at negative drive. AE-076A 2.4 V assumption governs the nominal calculation; BOM 1.9 mA annotation requires reconciliation, not a value change.

Qualification OPEN: Verify actual MPN, resistor rating/derating, rail extrema, actual LED I-V versus temperature and optical visibility. LED indication is not precision rail monitoring.

### SCH109-F03 — Return-current interference

Indicator branches source/sink opposite signed currents at 0VA. Equal nominal current is not evidence of cancellation of distributed return voltage, ripple, startup, or asymmetry. Preserve quiet reference and do not add a ground bond or prescribe a split plane.

Qualification OPEN: Extract current and shared return transfer impedance with actual harness, PCB stack-up and regulator behaviour; qualify one-rail, asymmetry, startup/shutdown, ripple and coupling under RUN13 and applicable system noise evidence. No allocated limit.

### SCH109-F04 — Harness and chassis isolation

Retain central-spine panel LEDs and short flying-lead concept. Evaluate actual outbound/return loop, lead fixation, abrasion, magnetic/electric coupling to cartridge/EQ, isolation from conductive bezel and metalwork, service and removal. R909 remains sole intended fitted 0VA-CHASSIS link.

Qualification OPEN: Establish actual solder/termination and strain-relief method, installed lead lengths and routes, panel/bezel insulation and continuity. No assumption that TP pads are approved harness terminals; no added connectors or screening hardware.

### SCH109-F05 — Fault and reverse stress

TLLG4401 reverse absolute maximum 6 V; a reversed indicator on a nominal 17 V branch cannot be assumed safe because of series resistance. Distinguish open, short, reversal, lead-to-chassis contact, and abnormal rail sequences. Short-circuit arithmetic excludes harness, dynamic source and protection response.

Qualification OPEN: Assess safe assembly polarity and inspection, device/resistor/harness fault stress, return injection and rail fault behaviour under RUN13/RUN14 as applicable. No physical fault-test permission or protection circuit proposed.

### SCH109-F06 — Rotary selection and physical authority

Retain NKK NR01105ANG13-2C bass and -2A treble exact part selection and separate SCH103 branch/contact obligations. Retain TE MRJE3404 / 1825537-3 sole matrix selection, true 3P4T, four-position BBM and AE-041 truth table. Historic C&K matrix is not a fallback.

Qualification OPEN: Verify installed indexing, pad numbering, anti-mirroring, clearances, positive tolerance stack, mechanical load paths and contact operating envelope; RUN10/RUN12 remain OPEN.

### SCH109-F07 — Rumble and mute authority discrepancy

BOM/SCH109 designate NKK UB226SKG03N-5C; decision and release records retain C&K 7201SYCBE as earlier/live authority and distinguish NKK selected-next. The conflicting live-BOM wording is not silently resolved. Do not promote part selection, native geometry or fit to qualified implementation.

Qualification OPEN: Require separate governed source/BOM/decision/release/native reconciliation, installed part and contact qualification, actuation/latching, B.Cu footprint, apertures and RUN10/RUN12. Preserve upstream BBM bias issue and MUTE-MATRIX-RUN operating procedure.

### SCH109-F08 — Test-point and physical constraints

Retain both inherited TP anchors exactly: TP9901 to R906.1 and TP9902 to R907.1. No additional inherited edge in SCH109. Class B sensitivity is not authority to relax any anchor, probe or service requirement.

Qualification OPEN: Validate actual probe access, voltage reference, isolation, test method, adjacent harness/cover/shield geometry and all retained witnesses; preserve all 170 edges, 42 anchors and eight witnesses. No new limit.

### SCH109-F09 — Whole-board dependency

Retain approved future whole-board layout-rule gap review after SCH109 and mechanical-only acceptance and before numerical routing rules/final placement freeze. All eleven topics and screening subtopics in FUTURE_SCOPE are approved scope only.

Qualification OPEN: Record scope in next governed working-state checkpoint; compare removable individual SCH101 L/R cans, chassis-mounted partitions and conditional SCH103 screening; no hardware/footprint/bond/stack-up decision. Apply one-off recoverability and maintain final lean design pack.

Analytical boundary: AE-076A nominal 17 V, 8.2 kOhm and fixed 2.4 V forward assumption give 1.780488 mA, 25.995122 mW resistor dissipation and 4.273171 mW LED dissipation per branch. Fixed 1.9/2.4 V and 1% resistance samples are illustrative, not guaranteed LED/rail extrema. At 17 V and 8118 ohm a shorted LED gives 2.094112 mA and 35.599901 mW resistor dissipation, not a dynamic or fault-survival qualification. Vishay document 83029 Rev 2.7 (05-Jul-2022), pages 1-2, lists 1.9 V typical / 2.4 V maximum at 2 mA and 25 C; 6 V reverse absolute maximum. No actual resistor rating or thermal margin assumed.

Retain all earlier accepted requirements, existing limits, eight witnesses, 28 service masks, eight supports, four TE columns, seven controls, H802, +/-17 V nominal rail authority, upstream BBM and NKK/C&K issues, RUN08-RUN14, all four holds and final lean design-pack/clean-room reproducibility. Case 1 provisional preference, case 8 alternative, neither selected; TP503/C5093 projected gap ~0.1983 mm OPEN. No layout/routing/BOM/manufacturing approval, no additional ground bond, no placement or candidate modification. Mechanical-only review remains next only after separately accepted and checkpointed SCH109.


---

## Governing mechanical-only acceptance notice — 11 December 2026

**Status: FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN. NOT FOR FABRICATION.** User explicitly accepted the authenticated MH1-MH4 proposal, MECH-01 through MECH-08 and the four peer-review clarifications on 11 December 2026. The original proposal increment follows verbatim; its proposal-only wording and prior coverage statements are historical and governed by this notice. Acceptance is functional authority only, not physical qualification.

Accepted cumulative coverage: 286/286 original components and 672/672 named electrical terminals. Four original unnumbered NPTHs remain unchanged. No new binding limits, migration, candidate selection, routing, layout/BOM freeze, prototype fabrication or manufacturing release. Overall placement and physical qualification OPEN. All four release permissions remain false.

### Governing peer-review clarifications

MECH-04: Evaluate every copper layer, but do not require identical exclusion regions on every layer. Derive layer-specific rules from drill registration and fabrication tolerances, conductive hardware contact and washer movement, laminate compression and damage, electrical isolation and dielectric integrity, and sensitive analogue reference-plane disturbance. Avoid unnecessary reference-plane discontinuities. Whole-board review must establish the appropriate layer-specific rules; no numerical rule allocated.

MECH-05: The two nominal 0.045 mm PH05B model separations are diagnostic only; neither proves an actual assembled gap or adequate preload. Qualify the complete clamping stack, tightening torque, thread engagement, support height variation, board thickness, coplanarity and deformation. No arbitrary torque or deflection limit without evidence.

MECH-07: Distinguish pre-fabrication design verification, separately authorised development prototype fabrication, physical prototype verification and qualification, and final manufacturing release. CLOSE_BEFORE_FAB must not create a circular dependency requiring physical qualification of a prototype before its separately authorised fabrication. No prototype fabrication permission or release-hold change is granted.

MECH-08: The selected-next eight-support architecture must be represented in the eventual placement constraint model before final placement acceptance. The whole-board review must explicitly account for mechanical architecture reconciliation and support envelopes. This is not authority to migrate the additional supports now.

### Authenticated original mechanical-only proposal (verbatim)


## MECHANICAL_ONLY — MH1-MH4 functional authority review (proposed)

Scope: 4 original board-only component records, zero named electrical terminals, four unnumbered non-plated through holes, zero new or associated mechanical named-terminal edges/anchors. Original inventory retained exactly. Accepted coverage 282/286 components and 672/672 named terminals; if separately accepted and checkpointed, 286/286 and 672/672. Physical qualification and overall placement acceptance remain OPEN. No candidate selection, geometry change, placement search, inventory reconstruction, numerical limit or release authorisation.

Authenticated input: MECHANICAL_PREFLIGHT.json SHA-256 28F2AD1B2DAD6982D0ACECA0FB2594B141867238541D3C9D4EFE64057ADCC3F1. Retain SCH109 authority HEAD 6c2c566adfcf25f69d7d69aca4a01775a30a378c; exact 191 cumulative payloads across 18 archives plus five additional PH05B payloads; prior exact-head CI 847 passed in 49.68s (run 48804510597, job 150051116201; not rerun for proposal).

Native geometry (KiCad coordinates, mm): MH1 (25,28), MH2 (235,28), MH3 (235,152), MH4 (25,152), each 3.2 mm NPTH. Board extent (20,20)-(240,168). Production and rollback footprint records match after excluding the rollback-only explicit duplicate_pad_numbers_are_jumpers no serialization line. The 8 mm Dwgs.User circle is NOT a qualified copper keepout. PH05B Option 2 development additions: ADD_A (100,89), ADD_B (103,160), ADD_C (160,89), ADD_D (157,160); separate TE P1 (113,89), P2 (147,89), P3 (113,153), P4 (147,153). These coordinates are evidence, not new native migration authority.

PH05B development model: 197 partial component solids, zero reported component hits, nine raw intersections, zero lid-removal samples in this archive. Actual clamping stack OPEN: nominal support top Z=16.000 mm, substrate bottom Z=16.045 mm, substrate top Z=17.555 mm, head lower face Z=17.600 mm. The two nominal 0.045 mm model separations are diagnostic, not assembled clearances, clamp qualification or binding tolerances. The nine raw intersections remain OPEN for individual disposition. No mechanical FEA, complete load/tolerance or complete harness/tool qualification is asserted.

### MECH-01 — Native identity and datum preservation

Retain MH1-MH4, exact locked native positions, unnumbered 3.2 mm NPTHs, pad UUIDs, board-only/BOM/placement exclusions and current 220 x 148 mm outline. The 8 mm Dwgs.User circle is drawing geometry, not a qualified copper keepout. No new mounting hole, footprint or electrical terminal is authorised.

Qualification OPEN: Reconcile production/rollback footprint identity and datums with released enclosure and hardware drawings before any separately authorised migration.

### MECH-02 — Architecture and independent load paths

Preserve AE-076B current architecture, four-hole native interim contract and PH05B Option 2 selected-next status as separate authority layers. Retain eight nominal PCB supports and four separate TE columns as development evidence; do not use the PCB or switch solder joints as the TE retainer load path. Retain seven direct PCB-mounted controls, carrier/reinforcement, H802 and service-mask obligations. No source or native migration.

Qualification OPEN: Reconcile the decision index six selected-next pillars versus PH05B eight, true carrier/rail fit, aperture/fastener/column interfaces and final load paths under a separate authority transaction.

### MECH-03 — Electrical isolation and chassis integrity

Mounting holes have no assigned electrical net. Conductive screws, washers, pillars, carrier, spider and cover must not create unintended 0VA-to-CHASSIS bonds or bridge electrical nodes. R909 remains the sole intended fitted 0VA-CHASSIS link; preserve existing chassis and protective bonding authority. No additional bond, shield attachment or insulation hardware selection.

Qualification OPEN: Verify actual hardware materials and installed electrical isolation/continuity including tolerances, wear, contamination, service and reassembly. Establish insulation requirements and validate with appropriate safe, de-energised methods before fabrication release.

### MECH-04 — Hardware, copper and tool envelopes

Distinguish nominal drill/pad geometry and drawing outlines from actual screw/head/washer/pillar, tool and tolerance envelopes. Derive enforceable all-layer copper, mask, via, component, underboard and tool/service exclusion rules from qualified installed hardware, not from the 8 mm drawing circle. Retain all inherited electrical constraints and TP access; do not allocate any new numerical clearance.

Qualification OPEN: Demonstrate actual fastener/washer seating and keepouts on both faces and all copper layers; check connector/harness and MH1/H101 interface, eight supports and four independent TE columns including assembly tools.

### MECH-05 — Tolerance, stiffness, preload and coplanarity

Nominal 16 mm support, 1.51 mm native board thickness and development model separations are not a clamping or stiffness qualification. Evaluate tolerance stack, thread engagement, tightening/preload, board deflection and solder-joint stress under control actuation and handling; do not infer positive margin from zero reported partial-model hits.

Qualification OPEN: Obtain actual hardware specifications, stack and assembly sequence; establish loads, coplanarity and deflection acceptance and verify by appropriate analysis and physical evidence. Individually disposition all nine PH05B raw solid intersections; retain RUN10/RUN12 and relevant existing qualification obligations.

### MECH-06 — Assembly, service and harness access

Preserve seven control sites, H802, 28 service masks and all retained witnesses. Retain actual NKK numbering/seating, UB226 cap/latched travel, TE indexing/retainer, mated connector and harness bend/strain relief/access as OPEN. PH05B lid-removal sample has zero candidates and zero samples; do not infer later lid evidence is invalid or claim full extraction qualification from PH05B.

Qualification OPEN: Prove installed assembly sequence, all access and tool sweeps, connector disconnection/reconnection, harness isolation and service/extraction path with complete component and enclosure representation. Retain one-off repairability and physical user access.

### MECH-07 — One-off build recoverability

Preserve the ONE_OFF_BUILD_RECOVERABILITY_STANDARD, lean final design pack, source and native geometry traceability, interface evidence and clean-room reproducibility. Physical configuration, selected hardware, isolation, tolerances and inspection must be reconstructible without relying on undocumented workshop assumptions.

Qualification OPEN: CLOSE_BEFORE_FAB: capture approved drawings, exact hardware and BOM, assembly/inspection sequence, tool access, qualified native geometry and evidence; reconcile remaining mechanical deviations and close all applicable holds through their own gates.

### MECH-08 — Governed mechanical supersession and review boundary

This is a functional authority review of four original board-only mechanical records, not acceptance of physical fit, selected-next migration, numerical routing limits, stack-up, screening hardware or final placement. Preserve all earlier accepted standards, existing limits, 170 edges, 42 anchors, eight witnesses, 28 masks, RUN08-RUN14, nominal +/-17 V rail authority, NKK/C&K and upstream BBM issues, and the four false release permissions.

Qualification OPEN: Separate governed source/BOM/decision/release/native reconciliation is required before implementation migration; case 1 remains provisional preference, case 8 alternative, neither selected; TP503/C5093 projected gap ~0.1983 mm OPEN. After explicit acceptance and documentation-only checkpoint, commence previously approved whole-board audio layout-rule and screening gap review; no screening hardware, footprint, ground bond, stack-up or numerical rule is approved here.

Retain all preceding accepted standard bytes unchanged; this appended section is proposal-only. No release gate is lifted.


---

## Governing whole-board functional authority acceptance notice — 14 December 2026

**Status: FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN. NOT FOR FABRICATION.** User explicitly accepted WB-01 through WB-11, SCR-01 through SCR-03, MECH-DEP, PR-01 through PR-04, and GC-01 through GC-03 on 14 December 2026, retaining all six R-WB risks OPEN and the proportionate verification methodology. The original authenticated proposal follows verbatim. Its proposal-only status and next-gate wording are historical and governed by this notice. This is functional scope/verification authority only, not numerical allocation, implementation or physical qualification. Existing accepted block-local and mechanical authority remains in force.

Accepted functional inventory remains 286/286 components and 672/672 named electrical terminals. No new numerical limits, stack-up, screening hardware, footprint, bond, support migration, placement candidate, PCB change, prototype fabrication or release permission. All four permissions remain false. Overall placement and physical qualification OPEN. Individual removable SCH101 L/R cans primary investigation, unscreened mandatory comparison, partition reserve and SCH103 conditional.

### Governing peer-review clarifications

GC-01 — WB-06 proportionate parasitic modelling: Conservative analytical bounds are sufficient where they demonstrate adequate margin. Targeted numerical extraction is required where simpler methods cannot resolve a consequential engineering decision. No blanket full-board extraction requirement, and no relaxation of performance requirements.

GC-02 — SCR-01 screening comparison methodology: The no-frame/no-lid, frame-only and complete-can configurations may initially be assessed analytically or through appropriate simulation. Physical comparative testing should be planned around a single build where practical. Assess any permanent screening-frame lands and associated copper separately from fitted metalwork. A lid-off comparison is not an unscreened control; no requirement to manufacture three PCBs.

GC-03 — Numerical allocation and placement sequencing: Numerical rule derivation and non-binding placement feasibility may proceed iteratively within separately governed transactions. Neither provisional geometry nor provisional numerical assumptions constitute accepted placement or routing authority.

### Authenticated original whole-board proposal (verbatim)


---

## Whole-board layout functional authority — proposed increment (NOT ACCEPTED; NOT FOR FABRICATION)

This increment supplements, not replaces, accepted block-local and mechanical authority. Existing governing acceptance notices prevail over historical proposal wording. It is a functional/verification scope proposal only. No numerical limit allocation, stack-up or screening selection, PCB geometry, routing, placement acceptance, support migration, prototype fabrication, layout/BOM freeze or manufacturing release. All four permissions remain false. No new component or terminal inventory. The authenticated preflight and accepted source remain the provenance.

### Cross-board verification method and engineering boundary

Use the actual circuit, operating modes, source/load, complex transfer, tolerances and existing controlled system acceptance criteria to derive per-mechanism budgets. Do not assign an entire system criterion to any one subsystem or claim that meeting a distance proxy establishes performance. Record each credible path and affected requirement, source and victim, conservative bound or model, assumptions, residual margin, evidence fidelity, verification method and gate. Use the least complex technically adequate evidence; escalate consequential uncertainty, not all possible fields or state combinations indiscriminately. No fabricated numerical rule. Reconcile overlapping allocations to avoid double-counting. Preserve accepted local functional requirements, all 170 edges/42 anchors, eight witness identities and 28 service masks; do not infer local placement pass from cross-board functional acceptance.

Distinguish pre-fabrication design verification, separately authorised development prototype fabrication, installed prototype verification, and final release. Apply the accepted one-off recoverability classifications CLOSE_BEFORE_FAB, ESCAPE_ROUTE_REQUIRED and BENCH_ONLY_ACCEPTABLE only to identified uncertainties with reasons, evidence, ownership and closure criteria. No permission to fabricate or default reliance on respin. Any defensive provision requires a specific residual uncertainty, non-degradation evidence and separate proposal. Do not turn installed-only evidence into a circular pre-prototype prerequisite. No relaxation of existing holds.

### WB-01 — Stack-up and reference continuity

Accepted basis: SCH101-5; SCH103 supply; SCH106-05/06; MECH-04/08.

Preflight proposed scope: Reconcile existing four-layer source and intended In1 0VA with fabricator stack, all-layer hardware exclusions, sensitive node capacitance and return continuity. No arbitrary plane split.

Start from the existing four-layer source definition: F.Cu/In1.Cu/In2.Cu/B.Cu, nominal 35 µm each; 0.10 mm prepregs, 1.24 mm core, 0.01 mm mask each side, source nominal total 1.60 mm. The production source has zero tracks, vias and zones; a historical intention to use In1.Cu for 0VA is not an instantiated plane or released layer assignment. Evaluate a substantially continuous quiet reference as a hypothesis, not an adopted stack. Check actual fab material and registration, reference changes, return detours at hardware/apertures, bypass loop geometry, and interaction between reference proximity and sensitive node capacitance. Resolve local exclusions by node and layer; a drill or hardware clearance need not imply an identical all-layer plane void. Do not insert arbitrary split grounds or planes. Derive feasible layer allocation and verified keepouts before final placement/routing; compare route continuity using representative critical paths, then audit actual routing when authorised.

Verification obligation: Stack fabrication data, field/return-path extraction, routing feasibility and native DRC; MECH-08.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### WB-02 — Aggressor/victim zoning

Accepted basis: SCH101-6; SCH103 feedback; SCH105-F05; SCH106-05; SCH108-F04/05; SCH109-F03/04.

Preflight proposed scope: Index actual source/victim nets, impedances, spectra, states and injection paths across blocks. Include high-level signals, supply/indicator/fault currents, switches and external harness.

Build a finite cross-block matrix from actual source nets and switch modes, not just block boundaries or assumed signal direction. Prioritise SCH101 low-level and high-impedance/summing victims, SCH103 feedback/timing, SCH105 open-contact bias and mono legs, SCH107 timing and bias. Include high-level opposite-channel signal, SCH108 driver and clamp current, SCH106 supply/return/ripple and SCH109 indicator loops and external harness. For each credible coupling path record source amplitude/spectrum/state, victim impedance/transfer, mechanism, required rejection and owner. Bound or dismiss insignificant paths with evidence, not exhaustive arbitrary spacing. Include normal, switching, start-up and fault cases as appropriate; do not treat normal audio limits as fault criteria.

Verification obligation: Cross-block coupling matrix; integrated RUN08–RUN14 as applicable; no universal spacing.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### WB-03 — High-impedance copper area

Accepted basis: SCH101-2/3/4; SCH103 summing nodes; SCH105-F03; SCH107-F03/05.

Preflight proposed scope: Assess effective copper area, vias, stubs, TP loading, reference and shield capacitance and leakage per node and state.

Quantify the total relevant node conductor geometry (pads, tracks, vias, stubs, test-point and optional frame lands) and fields to adjacent nets, reference copper, mechanical metal and shield. Distinguish sensitive differential input nodes, feedback/summing nodes, timing elements and bias paths including switch-open conditions. Use actual frequency-dependent source/closed-loop impedance, cartridge/cable, component tolerances and finite loop gain; do not equate the 47.4 kΩ internal differential load with cartridge source impedance. Maintain existing anchors/TP floors and test access; no blanket prohibition of vias, test pads or pours. Identify critical capacitance/leakage budgets before converting to routing geometry.

Verification obligation: Extract capacitance/leakage and finite amplifier stability; RUN09/10/12; reconcile TP and service authority.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### WB-04 — Shared return impedance

Accepted basis: SCH101-5/6; SCH106-05/06; SCH108-F05/08; SCH109-F03.

Preflight proposed scope: Model signed distributed transfer impedance and rail/reference current loops; no presumed cancellation or split plane.

Separate quiet signal returns, high-current/fault currents, local HF bypass loops, reservoir/distribution paths, indicator returns and chassis currents by actual circuit connectivity. For a single path use Verror(f)=Ztransfer(f)·Iaggressor(f), with signed complex contributions for simultaneous currents. The illustrative 1 mA through 10 mΩ gives 10 µV; this is neither a measured Shellac value nor a limit. Avoid assumed positive/negative rail or channel cancellation. Account for common-impedance pickup and conversion by unequal impedances, and examine current loop geometry and the single intended 0VA–CHASSIS link. Preserve accepted ±17 V nominal and rail-extrema/fault obligations.

Verification obligation: Frequency dependent Z and current spectra, ripple, asymmetry, fault-energy and load-step analysis; RUN13/14.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### WB-05 — Kelvin connections

Accepted basis: SCH101-3/4; SCH103 feedback; SCH104/SCH105-F02; SCH107-F01; SCH108-F01/03.

Preflight proposed scope: Identify actual sense junctions and force-current paths; preserve pre-isolation feedback and pre-protection THAT1646 sense. No topology changes.

Map the sense junction and force/current path using actual terminal/net ownership: SCH101 gain network and LT5400, SCH103 feedback sums, SCH104/105 follower feedback ahead of isolation resistors, SCH107 timing returns and SCH108 OUT/SNS relationship ahead of protection. Use Kelvin-like separation where circuit topology requires; not every such junction is a literal four-wire Kelvin measurement. Maintain local decoupling and short sensitive feedback loops. Confirm connectivity and extracted shared impedance, not schematic adjacency alone. No new remote-sense circuit, net split or topology change.

Verification obligation: Net/branch ownership and routed topology review, extracted copper impedance and finite-loop verification.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### WB-06 — Capacitive coupling

Accepted basis: SCH101-1/2/3/4/6; SCH103 feedback; SCH105-F05; SCH107-F05; SCH108-F04.

Preflight proposed scope: Allocate complex mutual/shunt capacitance and leakage errors based on victim impedance, gain, frequency, switch state and shield geometry.

Use frequency-dependent multi-conductor coupling for consequential paths. For an isolated mutual capacitance, Icoupled=j2πf·Cm·Vaggressor, and effective victim transfer determines the error. As illustration only, 1 pF, 20 kHz and 10 Vrms give 1.257 µA RMS; at 1 kΩ effective impedance the result is 1.257 mV RMS. This is not a Shellac predicted error or allocation. Include phase, feedback, reference, parasitic shunt capacitance, connector/contact and screening capacitance, tolerances and mode dependence. Derive allocations from system performance and evaluate representative worst cases; no arbitrary universal separation or exhaustive 3D field extraction requirement for demonstrably negligible paths.

Verification obligation: Extract multi-conductor capacitance matrix including shield, cable, contacts, vias and stubs; RUN09/10/12.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### WB-07 — Balanced symmetry

Accepted basis: SCH101 acceptance clarifications; SCH103 L/R; SCH104 mono; SCH108 acceptance clarifications.

Preflight proposed scope: Demonstrate impedance balance, ratio/contact/temperature tracking and mode conversion; geometric symmetry remains a proxy.

Electrical symmetry is the objective, including differential source, contacts, ratio tracking, parasitics, returns, temperatures and shield conditions; equal track lengths alone do not establish common-mode rejection. For an idealised symmetric source with equal real Rs and small capacitance mismatch to a fixed reference, |VDM/VCM|≈2πf·Rs·|ΔC|. This first-order small-signal diagnostic excludes full circuit and common-mode transfer, is not the system CMRR and is not a design limit. Evaluate actual cartridge/cable impedance and both legs, all relevant states and loaded transfer. Preserve existing network and system CMRR authority separately; do not allocate the full system limit to PCB alone. Preserve stereo separation and mono weighting/matching obligations.

Verification obligation: Complex CMRR/stereo rejection and tolerance analysis with cartridge/cable and actual load; RUN10.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### WB-08 — Magnetic and harness coupling

Accepted basis: SCH106-02/05; SCH108-F06; SCH109-F04; MECH-06.

Preflight proposed scope: Establish actual 3D loop geometry, paired paths and source separation; separate electrostatic/RF shielding from LF magnetic attenuation.

Distinguish inductive loop pickup, electrostatic fields, RF near-field/conducted pickup and return impedance. Minimise real loop area and pair forward/return or differential conductors where appropriate, including rear input/output and PSU harness and indicator/control paths. For a uniform normal sinusoidal field, induced RMS voltage=2πf·Brms·A; 50 Hz, 1 µT and 1 cm² give 31.4 nV RMS (illustrative, not measured). External PSU transformer is not an on-board aggressor, but actual field exposure and harness loops remain open. Ordinary thin conductive cans must not be presumed to suppress low-frequency magnetic hum; source/loop geometry first. High-permeability shielding is conditional on a demonstrated magnetic problem and appropriate material/geometry evidence.

Verification obligation: Installed harness field/loop assessment, continuity and controlled hum/interference verification; no shield selection.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### WB-09 — Thermal effects

Accepted basis: SCH101-6; SCH105-F11; SCH106-07; SCH107-F04; SCH109-F02; MECH-05.

Preflight proposed scope: Assess warmup, asymmetrical loading, differential tracking, component dissipation, screened and unscreened temperatures.

Estimate dissipation, steady-state and warm-up temperature gradients from actual rail, load, component and operating conditions. Examine paired resistors, LT5400, EQ and rumble timing, mono matching and amplifier tracking. Evaluate frame/lid effects on convection, conduction, trapped air, service and adjacent heat sources; compare differential as well as absolute temperature. No arbitrary maximum gradient or temperature allocation: use component ratings and performance sensitivity. Validate the consequential cases through analysis and installed measurements at the appropriate gate.

Verification obligation: Part conditions, thermal analysis and appropriate bench confirmation; no new temperature limit.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### WB-10 — Leakage and cleanliness

Accepted basis: SCH101-2/3/6; SCH103 feedback; SCH105-F03; SCH107-F02/05; MECH-03.

Preflight proposed scope: Identify high-impedance nodes, contamination and material compatibility; avoid speculative guards/coatings.

Treat surface leakage as circuit error, not merely insulation safety. Identify high-impedance and bias/feedback nodes, switch-open states, flux residue, handling, humidity and cleaning compatibility. For illustration, 17 V across 1 GΩ yields 17 nA, not a Shellac leakage allocation. Derive consequential leakage from voltage, transfer and tolerances; specify assembly/cleaning and inspection compatible with actual switches, sockets and screened regions. Do not assume solder mask is a qualified insulation or contamination barrier. No speculative guard rings, coatings or extra components. Preserve service/rework access and specify a repeatable check for relevant residual uncertainty.

Verification obligation: Fabricator/assembly process and leakage verification; service/rework and inspection requirements.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### WB-11 — Chassis and shield continuity

Accepted basis: SCH101-1; SCH106-06; SCH108-F06; SCH109-F04; MECH-03.

Preflight proposed scope: Preserve R909 sole intended fitted 0VA–CHASSIS link and C909/D901/D902 DNP. Assess all chassis/PE, connector, shield and hardware paths.

Preserve R909 sole intended fitted 0VA–CHASSIS link, C909/D901/D902 DNP, and accepted local connector pin-1/shell continuity with no local 0VA bond. Distinguish circuit reference, chassis, carrier hardware and any protective-earth path. A screen tied to CHASSIS may be a hypothesis; neither that connection nor a 0VA-connected screen is selected here. Assess all possible conductive contact paths including frame lands, vias, screws, carrier, panel, cable shields and external equipment. DC continuity/isolation is necessary but does not establish RF/ESD current routing or low bond impedance. Consider seam impedance, aperture and conductor penetration; avoid unintended additional galvanic links, common impedance and signal-reference injection. Qualify any specific shield connection separately before irreversible implementation.

Verification obligation: Installed bonding/isolation and RF/ESD path analysis; de-energised continuity inspection with external equipment accounted for.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### SCR-01 — Individual removable SCH101 L/R cans

Accepted basis: SCH101-1/2/4/6; WB-03/06/07/08/09/11; MECH-04/06.

Preflight proposed scope: Primary screening concept to investigate against unscreened control; independent removable cans, no footprint/attachment/net/material selected. F.Cu down; underboard space critical.

Individual removable left/right SCH101 conductive cans are the primary investigation, following user preference; unscreened is the mandatory comparison, not an already rejected option. Compare no frame/lid, frame-only and complete can as different electromagnetic networks. For a two-piece concept include the fixed frame, attachment lands and any bond in the model even when the lid is absent. Evaluate actual low-level coverage and vulnerable ingress/egress, return continuity and complete electrical balance. A parallel plate approximation C≈ε0·εr·A/d is illustrative: 100 mm² and 5 mm air gives about 0.177 pF, excluding fringing and real geometry; equal capacitances do not imply zero common-mode loading. Determine loading/CMRR, stereo rejection, noise/hum/RF, loop stability, temperature, mechanical/tool access and H120/H220 card and gain-shunt service before selection. Electronics face down; actual under-board space, all relevant component heights, carrier, support columns, insulation, screw paths, lid withdrawal and service motion are open. No frame footprint, material, solder land, attachment, bond, screen size or screened component boundary is selected. Any defensive provision must meet one-off recoverability and not degrade nominal performance.

Verification obligation: Actual geometry, electrical attenuation, loading/CMRR, thermal, service and bonding comparison.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### SCR-02 — Chassis-mounted partition

Accepted basis: WB-02/06/08/11; MECH-04/06/08.

Preflight proposed scope: Secondary alternative; incomplete barrier may leak around edges and not isolate L/R. No partition design or hardware approval.

Retain a chassis/cover/carrier-supported internal conductive partition only as a reserve if the can concept has unacceptable performance, packaging or service disadvantages or a credible residual interference mechanism remains. It is a baffle, not necessarily a closed shield and not necessarily independent L/R isolation. Assess edges, seams, openings, paired harness penetrations, conductive bonding, clearance, adjacent PCB copper and withdrawal/service. Compare unscreened and individual cans with equivalent test conditions. Do not allocate resources to detailed partition CAD or fabrication without an evidenced reason and separately governed scope.

Verification obligation: Compare against cans and unscreened control only if justified; verify carrier/PCB/harness apertures, bond and recoverability.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### SCR-03 — Conditional SCH103 screening

Accepted basis: SCH103 topology; WB-03/06/09/11; MECH-06.

Preflight proposed scope: Consider local screening only for evidenced residual coupling, not full blanket EQ enclosure.

No blanket SCH103 enclosure. First establish whether residual interference at specific summing/feedback or timing nodes justifies local screening after zoning/return optimisation. Include LF and treble selectors, physical B.Cu/F.Cu interfaces, all 25 EQ combinations per channel, BBM dynamics, service and loop stability. Compare added capacitance and leakage against accepted response and matching authority. No shield design, footprint, or implementation permission.

Verification obligation: Verify summing-node parasitics, actual four selectors, 25 states, access and integrated stability.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### MECH-DEP — Selected-next eight-support dependency

Accepted basis: MECH-01 through MECH-08 and governing clarifications.

Preflight proposed scope: Retain AE-076B six upper-cover supports, four-hole production interim and PH05B Option 2 eight lower supports distinctly; four independent TE columns. No migration.

Maintain three authority layers separately: AE-076B six upper-cover supports, current four interim native holes, and PH05B selected-next eight lower-carrier support locations. Do not silently supersede or migrate. Preserve the eight coordinates MH1(25,28), MH2(235,28), MH3(235,152), MH4(25,152), ADD_A(100,89), ADD_B(103,160), ADD_C(160,89), ADD_D(157,160), and independent TE columns P1(113,89), P2(147,89), P3(113,153), P4(147,153), in development board coordinates mm. Represent all twelve sites and installed/assembly/tool/service envelopes, actual hardware and tolerances in the constraint model before final placement acceptance. PH05B nine raw intersections, partial 197 represented component solids, zero reported component hits, zero lid samples, and two nominal 0.045 mm separations remain limited diagnostics; no installed clearance, preload or lid qualification. Keep 1.60 mm native nominal stack separate from historical 1.51 mm development substrate. Reconcile six/eight decision-index discrepancy, hardware, assembly/actuation, PCB deformation and isolation separately; derive layer-specific copper exclusions preserving reference continuity. No support migration or physical qualification is authorised.

Verification obligation: Represent all twelve installed envelopes and tool/copper constraints before placement acceptance; reconcile decision/source/native authority separately.

Status: PROPOSED_NOT_ACCEPTED; new binding numerical limit: none; verification OPEN.

### Proposed peer-review refinements (not separately accepted)

**PR-01 (SCR-01, WB-03, WB-06, WB-07, WB-09, WB-11):** Three physically distinct screening comparisons: no frame/lid, frame-only, complete can. Include permanent frame land/copper and bond contribution, and lid-off parasitics. A lid-off test is not an unscreened control.

**PR-02 (SCR-01, SCR-02, SCR-03, WB-02, WB-06, WB-08, WB-11):** Assess every conductor or aperture crossing each proposed boundary, including cartridge, output, supply/return, gain and personality interfaces, and service openings. Trace conducted as well as field coupling; no added feedthrough, filter or topology authority.

**PR-03 (WB-04, WB-08, WB-11, SCR-01, SCR-02):** Verify DC continuity and insulation separately from frequency-dependent bond/seam impedance, return loops and common-mode conversion. Preserve sole intended fitted R909 0VA–CHASSIS link; no new bond authorised.

**PR-04 (WB-01, MECH-DEP, SCR-01, SCR-02):** Keep native nominal 1.60 mm PCB stack and historical 1.51 mm mechanical development substrate separate. Derive tolerance and clearance from actual material, construction and registered mechanical datum; do not substitute either dimension as qualified hardware.

### Scope risks and proportionate closure strategy

**R-WB-01 (WB-02/WB-03/WB-04/WB-06/WB-07):** No accepted PCB-specific error allocation yet; arbitrary geometry or over-conservative constraints may miss performance or make placement infeasible. Control: Derive transfer-specific noise, rejection, response, stability and headroom allocations from controlled system requirements; identify unallocated margin explicitly. Disposition: CLOSE_BEFORE_FAB when design-driving; OPEN.

**R-WB-02 (WB-01/WB-04/WB-11):** Reference-plane discontinuity, shared return and new chassis path may defeat local placement improvements. Control: Demonstrate actual return paths and layer-specific exclusions; compare layout hypotheses, keep sole intended bond and qualify relevant RF/ESD behaviour. Disposition: CLOSE_BEFORE_FAB when design-driving; OPEN.

**R-WB-03 (SCR-01/WB-03/WB-06/WB-07/WB-09/WB-11):** Screening frame/lid may create parasitic loading, imbalance, thermal drift or unwanted return paths; frame remains with lid removed. Control: Compare no-frame, frame-only and complete can; specify performance and service evidence before irreversible footprint/bond choices. Disposition: CLOSE_BEFORE_FAB for design-driving uncertainty; specific ESCAPE_ROUTE_REQUIRED only if justified; OPEN.

**R-WB-04 (MECH-DEP/SCR-01/WB-01):** Eight-support/TE envelopes and under-board space may conflict with screens, service, copper reference or layout. Control: Use registered full assembly and layer-aware tolerances before final placement acceptance; do not treat nominal diagnostics as physical proof. Disposition: CLOSE_BEFORE_FAB for design-driving fit; installed qualification separately governed; OPEN.

**R-WB-05 (WB-08/SCR-01/SCR-02):** Conductive cans may not attenuate low-frequency magnetic hum or conducted ingress; unnecessary partition work may add complexity. Control: Identify actual disturbance and coupling mechanism; loop/harness mitigation first; partition reserve only if evidenced. Disposition: Mechanism-specific evidence; residual bench verification only where justified; OPEN.

**R-WB-06 (ALL):** Unbounded full-wave extraction/analysis may delay a one-off build without improving decision quality, while untested assumptions may conceal a respin driver. Control: Tier verification by sensitivity: conservative analytical bound, targeted circuit/field/thermal/MCAD model, then controlled measurement when appropriate. Escalate unresolved consequential cases and record residual uncertainty/owner/gate. Disposition: One-off recoverability classification per issue; OPEN.

### Retained authority and next gate

Accepted coverage remains 286/286 components and 672/672 named electrical terminals, with 170 edges, 42 anchors, eight witnesses, 28 service masks, eight development supports and four independent TE columns. Seven controls, H802, existing TP floors, case 1 provisional preference and case 8 alternative (neither selected), TP503/C5093 ~0.1983 mm projected gap OPEN, nominal ±17 V, rail extrema OPEN, RUN08–RUN14, upstream BBM bias and NKK/C&K discrepancy remain unchanged. No placement/physical qualification, numerical allocation or release. All four permissions false. Independent review and explicit acceptance of this proposal followed by governed documentation-only checkpoint precede quantitative rule derivation and any new placement/implementation transaction. Historical working-state index has been byte authenticated; fresh full historical semantic review remains outstanding and is not represented as complete.
