# Governing Stage A SCH101 measurement-boundary acceptance notice — 14 December 2026

**Status: MEASUREMENT_METHODOLOGY_ACCEPTED / CURRENT OPERATING ENVELOPE AND MODEL APPLICABILITY OPEN / PCB ALLOCATIONS UNASSIGNED / NOT FOR FABRICATION.**

The user explicitly accepted the proposed changes and instructed implementation. This notice governs the verbatim Rev A0 proposal below, including its original proposed status and future-checkpoint wording. Accept measurement methodology and historical interpretation only: MB101-01, MB101-02a/b/c, MB101-03, MB101-04 and MB108-01; formal SCH101 gain/CMRR from board input MB101-02c to loaded PRE_EQ MB101-04; intrinsic and installed fixtures separately; source, noise, rail and RUN08 methodology as scoped. SA-01/02 closed solely as historical interpretation; SA-03..10 remain open. No current operating envelope, model substitution, clipping definition, new binding limit, numerical allocation or RUN qualification accepted. All 13 open numerical gaps and six whole-board risks retained. NA-11 documentary-only closure unchanged.

Retain prior numerical reconciliation and cumulative functional standard unchanged, all existing constraints and mechanical, screening, service, connectivity, independent assurance and one-off recoverability obligations. All four release permissions FALSE. No circuit, placement, routing, stack-up, screen, hardware or manufacturing change. Next bounded transaction after independent checkpoint authentication and exact-HEAD CI: source/model applicability preflight per section 7. No simulation or physical measurement performed by this acceptance.

Original proposal SHA-256: `F39BC877B5E0221ED28C27E63FDEBF768C20511FEE64EBAE0EDA7893350072A9`.

---

# Shellac — PH07C3C Stage A / SCH101 operating-condition and measurement-boundary reconciliation

**Revision:** A0, 14 December 2026  
**Status:** PROPOSED FOR REVIEW AND EXPLICIT ACCEPTANCE / NOT FOR FABRICATION / NO PCB ALLOCATION  
**Baseline:** `CGShepherd/Shellac`, `feature/s35b-r02-seven-control-implementation`, `60bc604346702096b07eb9d3481f563399993d7c`; parent `9dd6118ea1feaed1cd8c628ff12f0e1f4b64f52c`.

## 1. Scope, evidence and precedence

This proposal establishes measurement semantics and a bounded next investigation. It does not establish a qualified operating envelope, approve a model substitution, close RUN01/02/08–14 or any outstanding numerical gap, alter any design, or assign intrinsic or PCB performance margins. AE-049 criteria and conditional predicates remain retained under AE-076D. The accepted numerical reconciliation Rev A1 and cumulative functional standard govern. Historical model qualification remains scoped. All four release permissions remain FALSE.

The uploaded archive `S35B_R02_PH07C3C_STAGE_A_SCH101_BOUNDARY_PREFLIGHT_20261214T213152921766Z.zip` was independently checked in Chat against the user-reported SHA-256 `5DF41B902C63A49FE9B17FBE71264BA7610DA4AC2F7C4E90B5FD77AC63504EF0`, manifest SHA-256 `DF3AA386E0FFDAD228478CF5E2C61846C677D358DC59BEFB348DD2358F0D6F86`, and worker SHA-256 `05DA2317111D2F62F0DD4846DF8747487CCB622192A38009EDBFEE0EE53EB2C6`. Strict JSON parsing, ZIP integrity, exact member set, 45 payload lengths and SHA-256 hashes, 43 source-record lengths, raw SHA-256 and Git blob SHA-1 identities, 25 predeclared worker pins, three raw pins, four false permissions and 877,339 total source bytes passed. All 18 newly discovered source path/blob identities also matched independent exact-HEAD GitHub connector reads. The live branch comparison returned identical, zero ahead/behind. Local clean-tree/parent/origin preflight is user-run evidence. No prior campaign or regression rerun. The prior 242 payloads across 25 archives remain inherited; adding this independently checked 45-payload archive gives 287 payload occurrences across 26 archives, pending governed archival and checkpoint publication. Counts are payload occurrences, not unique source files. No Git or Dropbox writes.

The archive excludes project-authored qualification libraries outside the worker's discovery scope. Additional exact-HEAD connector references, not claimed as archive members or independently raw-byte authenticated here:

