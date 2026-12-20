# SHELLAC PH07C3C Stage A — MA-02B/C small-signal and receiver applicability review, Rev A0

**Date:** 19 December 2026  
**Status:** USER ACCEPTED — portable diagnostic evidence independently authenticated; physical model adequacy OPEN; NOT FOR FABRICATION; no numerical PCB allocation. This is an accepted documentary review, not approval of a substitute model.

**Acceptance record (19 December 2026):** The user queried whether OPA1612 differential and common-mode impedance had been confused. We reconfirmed TI SBOS450C Rev C p. 5: 20 kΩ ∥ 8 pF differential and 1 GΩ ∥ 2 pF common mode (per-leg interpretation explicitly provisional). The ~100 MΩ value is the extracted differential bridge, not common-mode resistance. Closed-loop negative feedback substantially reduces differential voltage; PRE_EQ does not see a 20 kΩ termination. The user agreed and instructed continuation. D01–D10 therefore accepted for documentation and the specified targeted MA-02D1 follow-up, with no physical model qualification or new release permission. Original reviewed proposal SHA-256 `b9552313de054390dc77d2799265458efb11caa8910efc5a508ccd04188babd3`; numerical conclusions and source pins retained.

## 1. Authority, scope and evidence authentication

Repository `CGShepherd/Shellac`, branch `feature/s35b-r02-seven-control-implementation`. Local console reported clean checkout and live-origin parity; independently verified live HEAD `e79c722723456e8d48f734b311c0477ce3977d4e`, predecessor `7f6200cc835114da14ec3ca7f9c027ed9a4bce56`. MA-02A documentation checkpoint `S35B_R02_PH07C3C_STAGE_A_MA02A_CHECKPOINT_20261216T082912300365Z`, manifest SHA-256 `bc289184cac49cd1387d05caf98b50ea9342b3385368b32630922aa2b7e24d6a`, exact-HEAD CI run 49753927747/job 153271894411: 847 passed in 49.98 s. Existing accepted working-state and review SHA-256 `671a8b986c4ed73c9fd2cf77748bf9e77651f69ef90449b7e1e1b3390301d235` and `c13c9c2610d92becb935d38b21e90a5c1ce13756b64bf47b7bbb401c4a5e8904`, respectively. No source change during MA-02B/C.

Portable archive `S35B_R02_PH07C3C_STAGE_A_MA02BC_20261219T140601773159Z.zip`:
- Archive SHA-256 `5a3fef3aaed7267af57a14d136b3f7e5cd9fb2e62941cb479bfa288593c9c1e6`; 3,134,456 bytes.
- Manifest SHA-256 `0c8ad689cebf14d01dce06aff1f5f1069c5b33e406e756358f51b410a665c78b`.
- Report SHA-256 `59782680efcb83ab6e4f5c28aecbd8eea089705091011400cec8e4d5a8bca869`.
- Worker SHA-256 `cf50a3f0d34dd9b41cf5eee57a948f7472084dc29d4f46415f905cf99b7a38d9`; 45,996 bytes. Exact match to the previously delivered worker.
- 261 manifest-listed payloads / 7,667,914 payload bytes, 262 unique ZIP entries including manifest. Full CRC, exact membership, sizes, strict JSON, cryptographic hashes and protected-source parity pass. All 30 reported Git blob identities independently matched live pinned commit; inherited raw SHA-256/byte-count records reconciled to MA-02A, updated document and supplemental replay-EQ pins. Private native RAW/log/model/solver bytes not acquired or redistributed. Native RAW/log hashes checked as metadata, not rehashed in this review.
- Inherited 365 authenticated payload occurrences across 33 archives; plus 261 portable payloads and wrapper gives **627 payload occurrences across 34 archives** after this portable review. Subsequent checkpoint shall count repeated copies only once.
- Independent standard-library replay source `SHELLAC_R02_PH07C3C_STAGE_A_MA02BC_PORTABLE_AUDIT.py`, SHA-256 `f44483c0cd8b37e4fa720f34f578621874c4b7418ac2c795b848de4f3f33603b`. It treats delivered worker as data, uses independent circuit-card identities, CSV parser, numerical equations, pivoted Gaussian solution and passive KCL. Replay command: `py -3.13 <audit.py> --ma02bc <MA02BC.zip> --ma02a <MA02A.zip>`. MA-02A ZIP pin `50970e5ae798f97a47b8c1ff7002352ca8ab76053ee259a82645086a0ce92ab5`. Negative tests rejected altered ZIP, wrong resistor and reversed current probe. No new simulation or formal separate human design assurance.