| Path | Git blob |
|---|---|
| `simulation/models/qualification/sch101_sch103_ae066.lib` | `7b8237dcca24c314bc8c3264dfd887aba0705262` |
| `simulation/models/wrappers/lt5400_7_shellac.lib` | `a630e1e65b9d761687f55c65ac03de88ecba20e8` |
| `simulation/models/integrated/shellac_top_ae065.lib` | `710dd19d1ab4263e248571fb7cb8fa0f2acab3c3` |

All three must be pinned in the next local source/model review. Vendor model payloads remain local under existing source qualification/redistribution restrictions. No vendor payload acquisition, simulation, bench test or independent human design assurance has occurred.

## 2. Source operating conditions and loading

| Source | R (ohm) | L (H) | Reference output | Role |
|---|---:|---:|---|---|
| Grado Prestige 78C | 475 | 0.045 | 5 mV at 1 kHz/5 cm/s controlled convention | Current primary |
| AT-VM95SP | 485 | 0.550 | 2.7 mV at 1 kHz/5 cm/s | Secondary product/compatibility; retain AE-066 official-envelope gating |
| Grado Gold/8MZ proxy | 660 | 0.050 | 5 mV project RUN07 bookkeeping, not manufacturer output rating | LP compatibility |

AE-064 R-L models are floating differential electrical Thevenin sources (P,N,DRIVE referenced to N). They are not common-mode injection networks, acoustic/stylus models, body-isolation evidence, or authoritative HF self-capacitance models. Absolute source distributions, physical isolation, cable and harness matrix, temperature/measurement uncertainties remain open. Retain R-021/R-024. The amplitude convention must be verified when translating rated output into physical RMS/peak excitation; the RUN07 project use does not certify a manufacturer's convention.

Retain 100 ohm each input series resistor, 23.7 kohm each leg to 0VA, 47 pF each leg to CHASSIS, 47.4 kohm internal nominal differential and approximately 47.6 kohm at the board input at DC under the accepted simplifying assumptions. Retain H120/H220 diagonal POS 1/4 NEG 2/3; two identical local shunt cards, no card BASE, +47/+100 pF matched pairs; no signal series path. Retain gain programming power-OFF and physical pairing qualification. The fixed symmetric capacitance contributes 23.5 pF differential equivalent only in the ideal balanced condition. Historical effective total = cable + card + 23.5 pF; not an exact measured cartridge capacitance or CM model. Physical cable/interconnect model shall separate direct P–N, P–CHASSIS, N–CHASSIS, and any actual additional 0VA/body/shield paths with position, reference and tolerances. Include actual socket, card, PCB, connector and harness contributions without double counting. A screen comparison must retain the permanent land contribution separately from metalwork. No permissible parasitic or card matching value is assigned.

Historical RUN01 runner lines 76–185: ideal ±18 V, ideal CHASSIS–0VA bond, floating 1 V AC EMF (DRIVE to N), lumped differential cable across CART_P/N before input series resistors, default gain, ideal card capacitance after resistors. Cartridge-terminal response normalized to loaded cartridge magnitude at 1 kHz, sampled AC sweep 10 Hz–100 kHz; peak measurements 20 Hz–20 kHz and 20 Hz–50 kHz. SCH101 output relative to generated EMF also recorded; its below-20-kHz peak is separate. Existing five AT gating cases passed their bookkeeping envelope; Grado 100 pF BASE has +0.712167 dB and +5.176991 dB in the two peak bands respectively. Below-20-kHz pass and extended-band open finding retained; do not classify as actual cartridge failure or waive the +2 dB criterion. Do not repeat all 45 cases unchanged. Retain the 50/100/150/200/300 pF historical characterization grid, not a qualified physical cable envelope. Re-evaluate only design-driving changes (current input topology/rails, real card/cable asymmetry, HF model validity).

## 3. Proposed measurement boundary identifiers and transfer definitions

For each channel retain both signal conductors and the defined reference. Physical bench location and model node must be mapped explicitly; probing shall not materially load or unbalance the victim. Use phasors for linear complex transfer; report units and phase convention.

| ID | Reference | Use |
|---|---|---|
| MB101-01 | Generated floating source EMF V(DRIVE,N) | Overall sensitivity and RUN08 stimulus; not directly accessible on physical cartridge |
| MB101-02a | Actual loaded cartridge terminals at cartridge/cable junction | Source loading, replay reference, modeled vs physical transfer |
| MB101-02b | Panel input XLR pins 2/3 | Installed external interface; pin 1 CHASSIS |
| MB101-02c | Board input H101/H201 pins 2/3, before series 100 ohm | Formal SCH101 gain/CMRR reference proposed; historical INP/INM at ideal source; harness difference separately measured |
| MB101-03 | SCH101_L/R_LOAD_POS/NEG, after series resistors | Intrinsic gain, loading, asymmetry diagnostic; not substitute for formal input criterion |
| MB101-04 | PRE_EQ_L/R single-ended relative to local 0VA | SCH101 output; downstream loading explicitly included or separately characterized |
| MB108-01 | Differential loaded XLR output | Full chain response/noise/headroom; each leg and CM relative to declared reference also recorded |