| Portable independent checks | Result |
|---|---:|
| Payloads | 261/261 PASS |
| Simulator-run identities, circuit scope and trace identities | 102/102 PASS (53 AC, 49 OP) |
| Exported complex observations (OP real values with zero imaginary field included) | 162,812 |
| Native-reported Cartesian point checks | 37/37 PASS |
| Archived MA-02A complex B1 comparisons | 7,230/7,230 PASS, exactly zero ratios |
| Derived complex observations recomputed | 32,195/32,195 PASS |
| Passive KCL/current-direction comparisons | 23,724/23,724 PASS, worst tolerance ratio 0.000410179 |
| Valid/ineligible pin-matrix frequency points | 576 / 267; independently pivot-solved and validity masks reproduced |
| SCH103 receiver fit and isolated/full comparisons | 16/16 and 11/11 PASS diagnostic rules |
| Matched OPA1655/OPA1656 B2/B45 OP/AC observations | 33,558 exactly equal |

Native/CSV maximum complex delta 6.5092519568e-11 V; maximum native tolerance ratio 2.8009561031e-7. Analytic 1 kΩ/159 nF RC calibration worst complex delta 2.8305244335e-16 V/V. Manifest and reported numerical calculations pass. Cross-environment computation comparisons use tightly bounded floating-point replay tolerances; these do not relax original investigation limits.

**Scope caveat:** Local worker reported successful private execution, all 102 runs and no selected diagnostic markers. The 37 native measurements are portable extracts reported by the worker, independently cross-checked against exported traces. This is not an independent invocation of the local LTspice solver or authentication of the private logs themselves; a documentary checkpoint must replay native RAW and selected native measurements from the private run locally. No physical validation inferred.

## 2. B1/B2/B3 — MA02A-F01 quantified, not physically closed

Native measurement path and exported Cartesian traces corroborate MA-02A peaks. The extended sweep did not move either sampled maximum. The following is gain magnitude relative to the nominal closed-loop gain of each fixture, not absolute gain in dB. Nominal ±17 V, 27°C, 10 kΩ load except reference conditions; independent small-signal AC normalisation, 10 Hz–100 MHz at 40 points/decade except B1 10 MHz. Peaks are sampled, not continuous maxima.

| Configuration | OPA1655/1656 peak V/V | Frequency MHz | Excess dB | OPA1612 peak V/V | Frequency MHz | Excess dB |
|---|---:|---:|---:|---:|---:|---:|
| Rs 1 kΩ, Rf/Rg 10 kΩ/10 kΩ (extended baseline) | 69.5065 | 5.30884 | 30.820 | 54.9758 | 9.44061 | 28.783 |
| Ideal source, 10 kΩ/10 kΩ feedback | 41.8393 | 5.62341 | 26.411 | 32.6683 | 10.0000 | 24.262 |
| Rs 100 Ω, 10 kΩ/10 kΩ feedback | 46.4156 | 5.62341 | 27.313 | 42.2801 | 10.0000 | 26.502 |
| Rs 1 kΩ, Rf/Rg 999 Ω/1 kΩ | 3.81306 | 8.41395 | 5.609 | 4.11611 | 16.7880 | 6.273 |
| Rs 100 Ω, 999 Ω/1 kΩ | 2.63146 | 8.41395 | 2.388 | 2.78158 | 19.9526 | 2.870 |
| Ideal source, 999 Ω/1 kΩ, ±15 V/25°C/2 kΩ | 2.53238 | 7.49894 | 2.054 | 2.59602 | 18.8365 | 2.270 |
| Unity, ±15 V/25°C/2 kΩ, no explicit CL | 1.09296 | 7.94328 | 0.772 | 1.03160 | 12.5893 | 0.270 |
| Unity, same conditions, 20 pF explicit CL | 1.11321 | 10.5925 | 0.932 | 1.05752 | 17.7828 | 0.486 |

Holding other settings fixed, scaling feedback impedance from nominal 10 kΩ arms to 999 Ω/1 kΩ reduces excess gain by ~25.21 dB (OPA165x) and ~22.51 dB (OPA1612); eliminating the source impedance alone reduces it by ~4.41 and ~4.52 dB. Reducing both impedances leaves 2.39 and 2.87 dB sampled excess. The evidence discriminates the dominant **feedback-impedance sensitivity**, with additional source-impedance interaction. It does not isolate every internal macro-model mechanism, uniquely prove negative feedback pole/phase-margin cause, or establish physical stability.

A diagnostic ideal-source estimate of the feedback impedance time constant uses Rf || Rg and differential plus common-mode input capacitance at the inverting terminal. The Thevenin resistance changes from 5 kΩ to ~499.75 Ω. With approximate 11 pF (OPA165x) or 10 pF (OPA1612), the simple pole estimate moves from ~2.89/3.18 MHz to ~28.95/31.85 MHz. This is explanatory order-of-magnitude arithmetic, not an extracted loop transfer, actual unity crossing, or phase-margin estimate; full dynamic model and source impedance alter it.

The 999 Ω/1 kΩ fixture carries current nominal SCH101 DEFAULT resistor values, but is not a cartridge/complete input stage; a 100 Ω source is a diagnostic comparator, not cartridge impedance. On sampled 20 Hz–20 kHz grid the maximum magnitude departure from nominal in B2 is 0.0001166 dB (OPA165x) and 0.0000314 dB (OPA1612); the largest absolute phase departures are ~0.0466° and ~0.0471°. These are model fixture results only, not PCB gain/phase allocations and not stability evidence.

Manufacturer reference [1, 2]: typical-characteristic plots generally use ±15 V, 25°C, 2 kΩ; the OPA165x electrical-characteristics table is specified at ±18 V/25°C/2 kΩ. OPA161x electrical-characteristics table covers its stated rail range with specified test conditions. Do not confuse typical-characteristic plots and electrical-characteristic tables. OPA165x gain-100 GBW 53 MHz and unity bandwidth 20 MHz, and OPA161x gain-100 GBW 80 MHz and unity bandwidth 40 MHz, are typical conditional characteristics, not blanket linear gain-bandwidth constants or guaranteed values. The B3 fixtures provide reference context only; they do not reproduce all manufacturer plots or the 100 mV transient response. No quantitative pass against manufacturer step response, phase margin or noise.

**Disposition:** MA02A-F01 remains OPEN, now attributed to a strongly impedance-sensitive model-fixture response rather than a portable export artefact. No compensation, selected-component, schematic or layout changes.

## 3. B4/B5 — actual complex mode/reference results; not whole-stage CMRR

A 1250 Ω/5000 Ω matched resistive differential amplifier represents the nominal converter arm ratios only, not the LT5400 network capacitance, grounded EP9, actual source impedances, mismatches or the full SCH101. Normalisations: Vd=Vp−Vn, Vc=(Vp+Vn)/2, Id=(Ip−In)/2, Ic=Ip+In; positive probe currents enter DUT. DM excitation ±0.5 V, CM both +1 V. ZOUT test external sources AC zero, external 10 kΩ removed, feedback network retained and 1 A AC mathematical injection into output.