Historical lumped RUN01 conflates MB101-02a/02b/02c; retain that scope, do not assert actual equality. Historical RUN07 replay uses loaded cartridge terminals to output; generated EMF-to-output is separate. For gain acceptance retain MB101-02c to MB101-04 and existing AE-049 14/18/22 dB targets, absolute error <=0.10 dB and L/R maximum 0.10 dB (preferred 0.05 dB). Use loaded PRE_EQ for current acceptance; retain unloaded historical RUN02 as its own fixture. L/R use identical declared test state and normalization; independently varying settings are not gain mismatch tests.

Ideal internal gain = 4(1+RF_eff/RG_eff), with RF=999 ohm, RG=1000 ohm, LOW parallel 332 ohm RF, HIGH parallel 866 ohm RG. Nominal resistive input attenuation = 20 log10(23700/23800) = -0.036572220928 dB. Independent calculation vs archived RUN02 1 kHz:

| Gain | Ideal internal dB | Including resistive attenuation dB | Historical RUN02 dB | Difference dB |
|---|---:|---:|---:|---:|
| LOW | 13.973749484 | 13.937177263 | 13.937188140 | +0.000010876 |
| DEFAULT | 18.057455709 | 18.020883488 | 18.020894244 | +0.000010756 |
| HIGH | 22.014521257 | 21.977949036 | 21.977959441 | +0.000010405 |

This is ideal arithmetic correlation, not proof of current intrinsic gain or a margin allocation. It corrects the earlier chat's rounded DEFAULT ideal gain (18.05700 dB). No unexplained nominal gain discrepancy requiring repeat execution has been identified.

## 4. Proposed CMRR method and model applicability

For each chosen input boundary with declared reference Vref: VDM=Vpos−Vneg; VCM=(Vpos+Vneg)/2−Vref. Output is PRE_EQ relative to local 0VA. Measure complex ADM=Vout/VDM under pure differential excitation and ACM=Vout/VCM under pure common-mode excitation. CMRR=20 log10(|ADM/ACM|). For nonideal source/fixture, retain actual complex VDM and VCM, solve or separate the mixed response rather than attributing fixture-induced DM to amplifier-only ACM. Distinguish board-input normalization from source-impressed CM to board-output system transfer. Explicitly specify local 0VA versus chassis/external reference, fixture impedance and asymmetry, loading and calibration. No assumed real-world 1 V CM amplitude. Use small-signal normalization for AC analysis and safe bounded physical stimuli.

Historical RUN02 lines 207–289: differential ideal ground-referenced sources 0.5 V at 0 and 180 degrees = 1 V DM; CM ideal sources each 1 V in phase = 1 V CM; magnitude ratio normalized correctly, no 6.02 dB ambiguity. Common preamble ideal +/-18 V, ZERO=0 and CHASSIS=ZERO; BASE near-zero differential capacitor; three selected checkpoints, no cartridge/cable, no explicit downstream load, no real contact/temperature/EP9 effects. Reported 120.90/118.45/96.08 dB at 20 Hz/1 kHz/20 kHz respectively are historical nominal magnitudes only. Runner's 300 dB cap for common magnitude <=1e-15 is a reporting sentinel, not a demonstrated rejection floor. No complex residual decomposition in archived RUN02. Retain AE-049 >=70 dB 20 Hz–1 kHz, >=60 dB at 20 kHz, >=75 dB preferred midband. Sample sufficiently to detect intermediate failures in the defined LF band; no invented hard interpolation between 1 and 20 kHz. The B-grade network-only 84.44 dB evidence is distinct from full-stage qualification.

Three fixtures: (a) intrinsic amplifier at MB101-03, diagnostic; (b) complete SCH101 circuit with declared ideal input at MB101-02c, real input components, card/contact/return parasitics as evidence develops, loaded MB101-04, primary formal stage criterion; (c) installed source/cable/harness/chassis/screen fixture with external CM path, report system transfer and stage conversion separately. Actual common-mode environment and installed acceptance mapping remain open; do not impose a new system threshold.