| Model | DM magnitude at 1 kHz | CM magnitude at 1 kHz | DM/CM at 1 kHz (dB) | DM/CM at 19.953 kHz (dB) | ZOUT magnitude at 1 kHz / 19.953 kHz | DM peak excess / freq. | ZOUT sampled peak / freq. |
|---|---:|---:|---:|---:|---:|---:|---:|
| OPA1655/1656 | 4.00000153 | 4.77874e-6 | 118.455 | 96.101 | 76.30 µΩ / 1.256 mΩ | 4.797 dB / 4.217 MHz | 68.385 Ω / 5.309 MHz |
| OPA1612 | 3.99996011 | 4.81718e-6 | 118.385 | 117.726 | 1.168 mΩ / 1.355 mΩ | 5.999 dB / 9.441 MHz | 103.119 Ω / 11.220 MHz |

Thus meaningful peaking remains in the converter-ratio diagnostic fixture, including the exact-device OPA1655 candidate. Report complex DM and CM separately, not only their ratio, for subsequent factorial and cancellation studies. Neither ratio is product CMRR, an op-amp specification, nor allocated acceptance. Negative cross-mode port admittance elements can arise from active feedback; no physical passivity or stability finding. ZOUT is the stated unloaded closed-loop fixture, not intrinsic op-amp output impedance nor installed source impedance.

Matched OPA1655/1656 responses remain exactly equal in all 33,558 matched B2/B45 export values in this package, in addition to prior MA-02A equivalence. Retain exact-device OPA1655 in current converter architecture and independent original vendor distributions. No cross-device, dual-package, noise, large-signal, temperature or physical accuracy equivalence implied.

### 3.1 New subordinate finding MA02BC-F02 — OPA1612 impedance applicability discrepancy; supplementary OPA165x common-mode discrepancy

The two independent excitation columns are formed from measured model input-pin voltages and currents, not the external resistor-network port voltages. Define V=[Vd,Vc]^T and I=[Id,Ic]^T; solve I=YV. Reject Frobenius condition estimate >10,000. Valid points OPA1655/1656 each 195/281 (47/120 sampled audio points, first valid at 1.41254 kHz); OPA1612 186/281 (38/120 audio, first at 2.37137 kHz). Do not extrapolate the rejected LF results. DM/CM operating-point comparison passes. Independent pivoted Gaussian replay corroborates all validity decisions and 2,304 complex matrix entries at the 576 valid points.

For a symmetric two-leg shunt plus differential bridge interpretation only, Yleg=Ycc/2, Ybridge=Ydd−Ycc/4. This follows from the defined mode normalisation. Extracted values under fixed output load and bias may differ from device-intrinsic parameters; no precise resistance fit claimed for tiny conductances. Off-diagonal quantities are preserved; they are small relative to the principal susceptance near 10 kHz. At sampled 10 kHz:

| Quantity | OPA1655/1656 model projection | TI OPA165x typical [1] | OPA1612 model projection | TI OPA161x typical [2] |
|---|---:|---:|---:|---:|
| Condition estimate | 1405.0 | — | 2304.2 | — |
| Differential bridge conductance | 10.0198 nS | 10 nS | 10.00397 nS | **50 µS** |
| Equivalent bridge resistance | 99.802 MΩ | 100 MΩ | **99.960 MΩ** | **20 kΩ** |
| Differential bridge capacitance | 9.09999 pF | 9.1 pF | 8.00004 pF | 8 pF |
| Symmetric per-leg common conductance | 5.3230 pS | ~0.1667 pS if per-leg | 5.0398 pS | ~1 nS if per-leg |
| Equivalent common resistance per leg | 187.86 GΩ | 6 TΩ (typ) | 198.42 GΩ | 1 GΩ (typ) |
| Common capacitance per leg | 1.90000 pF | 1.9 pF | 2.00000 pF | 2 pF |

The common-mode comparison explicitly assumes datasheet per-input convention; a factor-of-two convention difference does not erase the observed order-of-magnitude differences. Document and verify convention and manufacturer reference bias/load in the follow-on. Capacitances accord very closely with the typical tabular values. The **OPA1612 differential resistive admittance is approximately 5,000 times lower** (equivalent R ~5,000 times higher) than the typical 20 kΩ entry. At ~2.985 kHz, 10 kHz, 19.953 kHz, 100 kHz and 1 MHz the reduced model Rbridge is approximately 99.96, 99.96, 99.96, 99.95 and 99.33 MΩ, respectively; at 1 MHz the condition estimate has improved to ~22.82. Thus this is not solely a low-frequency ill-conditioned inversion artefact. Typical value, fixture/bias/load difference and projection limitations preclude declaring a physical model defect or imposing a tolerance now.

The OPA165x differential resistance is consistent at low valid frequencies, but its extracted common-mode conductance also differs from the datasheet's typical value under the stated convention (~32 times higher at 10 kHz; tiny absolute quantity). OPA1612 common-mode conductance is ~200 times lower under that convention. Treat these as related open applicability findings, not new top-level gaps. Do not use either model to establish physical input resistive leakage, receiver loading or precise CMRR until sensitivity and provenance are reconciled. No change to original models or component choices justified.

## 4. C1–C3 — SCH103 model receiver

Exact current generator topology and source-derived selected branch values verified: 100 kΩ LF feedback resistor, 2.70 kΩ LF ground leg, ideal flat short or one complete selected R–C feedback branch, 750 Ω treble series resistor, declared selected treble capacitor branch, OPA1612 recovery with 11 kΩ/10 kΩ feedback. Selected nominal states only: five isolated first-stage bass configurations; full two-stage model for each bass with FLAT/T1600 treble plus RIAA/T2121, 16 fixtures. Unselected switch contacts ideal-open; no physical switch/testpoint/trace capacitance, supply impedance, downstream SCH107 load, or package coupling. POST_EQ open in full receiver fixtures. The source voltage is ideal and the PRE_EQ sense probe's positive current enters the receiver. A full receiver fixture is not the complete installed stage.

- All 16 state-specific nonnegative G+jωC fits satisfy the previously declared diagnostic criterion |Yfit−Y| ≤ 1e-10 S + 0.01 |Y| on the 120 sampled audio points (~21.135 Hz to 19.953 kHz). 1 kHz anchor C=2.0000250–2.0002701 pF and G=3.18–4.55 pS. Worst ratio 0.316179. The absolute floor is substantial relative to admittance near the low-frequency edge; this is not a uniform 1% accuracy claim.
- All 11 full-versus-isolated states satisfy the analogous audio diagnostic comparison, worst ratio 0.000603573. This is model-fixture-only evidence; the recovery stage and treble loading were included, but POST_EQ has no installed downstream loading.
- A single ideal 2 pF capacitor independently compared against all 16 traces meets the same sampled complex rule; worst ratio 0.315149 at 19.953 kHz, RIAA/T2121. This is **model-only mathematical compression**, not an approved physical/load substitution. It drops the ~60 nA OP bias current, cannot model negative conductance, and masks MA02BC-F02.
- Modelled PRE_EQ |Z| at 19.953 kHz is ~3.99 MΩ. For RIAA/T2121, Re(Y) is about −0.821 nS at that point, −2.103 µS at 1 MHz and −0.593 mS at 10 MHz. The pure 2 pF relative complex error grows from 0.328% at 19.953 kHz to 16.64% at 1 MHz and 90.0% at 10 MHz. No passivity claim for active model port; no RF simplification.
- The RIAA/T2121 LF stage shows sampled HF gain ~10.07 V/V at 10.593 MHz (the intentional LF transfer is frequency-dependent; peak is in the high-frequency subset, not total peak). Other non-flat bass networks show different HF responses. Do not infer actual instability from these magnitudes alone.
- OP example RIAA/T2121: I_IN ~59.999 nA, V_LFOUT ~7.318 mV, V_POST_EQ ~15.869 mV with ideal zero-DC source; no hardware offsets or bias-current qualification. Need preserve actual receiver where evaluating converter DC bias/headroom.