Current generator `generator/blocks/balanced_input.py` lines 38–188 and precision CAD contract establish OPA1656 gain legs, OPA1655 converter, B-grade LT5400-7 and pin 9 to quiet 0VA, local package bypass, current +/-17 V, physical program headers and H120/H220. AE-066 qualification library uses OPA1656 wrapper for converter and NC101 as EP9 external node. AE-076A +/-17 V RUN00 also includes `shellac_top_ae065.lib`, whose SCH101 has OPA1656 converter, NC101, default-only gain, ideal supplies and no physical personality representation. It is nominal DC/structural sanity, not current full-stage CMRR/noise/headroom model qualification. Retain its passed scope.

Before numerical margin derivation: inspect exact local vendor model hashes and interfaces under existing AE-062/064 qualification (no redistribution), determine OPA1655/1656 applicability from authoritative device data and model documentation, especially noise, finite gain/phase, CM input behavior, current and saturation; smoke pass alone is inadequate. Inspect actual LT5400-7 subcircuit pin 9 behavior; distinguish implemented electrical behavior from absent parasitics. Do not infer EP9 performance from connecting an unused model pin, and do not change actual EP9 bond. If existing evidence is inadequate, propose proportionate bounded discriminator or manufacturer model/data acquisition only for the consequential gap. Preserve exact selected MPNs. Model validity must be stated separately for small-signal, noise, stability and large-signal use.

## 5. RUN09 noise contract (proposed)

Use zero generated signal with declared cartridge R/L retained, include source thermal noise once at stated temperature; source short and amplifier-only termination are diagnostics, not substitutes for cartridge-loaded noise. Use AE-050 DEFAULT/RIAA, DEFAULT/78, HIGH/RIAA, LOW/78 and paired rumble states, with defined cartridge, gain, EQ, mode, load, cable, rail and temperature. Compare exact same state for optimisation. Measure loaded differential XLR output, plus SCH101 diagnostic PRE_EQ. Report PSD, integration convention, unweighted 20 Hz–20 kHz RMS and separately A-weighted RMS with exact weighting and integration band; declare treatment of discrete hum/RF, retain total relevant measurement, no silent notching. Characterize fixture/analyzer floor, termination, window and bandwidth; distinguish model vs measured, correlated/coherent vs uncorrelated components. For linear transfer H at a defined input boundary, input-referred PSD=Sout/|H|^2 where meaningful (do not infer input-referred integrated RMS simply from 1 kHz gain). Record invalid/near-zero transfer regions. Separate rail ripple, coupling and deterministic signals from stochastic noise. Provisional -90 dBu corresponds to 24.5077 microvolt RMS using 0.775 V reference; this is not a binding ceiling. Retain NA-R21–23, comparative >1 dB explicit-benefit condition and 0.25/0.75 dB optimisation review predicates. Noise model qualification and absolute noise acceptance remain open. No allocation.

## 6. Rail and RUN08 coordination (proposed)

Current nominal +/-17 V / 0VA only; record local package rail-to-0VA conditions, separate PSU output/harness/entry/PDN. Ideal rails for nominal intrinsic diagnostics only; do not inherit or translate the historical +/-17.5..18.5 V band. AE-073 startup discriminator is closed within model scope; target17 model late output +16.8434/-16.8045 V, raw +/-19.16 V mean does not qualify dropout troughs. Actual PSU setpoint, operating extrema, asymmetric rails, ripple amplitude/phase, mains/load/temp, startup/overshoot, harness impedance and connected device operating/survival limits open. Retain historical asymmetry and fault review predicates until explicit reconciliation; no new safe limit. Coordinate external PSU separately with RUN13/14 and avoid unsafe fault tests. Preserve existing rail change and ripple performance criteria. No powered test or PSU freeze authorised here.

RUN08 use a correlated end-to-end cartridge-generated stimulus across cartridge/gain/representative EQ/filter/matrix/load and actual rail conditions; retain nominal, 2x, 4x, amplitude-to-first-material-clipping sweep and 10x burst recovery. Record source/loaded input/LOAD nodes, gain-leg outputs and inverting/summing nodes, PRE_EQ, SCH103 LF/OUT, branch-local DR039/SCH107 inputs, stage outputs and selected path, SCH104/105 matrix/buffer outputs, SCH108 input, individual XLR legs, differential output, rail currents/excursions and relevant device/contact voltage/current. Map to actual source and current netlist, not older scalar severe constants. For real tests retain safe bounds and stop before absolute maximum violation. Record frequency, waveform/RMS vs peak, burst duration/phase, baseline/settling window, load and clipping observable. First material clipping definition requires separate review: distinguish fundamental compression, dynamic THD/waveform distortion, internal saturation and recovery; historical 1% quasi-static compression is diagnostic not new general limit. Retain >=3 dB nominal headroom minimum (6 dB preferred), 10x recovery within 1%/100 ms with documented physical LF exception. Restrict HIGH envelope if required. Loaded 10 Vrms design ceiling, actual first clipping, and PRE90 9.3 Vrms published sensitivity are distinct. AE-076A 4.66 Vrms input/2 kohm/9.071872 Vrms modeled output is a quasi-static sampled result, not dynamic THD, actual clipping or PRE90 overload limit. Do not use RUN07 small-signal output surrogate for DC, CM, stability, distortion, overload, switching or fault. Resolve actual output/load model applicability before RUN08 execution; no unsafe amplitude extrapolation.

## 7. Findings and next bounded investigation

| ID | Finding | Proposed disposition |
|---|---|---|
| SA-01 | Historical RUN02 normalized fixture resolved | Retain scope; current complete-stage criterion and complex responses needed (NA-04) |
| SA-02 | Nominal gain reference explained | Preserve MB101-02c to MB101-04; separate diagnostics (NA-03/04/10) |
| SA-03 | Historical OPA1656 converter versus implemented OPA1655 | Model applicability discriminator, not substitution approval (NA-01/04/06/10) |
| SA-04 | Historical LT5400 EP9 NC101 versus physical quiet 0VA | Inspect exact local subcircuit; bound absent behavior, retain physical design (NA-04/10) |
| SA-05 | Real source common-mode and HF network undefined | Obtain design-driving source/cable evidence; maintain R-021/R-024 (NA-03/04/14) |
| SA-06 | Real card and gain contacts/stubs, matching omitted | Targeted RUN10, preserve physical qualification (NA-03/04/10/14) |
| SA-07 | Actual rail envelope open | RUN13/14 coordination, nominal-only diagnostics (NA-02/07/08) |
| SA-08 | Noise reference/model adequacy open | RUN09 contract and model validity (NA-01/12/14) |
| SA-09 | Material clipping and correlated node stress open | RUN08 contract, no scalar stress assumption (NA-06/10/12/13) |
| SA-10 | +/-17 V integrated RUN00 uses legacy default-only SCH101 subcircuit | Nominal DC scope retained, current model reconciliation required (NA-04/06/10) |

SA-01/02 proposed closed only as historical execution/reference interpretation, not numerical gaps; SA-03..10 remain open. All 13 open NA gaps and six R-WB risks remain OPEN, NA-11 remains documentary-only closed. First perform exact source/model applicability preflight (the three supplemental libs, controlled local vendor hashes/metadata, actual model functions, current generator mapping); determine necessary model changes and fixture assumptions. Then propose separately governed nominal current-condition sensitivity study: reference at MB101-02c; all three gain states with actual downstream load; quantify gain absolute vs ratio, matched/disparate R/C, shunt resistance normalized derivatives and stubs, B-grade LT5400 and amplifier residuals, source CM asymmetry, contact/thermal effects; use analytical bounds first under GC-01, preserve coherent complex residuals and correlations. No need to rerun historical 45 cases or placement searches. Use targeted simulation/extraction only where consequential; retain RUN11 for selected high-leverage cases after sensitivity. Coordinate RUN08/09/13 before intrinsic margins and then propose residual PCB allocation with separate user acceptance. No limits assigned now. GC-02 screening comparisons and GC-03 separately governed nonbinding geometry iteration remain unchanged.

## 8. Governance and proposed checkpoint

Retain all original 170 edges, 42 anchors, eight witness identities, 28 masks, existing TP floors, development support/column architecture, seven controls, H802, current production and rollback PCB identities, R909 sole intended fitted 0VA–CHASSIS link, C909/D901/D902 DNP, screening comparison method, six/eight and NKK/C&K discrepancies, service/assembly/DFM/physical qualification and one-off recoverability. No candidate, geometry, screen, stack-up, bond, part, support or placement change. No final routing, layout freeze, BOM freeze or manufacturing release. Retain full independent assurance and lean design pack/clean-room obligations.

Recommend review and explicit acceptance of this proposed measurement methodology and historical interpretations, then a documentation-only fail-closed checkpoint with original proposal retained verbatim, mandatory working-state index refresh preserving historical bytes, exact allowed-path diff, archival of original authenticated preflight and proposal, applicable full regression and independent exact-HEAD remote CI verification. No publication in this chat response. Next substantive transaction after accepted checkpoint: the model applicability preflight described in §7. This document does not certify a future commit or CI.