To test consequence of the conductance discrepancy without altering models, a first-order **frozen-pin-voltage sensitivity illustration only** uses the actual exported receiver V+, V−:
`ΔY = [(V+−V−)(1/20kΩ−1/100MΩ) + V+(1/1GΩ−1/200GΩ)]/V+`.
This assumes the common-mode R is per leg and rounded projected baseline resistances. It neither re-solves feedback nor is a conservative bound. It does not add a resistor to the product or vendor model. For full RIAA/T2121 the hypothetical |ΔY|/|Y| at 100 Hz, 1 kHz, 19.953 kHz is ~232%, 23.9%, 16.45%; for full FLAT/FLAT ~83.3%, 9.35%, 4.32%. This demonstrates that the small model-fit residual is not evidence of physical receiver admittance accuracy. However absolute ΔY remains small in the audio band (~2.92 nS at 100 Hz, 3.00 nS at 1 kHz and 41.25 nS at 19.953 kHz for RIAA/T2121). The fitted-load error need not translate into material system gain/CMRR error where upstream output impedance is low. Quantify actual stage sensitivity rather than conflating large relative admittance error with a demonstrated product performance error.

**Disposition:** Retain the full actual selected SCH103 receiver and preserve model uncertainty. No arbitrary resistor or capacitor termination, nominal surrogate approval, gain/phase allocation or physical load qualification. The 2 pF candidate may remain a diagnostic comparator only.

## 5. Accepted dispositions D01–D10 and next bounded work

| ID | Accepted disposition |
|---|---|
| D01 | Accept 261/261 portable evidence and 102/102 diagnostic execution; numerical and passive KCL replay as recorded; no claim of formal model qualification. |
| D02 | Accept native/archived B1 correlation within portable scope. Preserve all private RAW/log evidence locally and require local exact replay during documentary checkpoint. No MA-02A rerun. |
| D03 | Keep MA02A-F01 OPEN, classify feedback-impedance sensitivity with source interaction. No physical stability verdict, no compensation/part/layout change. |
| D04 | Accept B2/B3 fixture-only gain and phase evidence. Reference conditions are contextual, not manufacturer curve qualification. |
| D05 | Accept B4/B5 explicit complex transfer/port results and condition-screened matrix results as model diagnostics. Do not convert fixture DM/CM ratio into product CMRR or ZOUT into installed source impedance. Preserve exact OPA1655 model; no surrogate or vendor model modification. |
| D06 | Open subordinate MA02BC-F02: differential and common-mode conductance applicability discrepancy; associate OPA1612 with SA-10, OPA165x common-mode conductance with SA-03. No additional top-level numerical gap. Typical quantities are not guaranteed or verified at identical reference conditions; no unilateral model defect declaration. |
| D07 | Accept receiver equivalence only within model sampled audio-band diagnostic scope. Reject simplified physical termination approval; 2 pF comparator only. Preserve DC bias and active complex receiver, negative-real and RF evidence. No all-25-state claim. |
| D08 | Next after this documentary checkpoint and exact-HEAD/Dropbox/CI authentication: **targeted MA-02D1** applicability follow-up, before relying on MA-03 receiver factors. (1) Verify input-impedance measurement convention and manufacturer table/reference conditions; direct independent low-frequency pin-admittance fixture with a DC operating-point preserving bias servo or equivalent, controlled DM/CM excitations, current-probe KCL, adequate conditioning and exact model originals. Benchmark at stated nominal and relevant reference conditions; distinguish model conductance, stimulus convention and datasheet interpretation. Seek manufacturer model-scope evidence if needed; no model replacement. (2) If discrepancy survives, sensitivity-only external parallel conductance perturbations around unchanged model, separately DM and CM, calculated from nominal typical values minus extracted conductance; account for DC-bias change explicitly and conditions, not a production model, tolerance or worst-case bound. Compare actual SCH103 representative FLAT and RIAA states and converter/receiver interaction, retaining complex DM/CM, ZOUT, PRE_EQ admittance and gain/phase. (3) Focused loop/return-ratio and small-signal transient plausibility checks for actual DEFAULT gain leg and converter feedback with relevant load/boundaries, and the affected SCH103 states; DC preserving injection and independent sign/sanity check, no new binding stability margin. Native model stability vs physical circuit stability remain distinct. RF/loop results beyond proven model domain diagnostic. Establish bounded fixtures and thresholds before worker. If material uncertainty remains, retain hold and classify MA-03 as model-only diagnostics, or first obtain additional evidence. |
| D09 | Preserve MA-03 eight-case DEFAULT converter/EP9/receiver factorial and later justified LOW/HIGH/current-condition sensitivity; full selected receiver for any physical-boundary investigation, model applicability for each metric, not arbitrary R or C. Do not run MA-03 before independent documentary checkpoint and disposition of the targeted applicability gate. Other MA-02D noise, overload/recovery, supply/temperature and hardware correlation deferred until relevant engineering decision. |
| D10 | Retain all existing obligations and release holds. No production changes or PCB allocation. Checkpoint documentation-only; preserve local private evidence and prior working state. |