## Appendix — archive source identities

All 43 raw source records independently recomputed against their manifest and Git blob identities. The 25 predeclared pins are checked against the previously SHA-pinned worker; 18 discovery pins additionally verified against the exact GitHub HEAD. This is evidence authentication, not independent design assurance.

| Source path | Git blob | Raw SHA-256 | Pin class |
|---|---|---|---|
| `PROJECT_GUIDANCE.md` | `4ffdb4d40f10b220f9a4b80c915f013fde25f956` | `3709E53E6AEEE90A18DED5C51BEE4B85F61FC47368F557AEA4558F23E57AC85E` | PREDECLARED |
| `PROJECT_SHELLAC_WORKING_STATE.md` | `84f805bc4809c4f4627613272adee792fe3fc4c9` | `6AC8C97956186DBCB695960A708FB467FC5E1B5020649630E1BB8409DC3ED979` | PREDECLARED |
| `config/decisions/ae076c_cartridge_personality.yaml` | `54378e8cd8f65cc4803fd4c28c850e6ad6a4e344` | `89134E580853DF88D3E6208CF9A160F8D8B2DD9E00A9403A90226ABD88525B01` | PREDECLARED |
| `config/decisions/ae076d_qualification_delta.yaml` | `99f29b2bc488d49d1cdaa7b5ac0dfbfc014f2497` | `F06328B550D56510D7B48F437EA6546F5331FCF788C2FAB83B7C00A6AFD23E34` | PREDECLARED |
| `config/release/ae071_prerouting_hold.yaml` | `cf5420872f182bdae92bab0dbd3191f8de91733f` | `DC8254BD71A44C016DFB247782D58D90EBABB42248AECBF8EFF78FE4489BCCD2` | PREDECLARED |
| `docs/design_pack/AE-042_SCH101_Pre-SPICE_Interim_Design_Authority_Rev_A0.md` | `9f64224eb464aa05b816b4eecaedb4de1093d8cc` | `45CEA6D9FD2E0F0367D2E47AD672B46A104C8A6DA2725472370DA9B418C155E8` | PREDECLARED |
| `docs/design_pack/AE-047_System_Headroom_Power_Ground_Pre-SPICE_Reconciliation_Rev_A0.md` | `788c893aff9239b7dc005c0ef3be4aeabc312e0d` | `6DEDFEB70D7E78E69359ED1B96B408CC746058DF87C9FF33F9CEFB04F1A04EFF` | PREDECLARED |
| `docs/design_pack/AE-049_Shellac_SPICE_Numerical_Acceptance_Criteria_Rev_A0.md` | `361b5ed282594bb9c715f2ee08f23878b77a9b83` | `7DA043B3C478B297FE70CE2BD33819CF0BC2259F7EFBDF418437B1BA74543946` | PREDECLARED |
| `docs/design_pack/AE-050_Shellac_SPICE_Execution_Package_Rev_A0.md` | `8feb810e776d26f33344a02c8d44325fdf5205ad` | `B214830A5E5A51D949F8312A1DA4723FB235FD9FE3D04BBD5B0D591B7893FCA5` | PREDECLARED |
| `docs/design_pack/AE-064_Cartridge_Behavioural_Model_Qualification_and_Integrated_Source_Gate_Closure_Rev_A0.md` | `b76a14841332c2dd98bf96d427d8ad09fc27fa0c` | `8FAD396CBE0BC3F230E2AD64BCCD8AE52F74453F30689AFE818E49D0044671C8` | PREDECLARED |
| `docs/design_pack/AE-066_Integrated_AC_RUN01_RUN03_and_Infrastructure_Rev_A0.md` | `061bbdd9e6ac273799a09f3fdfabaf8d26839a9c` | `C6361577388C16C0C68A3C3E2C5139F5174F664D8107C8A5D90E5AB714AA12EE` | PREDECLARED |
| `docs/design_pack/AE-070_RUN07_End_to_End_Nominal_Chain_Evidence_Rev_A0.md` | `2a9fecf74c59a54929937813c511351d4e49b091` | `FBF89F4B06D25B5E8DF1820C41C0D04CBBE20C3EF9247A449E6DA5C96F70E968` | PREDECLARED |
| `docs/design_pack/AE-073_PSU_Long_Settle_Discriminator_Rev_A0.md` | `99a5ee82811e1a83250fc651b0c200822f00e8f3` | `149630016CC2EA88A61B7227B8CF21829F01751C11B7D5F9D835712BD9A98CAB` | PREDECLARED |
| `docs/design_pack/AE-076A_17V_Rail_Authority_Migration_and_Requalification_Rev_A0.md` | `d15ad456bbea4b6870d72d585b0933b8d0150414` | `AA3F272190D347ADA0074CC54726AFE2C3E31164A0BD8337BB2315454470860A` | PREDECLARED |
| `docs/design_pack/AE-076D_Executable_Authority_and_Qualification_Delta_Reconciliation_Rev_A0.md` | `1f3c2090c9456b12b544e56552a7c31388e5e82d` | `4444A9351E30B2E0620077793293B4B652D654BB84A788C4796AB2CDB4F01F22` | PREDECLARED |
| `docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_Rev_A0.md` | `dcdb15d386668271c3077d4bd5948b434932e1b1` | `B2E9400B22B536F11F90AD38512CC826A0A1CB6972FF80D601753B06FB4968B0` | PREDECLARED |
| `docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_SCH107_SCH108_SCH109_MECHANICAL_ONLY_WHOLE_BOARD_Rev_A0.md` | `e8cd11e9b6cdace45dd7b58cc7ac28413c3cc3ee` | `E0DB57B5DA0CEA8C702D6984BE21FB97AFCC11513EDC1ECAEC4DFB921F9989A1` | PREDECLARED |
| `docs/knowledge/SHELLAC_PH07C3C_NUMERICAL_AUTHORITY_RECONCILIATION_Rev_A1.md` | `50d8f42bf6a9bba24737f1513abe2a9758596f20` | `BCDD658D7EE743BC42190DBA694200414FA182018143BE7C84A321880D2530F9` | PREDECLARED |
| `generator/blocks/balanced_input.py` | `ddd7f74667c648866383495c1edad491c8cd50ed` | `BF5DB89B336867CEA5ED2D7850B692EFFB8B8AF07387399DCB1C89733C580882` | EXACT_HEAD_DISCOVERY |
| `generator/core/components.py` | `bcba6586e2c0d2f070bfedf81d4a31291025627e` | `152313BBC51F2B3F6528608706572C75A69D9BEE1192944D19E5195D5F217DF8` | EXACT_HEAD_DISCOVERY |
| `generator/layout/placement_clusters.py` | `0d93efe22ab400de8dae2da538f3e9c8dbad7bef` | `8A9CAEC975DC679F5F6FD0052655D20FB5009E7D203B80C6D410FAA838628477` | EXACT_HEAD_DISCOVERY |
| `generator/model/balanced_input.py` | `b51573ba13b99bdc33ed0502c611034d500e2338` | `867D4FFF94FF13FB766AE74D78595DA1C90679695BF77590D8B1154C5A4FFC68` | PREDECLARED |
| `generator/model/precision_cad_contract.py` | `b573c3e7f1e429b12eaa547af47c65552320bd17` | `B3F89BEDFCBE6A9C13684B8F1D066DED2E8825C59D85FA2ABADE36FA7E3E58F7` | EXACT_HEAD_DISCOVERY |
| `generator/model/prerouting_readiness.py` | `c28e74829730373ce9b5ead6990a362b472d2f01` | `F9A4FEEA3610CCB1ABA80BC5FE7E882C32AC03E33674083504E0A0F9CCE49411` | EXACT_HEAD_DISCOVERY |
| `generator/model/production_integrity_audit.py` | `de001eb8cf24326f1254a0535444e362461410a4` | `29D5307F0E5EF27E87A1ED085AE6C39E052AE3BB2C56435C5C78A3066ABD6724` | EXACT_HEAD_DISCOVERY |
| `generator/model/production_readiness.py` | `3a8fe26f18b753d298f3944003445fb19d132645` | `310D19146C41707F1009D3394431A8084A054F93ECA9ED2DC4E4D1D69D1705C3` | EXACT_HEAD_DISCOVERY |
| `simulation/config/ae066_ac_campaign.yaml` | `4930cb699ce6c9fa3026f5f06909f96160a279ae` | `5859C800E9025C471D27671F1D6FF327562BA7298B5D4B4D3AFD01EBF62839E8` | EXACT_HEAD_DISCOVERY |
| `simulation/config/ae076a_17v_requalification.yaml` | `a9b221c10c572223465441376a70c2ffafd36f03` | `30C8BE0DF8BC4C5F050EADE7065B32DA392DA324CD2EED75DBB35662E415B9D0` | EXACT_HEAD_DISCOVERY |
| `simulation/config/integrated_baseline.yaml` | `d1fbd751337c16fabac8cc9ba09205470ccccbad` | `78E8144B1F47810E6BF77E6CE168C0A9E8AEEA9F7F266F6E16C7111F536D9FD1` | PREDECLARED |
| `simulation/config/model_qualification.yaml` | `fc3db89f2eadfbfae95a069151f39bf751009188` | `2665598EE317D86DED32B3F74DB3A92727BC03B4D807438C9223DD1C37D92B90` | PREDECLARED |
| `simulation/models/cartridges/at_vm95sp_shellac.lib` | `b777d7107326ac33ed24c9c245a9df590559d2e5` | `7382C4D39E2FB539F75DEFEF504928A29FE05CCC48CF91E0E71159F29BE4677D` | EXACT_HEAD_DISCOVERY |
| `simulation/models/cartridges/grado_78c_shellac.lib` | `ecffd07aa2ebae1bf659938bcb642ee105d7eb5a` | `A29A876F04FBE17A95297C7E75BEB0A2E6FD6FF0F3D0B122650714892884589F` | EXACT_HEAD_DISCOVERY |
| `simulation/models/cartridges/grado_gold_8mz_shellac.lib` | `67768bec115513dc50443acced5c907613749665` | `FED6CB4BEAE0FFDE3B4482BF4CC226CFFCA5969C2B575484E39DA9DAD86633FB` | EXACT_HEAD_DISCOVERY |
| `simulation/psu/config/p1v.yaml` | `083f072f12af5daffe95b11ba6e2abae56074e01` | `8D2671055D2497B423F9AF669F6556C851727536E9F729937650A7757573F30A` | PREDECLARED |
| `simulation/results/ae076a_17v/ae076a_output_pre90_17v.json` | `038a2ac5978d92ce0fed835e69f0de8517635ee5` | `8F3A1197B4BBF729C40B0443E4BF302CCC88E667133702FD1B16E5630E79283B` | PREDECLARED |
| `simulation/results/run01_input_loading/ae066_run01.json` | `797934805d7dc95e0ed1756887ea59fe7bb85dd5` | `FA1F9ACEBD33530C3AA73AF013716094230D0BB203B73EFFA3AACC5F72086CE4` | PREDECLARED |
| `simulation/results/run02_gain_cmrr/ae066_run02.json` | `df137f277f11039c43dc1450d786aaef33e45c0c` | `14246B71FED083EBAA20C21918B02A8D65D4945A2EE5BC7F0931D59B3647A99F` | PREDECLARED |
| `simulation/scripts/ae065_integrated_run00.py` | `ca4267f8376625257316cf7f712d0ed4b9889fab` | `55EEBBA64C943768DF4A6FD7636ECAE326103002963112D45CAD9F4BA69844B7` | EXACT_HEAD_DISCOVERY |
| `simulation/scripts/ae066_run01_03.py` | `34b1b51fdc74f3938606c5f7c9e3058450f3b453` | `80FB181A7132F16C07DD104941A880D820035A4D153F8A67CE1E0118EC8DC6C2` | EXACT_HEAD_DISCOVERY |
| `simulation/scripts/ae070_run07.py` | `f11c749b44752968d854b2494ce2bcfa4f6fbc7e` | `EB377A601D00CC170A2C85104ACA2981BDCC3DEA5E4D5478FBAD86A990807922` | EXACT_HEAD_DISCOVERY |
| `simulation/scripts/ae076a_integrated_run00_17v.py` | `4bcc6011a756d73022a3b223b2781c5738ee96a3` | `53AA3E89BF1E8C8B57F27711CC931AA97B28A74A4E5CCA3382320CFAED2F6FDF` | EXACT_HEAD_DISCOVERY |
| `simulation/scripts/ae076a_output_pre90_17v.py` | `0b2ecbf1840cfa642361eefe91bce7d0832b8398` | `2B1A3D88CDED280F4B5B40BC9163AF4F3233BB1406DD3C7932D08EBFAA83D576` | EXACT_HEAD_DISCOVERY |
| `simulation/scripts/integrated_preflight.py` | `a2f8e8a2136848241997cb627abf0a5b0f12595f` | `67F65E56B9DFCD873D3279BC5A5033EAC4E99BD4488ACC012C1EC2A4B9C6629F` | EXACT_HEAD_DISCOVERY |