MA-02D1 is a newly accepted subdivision of the previously deferred MA-02D, justified by this finding. It is not authority to acquire replacement device models, change vendor files, change the schematic, modify BOM/PCB placement or make a physical qualification claim. Establish specific scope, investigation thresholds, model-domain suitability and stop conditions separately; avoid full generic model/temperature/noise campaign. The intended MA-03 factorial remains unchanged unless the user explicitly accepts a revised scope after MA-02D1.

## 6. Holds and handover

SA-01/02 retain historical-only closure; SA-03..10 OPEN; 13 numerical gaps and six whole-board risks OPEN. MA02A-F01 and MA02BC-F02 OPEN; model adequacy OPEN, no allocation. Retain all accepted functional, measurement-boundary, numerical, mechanical, screening, connectivity, DFM, service/recoverability and assurance requirements and all historical evidence. Exact source/vendor/solver pins retained. No model distribution/vendor bytes, no routing, layout freeze, BOM freeze or manufacturing release. All four permissions FALSE. Standard Chat, one bounded transaction. User accepted D01–D10 following differential/common-mode clarification; documentation-only checkpoint authorised; independently authenticate Git, Dropbox and exact-HEAD CI after checkpoint before next worker. Living handover remains `PROJECT_SHELLAC_WORKING_STATE.md`, to be updated only on accepted documentary checkpoint, with existing history preserved.

## References

1. Texas Instruments, OPA165x data sheet, SBOS901C, Rev C (March 2019, revised September 2022), electrical characteristics p. 6 and typical characteristics pp. 10–12: https://www.ti.com/lit/ds/symlink/opa1655.pdf .
2. Texas Instruments, OPA161x data sheet, SBOS450C, Rev C (July 2009, revised August 2014), electrical characteristics p. 5 and typical characteristics pp. 9–11: https://www.ti.com/lit/ds/symlink/opa1612.pdf .
3. Prior accepted MA-01/MA-02A reviews and `generator/blocks/replay_eq.py`, `generator/model/replay_eq.py`, `generator/blocks/balanced_input.py`, and `generator/model/balanced_input.py`, exact pinned Git commit above. Historical simulation lib topology is contextual only.
