## CURRENT — S35B-R02 PH07C3C Stage A MA-02B/C small-signal and receiver applicability checkpoint (19 December 2026)

**Classification:** MA-02B/C diagnostic review ACCEPTED; MA02A-F01 and MA02BC-F02 OPEN; physical model adequacy OPEN; no allocations; NOT FOR FABRICATION.

- Predecessor `e79c722723456e8d48f734b311c0477ce3977d4e`, parent `7f6200cc835114da14ec3ca7f9c027ed9a4bce56`, predecessor state blob `e8b7bf842b7bb9d6955f62a6dda4dd57c04d9b95` SHA-256 `671a8b986c4ed73c9fd2cf77748bf9e77651f69ef90449b7e1e1b3390301d235`. Prior MA-02A checkpoint `S35B_R02_PH07C3C_STAGE_A_MA02A_CHECKPOINT_20261216T082912300365Z`, manifest `bc289184cac49cd1387d05caf98b50ea9342b3385368b32630922aa2b7e24d6a`, exact-HEAD CI run 49753927747/job 153271894411, 847 passed. User accepted D01–D10 after confirming OPA1612 differential/common-mode distinction. Accepted review `docs/knowledge/SHELLAC_PH07C3C_STAGE_A_MA02BC_SMALL_SIGNAL_REVIEW_Rev_A0.md` SHA-256 `9d38a1d6132c366230f14e224549df6ee9cd1fbfcf259eec28da8aaa0ef93c73`, original proposal `b9552313de054390dc77d2799265458efb11caa8910efc5a508ccd04188babd3`.
- MA-02B/C ZIP `S35B_R02_PH07C3C_STAGE_A_MA02BC_20261219T140601773159Z.zip` SHA-256 `5a3fef3aaed7267af57a14d136b3f7e5cd9fb2e62941cb479bfa288593c9c1e6`, manifest `0c8ad689cebf14d01dce06aff1f5f1069c5b33e406e756358f51b410a665c78b`, report `59782680efcb83ab6e4f5c28aecbd8eea089705091011400cec8e4d5a8bca869`, investigation worker `cf50a3f0d34dd9b41cf5eee57a948f7472084dc29d4f46415f905cf99b7a38d9`, independent portable audit `f44483c0cd8b37e4fa720f34f578621874c4b7418ac2c795b848de4f3f33603b`. Verified 261 payloads/102 runs, 30 source identities, 162,812 complex export observations, 37 native Cartesian points, 7,230 exact MA-02A comparisons, 32,195 derived comparisons, 23,724 passive KCL checks, 576 valid pin matrices/267 rejected points, 16 receiver fits/11 isolated-full comparisons, 33,558 exactly equal matched OPA1655/1656 values. 627 occurrences/34 archives after portable review; checkpoint `S35B_R02_PH07C3C_STAGE_A_MA02BC_CHECKPOINT_20261220T063544860897Z` projects 636/35 after independent publication authentication (10 payloads, already-counted MA02BC ZIP excluded).
- B1 local native RAW/log replay 102/102 and 37 measurements, no simulation rerun. MA02A-F01 OPEN: feedback-impedance sensitivity dominant; source interaction; converter-ratio OPA1655 fixture still 4.797 dB sampled excess near 4.217 MHz. No physical stability or loop margin conclusion. MA02BC-F02 OPEN: OPA1612 projected 99.96 MΩ differential bridge vs TI typical 20 kΩ; ~8 pF differential, 2 pF common per leg align; common resistive discrepancy under provisional per-leg convention; OPA165x related common-mode conductance discrepancy. Associate SA-10 and SA-03, not new top-level gap; typical/reference conditions, model projection conditioning and bias/load differ. No physical defect declaration. SCH103 2 pF model-only audio diagnostic comparator, not physical equivalent; preserve full selected receiver, DC bias, complex active/RF response; downstream SCH107 load and PCB parasitics absent from C fixtures. Relative admittance discrepancy is not demonstrated system error.
- **ONE next bounded transaction:** targeted MA-02D1, only after independent Git/Dropbox/exact-HEAD CI authentication. Bias-preserving independent DM/CM pin admittance at relevant reference/nominal conditions; verify convention and model scope. If discrepancy persists, external conductance sensitivity-only perturbations with unchanged exact vendor originals and DC treatment, representative FLAT/RIAA and converter interaction; focused diagnostic loop/step checks at actual boundaries. Propose exact fixtures, thresholds and stop gates before execution; no binding margins, production model or layout change. MA-03 eight-case DEFAULT factorial remains unchanged, subject to applicability disposition; later justified LOW/HIGH/current-condition sensitivity. Other MA-02D domains deferred until required.
- SA-01/02 historical-only closure, SA-03..10 OPEN, all 13 numerical gaps and six whole-board risks OPEN. Retain all prior functional, measurement-boundary, numerical, mechanical, screening, connectivity, DFM, service/recoverability and assurance obligations. Original vendor/model/solver pins and rollback evidence unchanged. Final routing FALSE, layout freeze FALSE, BOM freeze FALSE, manufacturing release FALSE. Standard Chat only.

---

## HISTORICAL — S35B-R02 PH07C3C Stage A MA-02A composition checkpoint (16 December 2026)

**Classification:** MA-02A nominal simulator composition PASS accepted; MA02A-F01 OPEN; model adequacy OPEN; no allocations; NOT FOR FABRICATION.

- Predecessor `7f6200cc835114da14ec3ca7f9c027ed9a4bce56`, parent `0b710fd4c0654909824898e114f1abf6cc074e20`, working-state blob `7c55bd5e564eff43be3d147e310e316231cef25a`, SHA-256 `924b1d0a0cd8742dc56c6b80f8db996b0d2b4947f514164d3bfaafaef096a1f6`. Prior MA-01 checkpoint `S35B_R02_PH07C3C_STAGE_A_MA01_CHECKPOINT_20261216T072957549949Z` manifest `5c98c0aeef18b13a143affc297e6ca5d6ee8579f84378b4440d54edf73f53489`, remote CI 49744440611/job 153240570593, 847 passed. Accepted review `docs/knowledge/SHELLAC_PH07C3C_STAGE_A_MA02A_COMPOSITION_REVIEW_Rev_A0.md` SHA-256 `c13c9c2610d92becb935d38b21e90a5c1ce13756b64bf47b7bbb401c4a5e8904`. MA-02A ZIP `S35B_R02_PH07C3C_STAGE_A_MA02A_20261216T075645534427Z.zip` SHA-256 `50970e5ae798f97a47b8c1ff7002352ca8ab76053ee259a82645086a0ce92ab5`, manifest `c4b78092cf0936c9ac20aab80123e594b06394ef1970e0a68c3bbaa342cac68e`, report `77679c415ac276724d9e0083096aa16a2569bd9ada6e8ea7984b0dd07a84807f`, worker `d84b2f65db136eee77e337d8f7c50e517ab077f9246bafeb5c80799374f33893`. 359 payload occurrences / 32 archives after portable review; checkpoint `S35B_R02_PH07C3C_STAGE_A_MA02A_CHECKPOINT_20261216T082912300365Z` projects 365 / 33 following independent authentication (seven payloads, previously counted ZIP excluded).
- Ten runs, 18/18 comparison groups, 21,780 pointwise comparisons, no threshold exceedance; A4/A5 identical, OPA1655/1656 equivalent in this fixture only. Original models and solver pins retained, OPA1655 controlled unqualified. No namespace rewrite. Private native RAW/log replay local, no vendor redistribution. MA02A-F01 OPEN: sampled gain peaks 69.5065 V/V at 5.30884 MHz (OPA165x), 54.9758 V/V at 9.44061 MHz (OPA1612). No physical stability conclusion.
- **ONE next bounded transaction:** MA-02B/C consolidated after independent Git, Dropbox, exact-HEAD CI verification. Native measurement cross-check and source/feedback impedance discrimination first; manufacturer conditions; DM/CM, input admittance/output impedance; actual SCH103 OPA1612 feedback receiver complex PRE_EQ admittance, simplification only if evidenced. MA-02D deferred until needed; MA-03 eight-case factorial and later current-condition sensitivity remain. No model changes or allocations.
- SA-01/02 historical only, SA-03..10 OPEN, 13 numerical gaps, six whole-board risks OPEN. Preserve all functional, numerical, mechanical, screening, connectivity, recoverability and assurance obligations. Final routing FALSE, layout freeze FALSE, BOM freeze FALSE, manufacturing release FALSE. Standard Chat only.

---

## HISTORICAL — S35B-R02 PH07C3C Stage A MA-01 OPA1655 source review checkpoint (15 December 2026)

**Classification:** MA-01 REVIEW ACCEPTED; CONTROLLED UNQUALIFIED CANDIDATE; MODEL ADEQUACY OPEN; PCB ALLOCATIONS UNASSIGNED; NOT FOR FABRICATION. User explicitly accepted MA-01 dispositions D01–D10.

- Pre-transaction HEAD `0b710fd4c0654909824898e114f1abf6cc074e20`, parent `4379d289d15d8d268de2fa471dbf7194dc59b1b6`, working-state blob `30eb9b0555a170af810fe5eea4c577546766e554` and SHA-256 `2b6e14edbaf96cddb77fb5273ef69c4fa8da47a2ef11637fefd3a4ed3179e044`. Accepted MA-01 review `docs/knowledge/SHELLAC_PH07C3C_STAGE_A_MA01_OPA1655_SOURCE_REVIEW_Rev_A0.md`, SHA-256 `1bc4e53271607c7fef883b624fc4505465a3bde0552be1309643ef5b22fe534d`. Predecessor archive `S35B_R02_PH07C3C_STAGE_A_SCH101_MODEL_APPLICABILITY_CHECKPOINT_20261215T212616790995Z`, manifest `67ffb04d78ba0ba55ebd257e5b817370c77c14c6686f34cadc3d3691cc838f5c`; prior independent CI run 49651567555/job 152925491815, 847 passed. MA-01 portable `S35B_R02_PH07C3C_STAGE_A_MA01_20261215T214458220801Z.zip` SHA-256 `8d474c87f8fe6955c27780eed42c4a474d402efa51c515b0a55f854df6f40781`, manifest `ce3f795679840de2fec1654a4d2e9e1e5d63bec483738396317e7a3eed6fe9de`, report `3d36c52c542f38a05eecbac33716833f1b08e066b9daa44f356745051cf8324d`, acquisition worker `9327d74923e17ea58b37e6ca963f7dcde6c7ba18a47048114d3cdcca6776bb76`. Prior authenticated 329 payload occurrences / 30 archives after MA-01 review. Current checkpoint `S35B_R02_PH07C3C_STAGE_A_MA01_CHECKPOINT_20261216T072957549949Z` projects 336 / 31 following independent verification (8 payloads, one previously counted ZIP; acquisition worker newly included). No vendor payload in governed evidence.
- Controlled unqualified TI OPA1655 SBOMC44A, Final 1.4: archive `17655e1722818ab57c836f52037f707a9940a4aa2b005ca423c0d414bda7b83e`, member `d173ffa5276403e18fcf791ddd310b4390158b7a5ca779be851741d8a4d463c9`. Private cache `ShellacVendorLocal/S35B_R02_PH07C3C_STAGE_A_MA01_20261215T214458220801Z`. Preserve original vendor bytes and existing OPA1656/OPA161x/LT5400 identities; no redistribution or model substitution. Static 78 distinct global subcircuits, 42 local model overlaps (12 differing); scope isolation OPEN. Main-body textual correspondence 176/206, not electrical equivalence. Original interface flag false means explicit check not supplied; legacy five-port order true. No rewrite or acquisition rerun.
- **ONE next bounded transaction:** MA-02A after independent Git/Dropbox/exact-HEAD CI authentication. Isolated references A1–A3 and composed normal/reversed include order A4/A5; compare DC and complex AC per device under corresponding electrical conditions. Establish fixture thresholds and scope before execution; no vendor changes absent demonstrated need. MA-02B small signal and MA-02C actual SCH103 receiver admittance follow; MA-02D additional domains deferred until required. MA-03 factorial remains unchanged. No new simulation, numerical authority or gap closure at this checkpoint.
- SA-01/02 historical closure only, SA-03..10 OPEN; 13 numerical gaps and six whole-board risks OPEN. Retain cumulative functional, numerical and measurement-boundary authorities, all prior mechanical/electrical/screening/connectivity/serviceability/recoverability obligations; final routing, layout freeze, BOM freeze, manufacturing release all FALSE. Standard Chat only.

---

## HISTORICAL — S35B-R02 PH07C3C Stage A SCH101 source/model applicability preflight checkpoint (15 December 2026)

**Classification:** PREFLIGHT REVIEW ACCEPTED; MODEL ADEQUACY OPEN; PCB ALLOCATIONS UNASSIGNED; NOT FOR FABRICATION. User explicitly accepted the review and instructed continuation. No model substitution or design change.

- Pre-transaction HEAD `4379d289d15d8d268de2fa471dbf7194dc59b1b6`, parent `60bc604346702096b07eb9d3481f563399993d7c`, working-state blob `1c906449ee9e6d079cc61696a4fc2ecb51e9cbe7` and SHA-256 `0d6f18acfb48b3ef67520101d9c4bcd209f4ad68356f0fc375b97ce3099ed3bf`. Accepted consolidated review `docs/knowledge/SHELLAC_PH07C3C_STAGE_A_SCH101_MODEL_APPLICABILITY_Rev_A0.md`, raw SHA-256 `70f126eb5954260c7858b06a3cc7b1609c800f7d4b23be135171df6e1f539bd1`. Exact preflight `S35B_R02_PH07C3C_STAGE_A_SCH101_MODEL_APPLICABILITY_PREFLIGHT_20261215T203420478215Z.zip`, SHA-256 `11760ed887514e74de9b2d24806109af3d47e4b195510412b73d900c1293f550`, manifest `44db530758590e8c8361d906a27b812fddfc0f6d0816323b6afa1542d0871ada`, worker `745a6cc9f33e25ac4cbf3899fcd1f2876a56875478a752330c9fda872c71a8c3`, report `73f7dc883a0312aef9005a02f9d54648005d0c52341823fd52f0da8e446dac40`. 25 pinned source blobs, five raw pins, three supplemental libraries, 26 payloads, 701076 source bytes. 321 payload occurrences across 28 archives independently authenticated before this checkpoint (294 + 26 + ZIP wrapper); do not count the copied preflight wrapper twice. Checkpoint evidence directory `S35B_R02_PH07C3C_STAGE_A_SCH101_MODEL_APPLICABILITY_CHECKPOINT_20261215T212616790995Z` under established Dropbox reports root; checkpoint manifest, new distinct payload count, commit/parent, exact two-file scope and exact-HEAD CI require independent post-publication authentication. Prior CI 49401445995/job 152052083272, 847 passed in 33.53s; prior local 847 passed in 105.70s. New local regression required. This index does not certify its own commit or remote CI.
- SA-03: exact local OPA1656 and OPA1612 sources retained; no OPA1655 candidate in bounded search. Acquire official TI OPA1655 as unqualified local source only. SA-04: exact LT5400-7 subcircuit has eight capacitors attached to EP9; historical NC101 differs electrically from implemented quiet 0VA. Reuse LT5400 model; retain physical bond and B-grade MPN. SA-10: PRE_EQ drives actual SCH103 OPA1612 non-inverting LF input directly, no lumped load; legacy +/-17V RUN00 default-only representation not current model qualification. Static metadata only, vendor originals local and not redistributed; model accuracy, namespace composition, actual receiver admittance and all consequential behavioural mechanisms OPEN.
- Accepted sequence MA-01 source acquisition/inspection, MA-02 targeted model applicability and composition, MA-03 eight-case converter/EP9/receiver discrimination at DEFAULT and nominal +/-17V, then justified additional states before separate sensitivity proposal. No repeat historical campaigns without identified gap. Preserve Stage A methodology, SA-01/02 historical-only closures, SA-03..10 OPEN, 13 open NA gaps, NA-11 documentary-only closure, six R-WB risks OPEN. No new numerical limit, simulation, geometry, PCB, screen, part or model substitution. All four permissions FALSE. Preserve cumulative standard, numerical reconciliation, all 170 edges, 42 anchors, eight witnesses, 28 masks, TP floors, case 1/8 neither selected, TP503/C5093 gap, eight development supports/four TE columns, seven controls, H802, R909 sole fitted intended bond, C909/D901/D902 DNP, GC-01..03, six/eight and NKK/C&K discrepancies, all existing physical, electrical, mechanical, screening, connectivity, service, independent assurance, lean pack/clean-room and recoverability obligations. Preserve production and rollback identities.
- **ONE next bounded transaction:** after independent checkpoint authentication and exact-HEAD remote CI, MA-01 acquire official OPA1655 model locally, record provenance and hashes, inspect interface, hierarchy, dependency and helper-name compatibility against existing exact OPA1656/OPA1612 models. No vendor payload redistribution, no simulation, no model qualification or source changes. Standard Chat only.

---

## HISTORICAL — S35B-R02 PH07C3C Stage A SCH101 measurement-boundary checkpoint (14 December 2026)

**Classification:** MEASUREMENT_METHODOLOGY_ACCEPTED; CURRENT OPERATING ENVELOPE AND MODEL APPLICABILITY OPEN; PCB ALLOCATIONS UNASSIGNED; NOT FOR FABRICATION. Explicit user acceptance of Rev A0 methodology and historical dispositions, not electrical qualification or design change.

- Pre-transaction HEAD `60bc604346702096b07eb9d3481f563399993d7c`, parent `9dd6118ea1feaed1cd8c628ff12f0e1f4b64f52c`, state blob `84f805bc4809c4f4627613272adee792fe3fc4c9` and state raw SHA-256 `6AC8C97956186DBCB695960A708FB467FC5E1B5020649630E1BB8409DC3ED979`. Accepted record `docs/knowledge/SHELLAC_PH07C3C_STAGE_A_SCH101_MEASUREMENT_BOUNDARY_Rev_A0.md`, SHA-256 `58E335A18E2F3AA5FA644BDA2B400FD74E2B9B3E594C65A9DF81044D22AA82AD`; original proposal SHA-256 `F39BC877B5E0221ED28C27E63FDEBF768C20511FEE64EBAE0EDA7893350072A9` preserved verbatim beneath governing notice. Original preflight `S35B_R02_PH07C3C_STAGE_A_SCH101_BOUNDARY_PREFLIGHT_20261214T213152921766Z.zip`, SHA-256 `5DF41B902C63A49FE9B17FBE71264BA7610DA4AC2F7C4E90B5FD77AC63504EF0`, manifest `DF3AA386E0FFDAD228478CF5E2C61846C677D358DC59BEFB348DD2358F0D6F86`, worker `05DA2317111D2F62F0DD4846DF8747487CCB622192A38009EDBFEE0EE53EB2C6`. Independent chat authentication: 45 payloads, 43 source blobs (25 declared, 18 discovery), three raw pins, 877339 source bytes. Prior 242 payloads across 25 archives inherited; with preflight 287 across 26 (no repeat prior investigations). Prior exact-HEAD CI 49389615468/job 152009928185, 847 passed in 33.66 s, nine successful steps. Prior local 847 passed in 65.65 s. New checkpoint evidence directory `S35B_R02_PH07C3C_STAGE_A_SCH101_BOUNDARY_CHECKPOINT_20261214T214732114297Z` under established Dropbox reports root. Verify resulting commit/parent, exact two-file scope, manifest/payloads and independent exact-HEAD CI after publication; this index does not certify its own commit or CI. Local 847-test regression required before publication.
- Accept MB101-01, 02a/b/c, 03, 04 and MB108-01 with explicit differential/common-mode/reference/fixture semantics; formal stage boundary MB101-02c to loaded MB101-04. SA-01/02 historical normalisation and gain-reference interpretation closed only; SA-03..10 OPEN. Historical RUN01/RUN02 nominal and AE-076A RUN00 retain scope; no repeat without identified gap. OPA1655/OPA1656 applicability, LT5400 EP9, legacy default-only RUN00, actual source/cable/common-mode/HF, card/contact, rail envelope, noise and clipping definitions OPEN. Nominal +/-17 V only; no new operating limits. RUN08/09/10/13 coordination retained. All 13 open numerical gaps and six R-WB risks remain OPEN; NA-11 documentary-only closure retained. No new model substitution or simulation.
- Retain numerical reconciliation `50d8f42bf6a9bba24737f1513abe2a9758596f20` and cumulative functional standard `e8cd11e9b6cdace45dd7b58cc7ac28413c3cc3ee` unchanged, 170 edges, 42 anchors, eight witnesses, 28 masks, TP floors 3.5 mm any / 5.976524910 mm L/R, provisional case 1 and alternate case 8 neither selected, TP503/C5093 projected gap OPEN, eight development supports, four independent TE columns, seven controls, H802, R909 sole intended fitted bond, C909/D901/D902 DNP, NKK/C&K and six/eight discrepancies, screening GC-01..03, assembly/DFM/service and recoverability. No selection, circuit, geometry, screening, routing, layout/BOM freeze or manufacturing change. All four permissions FALSE. Retain independent assurance and clean-room/lean pack obligations.
- **ONE next bounded transaction:** after independent authentication of this checkpoint and exact-HEAD CI, perform source/model applicability preflight per accepted Rev A0 section 7, pin the three supplemental authored libraries, inspect exact local vendor model hashes/metadata and functions without vendor redistribution; reconcile OPA1655, LT5400 EP9 and current generator/load model (SA-03/04/10). Establish model adequacy before proposing separate current-condition sensitivity work. No new allocations, no rerun of prior nominal campaign or placement search absent identified gap. Standard Chat only.

---

## HISTORICAL — S35B-R02 PH07C3C numerical system authority reconciliation checkpoint (14 December 2026)

**Classification:** NUMERICAL_SYSTEM_AUTHORITY_RECONCILIATION_ACCEPTED; PCB PERFORMANCE/PARASITIC BUDGETS UNASSIGNED; NOT FOR FABRICATION. User instructed continuation after recommendation to accept Rev A1 and checkpoint it. 49 records, AE-049 §§1–22, 14 gap identities (13 open, NA-11 documentary semantics closed only); historical continuity-index semantic review complete within its stated scope. Second-pass same-assistant verification is not formal independent design assurance.

- Pre-transaction HEAD `9dd6118ea1feaed1cd8c628ff12f0e1f4b64f52c`, parent `602a6f3e7f30548772ebbed327366e25982a1676`, state blob `c6da6855a4063a7018830d74182585e45756ffa6`. Accepted numerical review `docs/knowledge/SHELLAC_PH07C3C_NUMERICAL_AUTHORITY_RECONCILIATION_Rev_A1.md`, SHA-256 `BCDD658D7EE743BC42190DBA694200414FA182018143BE7C84A321880D2530F9`; verbatim proposal SHA-256 `16177CB623CE3F1C9E9363ED5046944202F4394C3E753696E42D87055DB04628`. Checkpoint evidence directory `S35B_R02_PH07C3C_NUMERICAL_AUTHORITY_CHECKPOINT_20261214T204909899742Z` under established Dropbox reports root. Manifest and exact commit/parent/allowed-path diff, local regression and independent exact-HEAD CI must be verified after publication; this index does not certify its own commit or remote CI. Prior CI 49381008587/job 151979348458 exact preceding HEAD, 847 passed in 44.72s (inherited independently authenticated evidence). Prior 235 raw payloads across 24 archives remain inherited, not newly replayed. Prior checkpoint manifest SHA-256 `183C46199BCBAB052CE27B9A090A9AB354E89C1547535222ECC2C65AAE447733` is rechecked locally; exact 30 proposal source blobs checked plus CI workflow; local compile and 847-test suite required for publication.
- NA-11 resolved on executable evidence: AE-069 YAML, runner and structured results establish 5 Vrms-equivalent input, ±7.071067812 V extreme DC samples, not ±5 V peak. ±13 V sweep is not qualified envelope; static model not actual clipping or dynamic THD/stability. AE-076A 4.66 Vrms input / 2 kΩ / 9.071872 Vrms predicted output, 0.215721 dB to published PRE90 sensitivity, not clipping margin. Other model/hardware limits retained. No new simulation, PCB limits or design changes. AE-049 retained under AE-076D; conditional predicates, historical rail/fault review triggers and current ±17 V nominal preserved; actual operating range open.
- All six R-WB risks OPEN. Preserve cumulative functional standard unchanged (blob `e8cd11e9b6cdace45dd7b58cc7ac28413c3cc3ee`); 286/286 components, 672/672 named terminals, 170 edges, 42 anchors, eight witnesses, 28 service masks, 3.5 mm any TP and 5.976524910 mm L/R floors, case 1 provisional preference and case 8 alternative neither selected, TP503/C5093 ~0.1983 mm projected gap OPEN. Preserve eight development supports, four independent TE columns, seven controls, H802, NKK/C&K and six/eight authority discrepancies, upstream BBM, sole intended fitted R909 0VA–CHASSIS bond, C909/D901/D902 DNP, one-off recoverability, final lean pack and clean-room reproducibility. Individual removable SCH101 L/R cans primary investigation only; mandatory no-frame/no-lid, frame-only, complete-can comparisons and separate lands; partition reserve, SCH103 conditional. No new screen, bond, geometry, stack-up, support migration or placement selection. RUN06 bench and RUN08–RUN14 remain OPEN. All four permissions FALSE. Retain preceding historical records verbatim apart from the former top CURRENT heading relabelled HISTORICAL.
- **ONE next bounded transaction:** after independent authentication of this documentation checkpoint and exact-HEAD CI, reconcile design-driving system operating and measurement conditions before numerical PCB budget derivation. Start with a source-pinned definition of the SCH101 cartridge/source/load, gain, CMRR stimulus/reference and noise measurement conditions, coordinated with current ±17 V PSU envelope and RUN08 node/stress methodology; identify explicit unknowns and scope a proportionate RUN10 sensitivity/verification proposal. Do not rerun completed nominal or mechanical investigations absent a specific gap. No numerical allocation or candidate change in that transaction without a separate reviewed proposal and acceptance. Standard Chat only. Preserve GC-01..03 and release holds.

---

## HISTORICAL — S35B-R02 PH07C3C accepted whole-board functional authority checkpoint (14 December 2026)

**Classification:** FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN; NOT FOR FABRICATION. Explicit user acceptance on 14 December 2026 of fifteen whole-board requirements (WB-01..11, SCR-01..03, MECH-DEP), four refinements PR-01..04, three governing clarifications GC-01..03, six R-WB risks retained OPEN and proportionate verification methodology. Overall placement and physical qualification OPEN. No new numerical or implementation authority.

- Pre-transaction HEAD 602a6f3e7f30548772ebbed327366e25982a1676, direct parent 6c2c566adfcf25f69d7d69aca4a01775a30a378c, working-state blob 7e5bc2fd7c806c3e2e43a0a2004c3befca21666d. Previous independently authenticated CI run 48856698473/job 150236280378, exact checkout HEAD, 847 passed in 34.14s, nine successful steps. Local checkpoint regression: 847 passed in 53.58s. Evidence archive: S35B_R02_PH07C3C_WHOLE_BOARD_FUNCTIONAL_AUTHORITY_CHECKPOINT_20261214T200648406267Z. Independently authenticate resulting commit, direct parent, exact two-file scope, standard/state blobs, six checkpoint payloads, accepted prefix/notice/suffix and exact-HEAD remote CI before next substantive transaction.
- Whole-board preflight S35B_R02_PH07C3C_WHOLE_BOARD_LAYOUT_AUTHORITY_PROPOSAL_PREFLIGHT_20261211T202129609965Z; manifest SHA-256 67BDE8DDAA7376C266BDBDBC2C126F12BE1822CF49E1FB9BF1C5B2F6C410C813; report 9925C57CC8EC1861EE15BE84F5E1C39E0910320CB3FAE7CEAB0A17E3236CBBF3; requirements AC30DB790D3009FB86D0AE835472252E473D02D49AAED767680F3DD53044F98F. Proposal S35B_R02_PH07C3C_WHOLE_BOARD_LAYOUT_AUTHORITY_REVIEW_PROPOSED_20261212T115919168792Z; manifest AF041B15F93041F7F267044D5E69FC9AE15971EF1CF4105F572A866951D1BA04; worker 187CA5C54B3C3D6503058F17FA3625436806CF9DB54392CF16BD1C453F4B9084; proposed standard 81AE7EF7A616CCC56DAC6A28AD3AE29A724F4199AB5C8222E5A64EA6FD56C434; increment 2E5771516A3D303894ACA02F638CF9C5FFDE20A62824620D925CF052BB9A051E; summary DCACF74578F1A4D3FFC1BF72A7F66630B6B6C2F92E0B0866766E038C02DA8219. Independent chat review authenticated all nine proposal payloads, exact accepted standard prefix and original increment; live baseline unchanged. Local checkpoint replay: 229 raw payloads across 23 archives (224 functional/preflight/proposal plus five PH05B). With this six-payload checkpoint: 235 across 24 archives (230 plus five PH05B). No historical evidence rewritten.
- Accepted cumulative standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_SCH107_SCH108_SCH109_MECHANICAL_ONLY_WHOLE_BOARD_Rev_A0.md; canonical SHA-256 E0DB57B5DA0CEA8C702D6984BE21FB97AFCC11513EDC1ECAEC4DFB921F9989A1. Prior standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_SCH107_SCH108_SCH109_MECHANICAL_ONLY_Rev_A0.md; blob cda8f0076522c8ec475bb6a2364665e91894418f; SHA-256 2F11A872FFFD1F75BCCCC53E6EDE66D321E37AE44E2FF5D1918CF2F931B8F348. Original prior bytes and proposal increment retained verbatim; governing acceptance notice inserted between them. Original 286/286 components and 672/672 named terminal functional coverage unchanged. 170 edges, 42 anchors, eight witnesses (case:assignment {0:111,1:114,8:327,9:330,16:579,17:582,24:813,25:816}), 28 masks, existing TP floors 3.5 mm any / 5.976524910 mm L/R retained. Case 1 provisional preference, case 8 alternative; neither selected. TP503/C5093 ~0.1983 mm projected gap OPEN.
- Governing clarifications: GC-01 — WB-06 proportionate parasitic modelling: Conservative analytical bounds are sufficient where they demonstrate adequate margin. Targeted numerical extraction is required where simpler methods cannot resolve a consequential engineering decision. No blanket full-board extraction requirement, and no relaxation of performance requirements. GC-02 — SCR-01 screening comparison methodology: The no-frame/no-lid, frame-only and complete-can configurations may initially be assessed analytically or through appropriate simulation. Physical comparative testing should be planned around a single build where practical. Assess any permanent screening-frame lands and associated copper separately from fitted metalwork. A lid-off comparison is not an unscreened control; no requirement to manufacture three PCBs. GC-03 — Numerical allocation and placement sequencing: Numerical rule derivation and non-binding placement feasibility may proceed iteratively within separately governed transactions. Neither provisional geometry nor provisional numerical assumptions constitute accepted placement or routing authority.
- Screening: individual removable SCH101 L/R cans primary investigation, unscreened mandatory comparison, partition reserve only if justified, SCH103 conditional. Distinguish no frame/lid, frame-only, complete can and lands/copper effects; analyse ingress, bond/seam impedance, loading, CMRR, thermal and service. No selected screen geometry/material/footprint or bond. Preserve nominal ±17 V, R909 sole intended fitted 0VA–CHASSIS link, C909/D901/D902 DNP, upstream BBM, NKK/C&K discrepancy, seven controls, H802 and RUN08–RUN14. Existing four-layer source nominal 1.60 mm is distinct from historical 1.51 mm development substrate; no new stack-up allocation. No arbitrary split plane or new copper rule.
- Keep AE-076B six upper-cover supports, current four native interim holes and PH05B selected-next eight lower-carrier supports distinct. Represent eight development supports and four independent TE columns in future integrated constraint model, with layer-specific copper, actual hardware, installed/service/tool envelopes and tolerances before final placement acceptance. Six/eight decision discrepancy remains OPEN. No migration. PH05B nine raw intersections, 197 partial solids, zero reported component hits, zero lid samples and two nominal 0.045 mm separations are limited diagnostics; physical qualification OPEN. Production PCB 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B, rollback candidate_07 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC unchanged. Retain one-off recoverability, no speculative respin, separate pre-fab design verification/authorised prototype/physical qualification/final release. All four release permissions false.
- **ONE next bounded phase:** Reconcile existing controlled numerical system requirements and evidence applicability, before PCB-specific performance/parasitic budget allocation; read-only proposal and independent review. Complete outstanding historical semantic review obligation without reopening closed investigations absent a contradiction. GC-03 allows iterative non-binding geometry only in separate governed transactions. No placement or implementation authority, no final routing or freeze. Historical working-state bytes/index authenticated, fresh full semantic review still outstanding (not represented complete). Carry all earlier checkpoints forward below; this index is not design authority.

---

## HISTORICAL — S35B-R02 PH07C3C accepted mechanical-only functional authority checkpoint (11 December 2026)

**Classification:** FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN; NOT FOR FABRICATION. User explicitly accepted MECH-01 through MECH-08 and all four independent peer-review clarifications on 11 December 2026. Overall placement acceptance OPEN; physical mechanical qualification OPEN; not PASS_FOR_LAYOUT.

- Pre-transaction HEAD 6c2c566adfcf25f69d7d69aca4a01775a30a378c, parent b846cd7b41deec72859bff6cd9925e5d9baaa926, state blob abc9048c2086a85572c2cf72d935e9cabb1ac1de. Prior independent exact-HEAD CI 48804510597/job 150051116201, 847 passed in 49.68s, nine successful steps. Local checkpoint regression: 847 passed in 45.22s. Evidence archive: S35B_R02_PH07C3C_MECHANICAL_ONLY_FUNCTIONAL_AUTHORITY_CHECKPOINT_20261211T191705971049Z. Independently authenticate resulting commit, parent, standard/state blobs, six checkpoint payloads and exact-HEAD CI before the next transaction. Node.js 20 warning deferred.
- Accepted proposal S35B_R02_PH07C3C_MECHANICAL_ONLY_AUTHORITY_REVIEW_PROPOSED_20261211T155933063641Z; manifest SHA-256 BFC7E4DF1FD5ED835C79FDB6B45453F9C371F3D0B6C5DDF34AD513E9E6C16E27; proposal worker SHA-256 2922E48B2009201AB861EAABA158ABCA91024BBF677C09C8A85EFC83E7948918; proposed standard SHA-256 36629E8A94170033B1FAE3FA11F52305A3332A8C1E2BFF6545D3A033D727C2D8; increment SHA-256 F262733D2C3FCDC37CC555A19D5179F523AA6E1FABD0DFABEE65E6F1E60431E4; preflight SHA-256 28F2AD1B2DAD6982D0ACECA0FB2594B141867238541D3C9D4EFE64057ADCC3F1. Independent Dropbox authentication: exact manifest and 14/14 payloads; exact record, authority, witness and standard prefix/suffix replay. Local replay: 205 functional payloads across 19 archives plus five PH05B payloads (210 total across 20 archives) before this checkpoint. With this six-payload checkpoint: 211 functional payloads across 20 archives plus five PH05B payloads (216 total across 21 archives). No inventory reconstruction or placement search.
- Accepted cumulative original functional inventory coverage 286/286 components and 672/672 named electrical terminals; MH1-MH4 four original board-only records, zero named terminals, four unnumbered 3.2 mm NPTHs, zero associated edges/anchors, eight MECH requirements and four clarifications. This is not physical, numerical, routing or placement qualification. Original inventory signature 174318D28E95FC01D7D79CF04E1E4D30002348207900C1E4FBC6E57EB6B60544 and manifest 276057559E656651E182C256275229D9B57AD04700753B031A1F4076A316B798 retained.
- Accepted cumulative standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_SCH107_SCH108_SCH109_MECHANICAL_ONLY_Rev_A0.md; canonical SHA-256 2F11A872FFFD1F75BCCCC53E6EDE66D321E37AE44E2FF5D1918CF2F931B8F348. Retained prior standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_SCH107_SCH108_SCH109_Rev_A0.md, blob 15a39164f23defccd2d9716523b7a8ce0dac22f8, SHA-256 6423D42D2FFC85AE6FBAFEA989A43F0D7C6BE015D621995034C810B3A9552885; all earlier standards unchanged. Exact prior prefix and original mechanical proposal suffix preserved; governing acceptance notice inserted between them.
- Governing clarifications: MECH-04: Evaluate every copper layer, but do not require identical exclusion regions on every layer. Derive layer-specific rules from drill registration and fabrication tolerances, conductive hardware contact and washer movement, laminate compression and damage, electrical isolation and dielectric integrity, and sensitive analogue reference-plane disturbance. Avoid unnecessary reference-plane discontinuities. Whole-board review must establish the appropriate layer-specific rules; no numerical rule allocated. MECH-05: The two nominal 0.045 mm PH05B model separations are diagnostic only; neither proves an actual assembled gap or adequate preload. Qualify the complete clamping stack, tightening torque, thread engagement, support height variation, board thickness, coplanarity and deformation. No arbitrary torque or deflection limit without evidence. MECH-07: Distinguish pre-fabrication design verification, separately authorised development prototype fabrication, physical prototype verification and qualification, and final manufacturing release. CLOSE_BEFORE_FAB must not create a circular dependency requiring physical qualification of a prototype before its separately authorised fabrication. No prototype fabrication permission or release-hold change is granted. MECH-08: The selected-next eight-support architecture must be represented in the eventual placement constraint model before final placement acceptance. The whole-board review must explicitly account for mechanical architecture reconciliation and support envelopes. This is not authority to migrate the additional supports now.
- Preserve AE-076B six upper-cover supports, four-hole native interim contract and PH05B Option 2 eight lower-carrier supports as distinct authority layers. Decision-index six/eight discrepancy OPEN. No architecture supersession, support migration, new binding limits, new PCB candidate, screening hardware, ground bond or stack-up selection. PH05B manifest F16AADB3A42629CE822DA0DBD1A40CB2701BAE5CF87EDDC291C4DC456F72BB25; results 553025B03C00B1108672E7AA728D6B08E4A8AE31292BA3CF462508609684B716; nine raw intersections, partial 197 component solids, zero reported component hits and zero PH05B lid samples; no full qualification. Actual carrier rail fit, fasteners, tolerance/preload, NKK seating/numbering, UB226 cap/travel, TE hardware and torque, harness and MH1/H101, stiffness/coplanarity/isolation OPEN.
- Retain production PCB SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B; rollback candidate_07 SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC; 170 edges, 42 anchors, 28 service masks, eight witness identities {"0": 111, "1": 114, "16": 579, "17": 582, "24": 813, "25": 816, "8": 327, "9": 330}, TP floors 3.5 mm any pair and 5.976524910 mm L/R, eight development supports, four TE columns, seven controls, H802. Case 1 provisional preference, case 8 alternative, neither selected. TP503/C5093 ~0.1983 mm projected gap OPEN. Retain nominal +/-17 V rails, rail extrema OPEN, NKK/C&K discrepancy, upstream BBM bias issue, RUN08-RUN14, sole intended fitted R909 0VA-CHASSIS link, one-off recoverability and lean final design pack. All four release permissions false.
- **Next bounded phase: Whole-board audio layout-rule gap review including screening; no implementation or release authority.** Only after independent checkpoint/CI authentication, review board-wide stack-up and reference continuity, aggressor/victim zoning, high-impedance copper area, shared return impedance, Kelvin connections, capacitive coupling, balanced symmetry, magnetic/harness coupling, thermal effects, leakage/cleanliness, and chassis/shield continuity. Assess removable individual SCH101 L/R cans, chassis-mounted partitions, conditional SCH103 screening; distinguish electrostatic/RF and low-frequency magnetic screening; evaluate loading, CMRR, parasitics, coupling, thermal, bonding, height, tool/service, mechanical architecture and recoverability. Scope only; no new hardware, footprint, bond, numerical rule, stack-up, candidate selection or release. Separate proposal, independent review, explicit acceptance and checkpoint. Retain all historical evidence and living state below.

---

## HISTORICAL — S35B-R02 PH07C3C accepted SCH109 functional authority checkpoint (11 December 2026)

**Classification:** FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN; NOT FOR FABRICATION. User accepted SCH109 and four peer-review clarifications on 11 December 2026. Overall placement acceptance OPEN; not PASS_FOR_LAYOUT.

- Pre-transaction HEAD b846cd7b41deec72859bff6cd9925e5d9baaa926, parent 791540109a6f4cd036735849dd0901498a694a61, state blob 1d76caa11ed6aa967c60ec3b89362e844261098f. Independently authenticated CI run 48767809147/job 149923907771, exact HEAD, 847 passed in 39.52s; all nine steps successful. Local checkpoint regression 847 passed in 52.41s. Checkpoint evidence S35B_R02_PH07C3C_SCH109_FUNCTIONAL_AUTHORITY_CHECKPOINT_20261211T143647042988Z. Independently authenticate resulting commit, parent, standard/state blobs, archive and exact-HEAD CI before next transaction. Node.js 20 warning deferred.
- Accepted proposal S35B_R02_PH07C3C_SCH109_AUTHORITY_REVIEW_PROPOSED_20261211T141541447367Z, manifest SHA-256 4AE96F879A67911D1C726B8AC6D37F23BC8231BA340CF9A66DECCD9A16308118; worker SHA-256 AA6A2F56DA4D4C390E2AC68777796704939CF14E6850944176571D289E56A133; proposed standard SHA-256 8C53CFA294469BD845FB483608054006F0D623291E9E95EB92B5D858E7AA2DFC; preflight SHA-256 51A81DBDFF7F3F22EB64D1541FBB39B23CFC53FC9109FBB10FCA866928B24A5D. Independent chat authenticated 14/14 payloads, 689 source-record occurrences, 39 Git blob identities, seven logical interfaces, 36 independent analytical comparisons and 1,696 witness comparisons. Local replay verifies 185 raw payloads across 17 archives, exact preflight and proposal registers, analysis, source index, standard and inherited witnesses. Original inventory signature 174318D28E95FC01D7D79CF04E1E4D30002348207900C1E4FBC6E57EB6B60544; manifest SHA-256 276057559E656651E182C256275229D9B57AD04700753B031A1F4076A316B798. No inventory reconstruction or placement search.
- SCH109 accepted: 13 components (4 native, 9 source-only), 17 named terminals (6 common, 11 source-only), zero inherited edges, two anchors, 192 external interfaces, 124 shared-context components and 341 nested terminals. Terminal B/D 10/7; anchor B 2. Context not additional coverage. Nine supplementary requirements and four clarifications accepted. Cumulative 282/286 components, 672/672 named terminals; mechanical-only MH1–MH4 remain.
- Accepted cumulative standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_SCH107_SCH108_SCH109_Rev_A0.md; canonical SHA-256 6423D42D2FFC85AE6FBAFEA989A43F0D7C6BE015D621995034C810B3A9552885. Retained prior standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_SCH107_SCH108_Rev_A0.md, blob 322a4d41042d187c03bf06e34d192ca548078fd2, SHA-256 2969CA10D22B6894FA48DECA8C1168B6089171076C0494C9EAC9D5858537B4A0; all earlier standards unchanged. Exact prior prefix and original SCH109 proposal suffix preserved. Clarifications: LED current authority: retain 8.2 kOhm / 1% and AE-076A fixed 2.4 V design assumption at nominal 17 V (1.780488 mA). BOM 1.9 mA is approximately 6.7% above this calculation and is documentation debt, not a resistor change. Actual LED I-V, rail extrema and temperature remain OPEN. Indicator return impedance and dynamics: equal branch currents cancel algebraically only at an ideal common reference. For signed branch-current magnitudes the victim disturbance is Z_v+(f) I_+(f) - Z_v-(f) I_-(f); cancellation depends on both currents and transfer impedances. Matching resistors alone is insufficient. Vishay 83029 typical 50 pF at zero reverse bias and 1 MHz is not the installed forward-biased incremental capacitance or a guaranteed maximum. Retain actual LED dynamics, harness parasitics and distributed transfer impedance for whole-board review; no allocated limit. Fault and assembly recoverability: reverse overstress is possible despite current limiting. Verify polarity, actual termination, insulation, strain relief and service arrangement. Replacement of either indicator without board respin or destructive modification is a controlled recoverability objective, not approval of connectors, protection circuitry or PCB features. TP9901/TP9902 remain diagnostic nodes, not approved flying-lead solder terminations. Control authority discrepancy: separately reconcile intended final NKK/C&K part designation, source/BOM/current-facing records, actual native footprint/contact mapping and installed physical/electrical qualification. None is closed by functional acceptance. TE MRJE3404 / 1825537-3 remains sole selected matrix part; no substitution or reopening.
- **Next bounded phase: PH07C3C_FUNCTIONAL_LAYOUT_AUTHORITY_REVIEW_MECHANICAL_ONLY.** Review the original four mechanical-only inventory records MH1–MH4, zero named electrical terminals; distinguish interim native geometry from current selected-next mechanical authority. Authenticate source/native evidence and inherited mechanical/assembly/clearance/isolation/service obligations. Proposal, independent review, separate explicit acceptance and governed checkpoint; no physical qualification inferred from inventory closure.
- **Approved future whole-board high-performance audio layout-rule gap review (user decision 11 December 2026):** After SCH109 and mechanical-only inventory acceptance; before numerical routing rules and final placement freeze. Topics: stack-up/reference continuity; aggressor-victim zoning; high-impedance copper area; shared return impedance; Kelvin sensing; capacitive coupling; balanced impedance symmetry; magnetic field/harness management; thermal symmetry; leakage/cleanliness; chassis and shielding continuity. Dedicated screening assessment: removable individual SCH101 L/R cans; chassis-mounted conductive partitions; selective SCH103 screening if justified; distinguish electrostatic/RF from low-frequency magnetic shielding; parasitic capacitance; cartridge loading; CMRR; interchannel coupling; thermal effects; chassis/0VA bonding; height; test-point access; service and manufacturing; one-off controlled recoverability. No screening hardware, footprint, bonding change, new numerical rule or stack-up approved. R909 sole intended fitted 0VA-CHASSIS link. No release permission. This is approved future review scope only, not implemented authority.
- Retain ±17 V nominal, rail tolerance OPEN, NKK/C&K and upstream BBM issues, RUN08–RUN14 OPEN, all 170 edges, 42 anchors, 28 service masks, eight supports, four TE columns, seven controls, H802, physical/connection/DRC/probe/service/assembly obligations. Eight retained witnesses {'0': 111, '1': 114, '8': 327, '9': 330, '16': 579, '17': 582, '24': 813, '25': 816}; retain >=3.5 mm any TP and >=5.976524910 mm L/R; case 1 provisional preference, case 8 alternative, neither selected; TP503/C5093 projected gap ~0.1983 mm OPEN. Production PCB SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B; rollback PCB SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. All four release permissions false. R909 sole intended fitted 0VA–CHASSIS link. No develop merge, routing, layout/BOM freeze, manufacture or production promotion. Standard ChatGPT; consolidated fail-closed user-run scripts; final lean design pack and clean-room reproducibility retained.

## HISTORICAL — S35B-R02 PH07C3C accepted SCH108 functional authority checkpoint (11 December 2026)

**Classification:** FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN; NOT FOR FABRICATION. User accepted SCH108 and five peer-review clarifications on 11 December 2026. Overall placement acceptance OPEN; not PASS_FOR_LAYOUT.

- Pre-transaction HEAD 791540109a6f4cd036735849dd0901498a694a61, parent ab9548e07046498f43a694f1eb9bdc3d1b52b862, state blob b72c24a25417b8499c256afba74186505c881fe4. Independently authenticated exact-HEAD CI run 48621919621/job 149422214437, 847 passed in 49.93s. Local checkpoint regression 847 passed in 107.66s (0:01:47). Checkpoint evidence S35B_R02_PH07C3C_SCH108_FUNCTIONAL_AUTHORITY_CHECKPOINT_20261211T105012605221Z. Independently authenticate resulting commit, parent, working-state and standard blobs, archive and exact-HEAD CI before next substantive transaction. Node.js CI warning deferred; no workflow edit.
- Accepted proposal S35B_R02_PH07C3C_SCH108_AUTHORITY_REVIEW_PROPOSED_20261211T062321644061Z; manifest SHA-256 DF0BFAD3170FFB6A26A8D046C963EC5BEEEEAD050F1AC7C10A7C752785D7136B; executed worker SHA-256 4D29CDBEBA737999CC478C811D5710FF3E3C192633955E8B4623BCA083FD32EC; proposed cumulative standard SHA-256 228D4582B761F8A7CE5D0DE2A92861C5FB873AA437F6C9E2B215922BF912C0D3. Independent chat verified all 13 new payloads, 796 source record occurrences, exact accepted standard prefix, 486 independent passive-network sample evaluations and 1,696 witness comparisons. Checkpoint authenticates 165 raw payloads across 15 archives and replays all six review record sets, analytical results, source authority, supplementary requirements, exact proposal and eight witnesses. Original inventory signature 174318D28E95FC01D7D79CF04E1E4D30002348207900C1E4FBC6E57EB6B60544. No inventory reconstruction, placement search or candidate generation.
- SCH108 accepted: 44 components (41 native, three source-only), 101 named terminals (90 common, seven source-only, four PCB-only mechanical retention pads), 30 inherited edges, eight TP anchors, 177 external interfaces, 116 shared-context components, 320 nested terminals; nine supplementary requirements. Terminal A/B/D 72/24/5; edge A 30. Cumulative 269/286 components and 655/672 named terminals. Context not additional coverage. No new numerical limit or waiver.
- Cumulative standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_SCH107_SCH108_Rev_A0.md; canonical SHA-256 2969CA10D22B6894FA48DECA8C1168B6089171076C0494C9EAC9D5858537B4A0. Retained prior standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_SCH107_Rev_A0.md, blob e7bd0288c476922c2da0ea8f4e730ab6b7433836, SHA-256 C58C62D63BF4F2C6D8803414C720C81DEBBB109591626A3E2E72E7499F7C7307; all earlier standards unchanged. Exact prior accepted prefix and original SCH108 proposal suffix preserved. Five accepted clarifications: output impedance versus balance; passive mode-conversion normalisation; loaded versus open-circuit output ceiling; PRE90 operating envelope; continuous fault feed versus stored-charge injection. Existing AE-049 criteria and AE-076A nominal requalification retained. Retain ±17 V nominal, rail tolerance OPEN, NKK/C&K discrepancy and upstream BBM OPEN, prior PSU/grounding/fault/PDN obligations and RUN08–RUN14 OPEN.
- **Next bounded phase: PH07C3C_FUNCTIONAL_LAYOUT_AUTHORITY_REVIEW_SCH109.** Review complete SCH109 functional block; authenticate actual inventory scope, source/native topology, inherited edges, anchors, interfaces and shared context. Separate source facts, engineering judgement, existing numerical authority and proposed verification obligations; retain all previous standards and holds. Proposal only, independent review and separate explicit user acceptance before next governed checkpoint. No inventory reconstruction, placement search, candidate generation, routing or relaxation. Following completion of SCH109 and mechanical-only review, consider a separate whole-board high-performance audio layout-rule gap review before deriving numerical routing rules; no additional rule adopted in this checkpoint.
- Retain original inventory and eight witnesses, cases 0/111, 1/114, 8/327, 9/330, 16/579, 17/582, 24/813, 25/816. Retain >=3.5 mm any TP and >=5.976524910 mm L/R; case 1 provisional preference, case 8 alternative, no selection. TP503/C5093 projected gap ~0.1983 mm remains OPEN. Preserve all 170 edges, 42 anchors, 28 service masks, eight supports, four TE columns, seven controls, H802 and all physical, mechanical, connectivity, DRC, probe, service, assembly and release obligations. Production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B; isolated rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. All four release permissions false. No develop merge, final routing, layout/BOM freeze, manufacturing or production promotion. Standard ChatGPT; consolidated fail-closed user-run scripts, isolated staging and verified publication; final lean design pack and clean-room reproducibility retained.

## HISTORICAL — S35B-R02 PH07C3C accepted SCH107 functional authority checkpoint (10 December 2026)

**Classification:** FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN; NOT FOR FABRICATION. User accepted SCH107 and four peer-review clarifications on 10 December 2026. Overall placement acceptance OPEN; not PASS_FOR_LAYOUT.

- Pre-transaction HEAD ab9548e07046498f43a694f1eb9bdc3d1b52b862, parent fb34e1817f3495fa86e9f21c7a06bbbb9ce8223b, state blob fa5fb948967e6b726915c6931b79859a9db371b0. Independently authenticated exact-HEAD CI run 48598987274/job 149339556119, 847 passed in 50.60s. Local checkpoint regression 847 passed in 105.77s (0:01:45). Checkpoint evidence S35B_R02_PH07C3C_SCH107_FUNCTIONAL_AUTHORITY_CHECKPOINT_20261210T185305177271Z. Independently authenticate resulting commit, parent, working-state and standard blobs, archive and exact-HEAD CI before next substantive transaction. Node.js CI warning deferred; no workflow edit.
- Accepted proposal S35B_R02_PH07C3C_SCH107_AUTHORITY_REVIEW_PROPOSED_20261210T182301738068Z; manifest SHA-256 E17426B779BC80300DEDA7BE517E714551F51655CAEB6515553E756EC47B4BFB; executed worker SHA-256 3611DE7ABE852939F484FFAFE95ADFB3A53B70330CA937AE550E36574ACA67FF; proposed cumulative standard SHA-256 B39F81160C189108BD8EBD44ED38A69D7409E9B5E3988926955877E75126BB1F. Independent chat verified all 13 new payloads, 768 source record occurrences, exact accepted standard prefix, 620,544 ideal corner-frequency evaluations and 1,696 witness comparisons. Checkpoint authenticates 146 raw payloads across 13 archives and replays all six review record sets, analytical results, source authority, supplementary requirements, exact proposal and eight witnesses. Original inventory signature 174318D28E95FC01D7D79CF04E1E4D30002348207900C1E4FBC6E57EB6B60544. No inventory reconstruction, placement search or candidate generation.
- SCH107 accepted: 42 components (41 native, one logical), 91 named terminals (90 common, one source-only), 28 inherited edges, eight TP anchors, 176 external interfaces, 114 shared-context components, 309 nested terminals; eight supplementary requirements. Terminal A/B/D 66/24/1; edge A/B 24/4. Cumulative 225/286 components and 554/672 named terminals. Context not additional coverage. No new numerical limit or waiver.
- Cumulative standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_SCH107_Rev_A0.md; canonical SHA-256 C58C62D63BF4F2C6D8803414C720C81DEBBB109591626A3E2E72E7499F7C7307. Retained prior standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_Rev_A0.md, blob 07c817a5ade4238ca2001751fed26805d3d2d835, SHA-256 64C4A8AD979E8BEAF0D73E6D310D22DA055E65D48991DA7863574BA9415AB306; all earlier standards unchanged. Exact prior accepted prefix and original SCH107 proposal suffix preserved. Four accepted clarifications: half-power cutoff definition; absolute tolerance versus matching and assembled response allocation; correlated Stage B internal-node amplitudes/headroom; switch-state loading and upstream BBM bias. Existing AE-049 criteria and DR-039 retained. Retain ±17 V nominal, rail tolerance OPEN, NKK/C&K discrepancy and upstream BBM OPEN, prior PSU/grounding/fault/PDN obligations and RUN08–RUN14 OPEN.
- **Next bounded phase: PH07C3C_FUNCTIONAL_LAYOUT_AUTHORITY_REVIEW_SCH108.** Review complete SCH108 functional block; authenticate actual inventory scope, source/native topology, inherited edges, anchors, interfaces and shared context. Separate source facts, engineering judgement, existing numerical authority and proposed verification obligations; retain all previous standards and holds. Proposal only, independent review and separate explicit user acceptance before next governed checkpoint. No inventory reconstruction, placement search, candidate generation, routing or relaxation.
- Retain original inventory and eight witnesses, cases 0/111, 1/114, 8/327, 9/330, 16/579, 17/582, 24/813, 25/816. Retain >=3.5 mm any TP and >=5.976524910 mm L/R; case 1 provisional preference, case 8 alternative, no selection. TP503/C5093 projected gap ~0.1983 mm remains OPEN. Preserve all 170 edges, 42 anchors, 28 service masks, eight supports, four TE columns, seven controls, H802 and all physical, mechanical, connectivity, DRC, probe, service, assembly and release obligations. Production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B; isolated rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. All four release permissions false. No develop merge, final routing, layout/BOM freeze, manufacturing or production promotion. Standard ChatGPT; consolidated fail-closed user-run scripts, isolated staging and verified publication; final lean design pack and clean-room reproducibility retained.

## HISTORICAL — S35B-R02 PH07C3C accepted SCH106 functional authority checkpoint (10 December 2026)

**Classification:** FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN; NOT FOR FABRICATION. User accepted SCH106 R1 and three clarifications on 10 December 2026. Overall placement acceptance OPEN. Functional characterisation only; not PASS_FOR_LAYOUT.

- Pre-transaction HEAD fb34e1817f3495fa86e9f21c7a06bbbb9ce8223b, parent b377dedb4107e12ad8d6860b67787f5df67605e1, state blob a5f2211f5de9311346f61ac4d33ed3a8eb9daec3. Independently authenticated exact-HEAD CI run 48592357361/job 149315467004, 847 passed in 50.22s. Local checkpoint regression 847 passed in 59.63s. Checkpoint evidence S35B_R02_PH07C3C_SCH106_FUNCTIONAL_AUTHORITY_CHECKPOINT_20261210T165501631930Z. Independently authenticate resulting commit, parent, working-state and standard blobs, archive and exact-HEAD CI before next substantive transaction. Node.js CI warning deferred; no workflow edit.
- Accepted proposal S35B_R02_PH07C3C_SCH106_AUTHORITY_REVIEW_PROPOSED_20261210T164856645156Z; manifest SHA-256 97C36EC6CE2B86B698BEB68D9DC67B1CE77DE02FE25DF8D9491C73AAC81629E7; executed R1 worker SHA-256 FE83B2E2B1D4D61EEC8BE3A9027C68F98C4B89317A3BAC86890EC99021327D73; proposed cumulative standard SHA-256 A52735BF83DA9A0C9C957EF9C4F625A7905ED3B2A460F8C4998ABDC6798A67B9. Independent chat reproduced all thirteen payload hashes, exact standard prefix and 701 original record occurrences including 338 nested context terminals. Checkpoint replays 127 raw payloads across eleven archives, six review record sets, illustrative analysis, supplementary and source authority, exact proposal text and eight witnesses. Full inventory signature 174318D28E95FC01D7D79CF04E1E4D30002348207900C1E4FBC6E57EB6B60544. No inventory reconstruction, placement search or candidate generation.
- SCH106 accepted: 22 components (19 native, three source-only), 45 named terminals (37 common, one intentional NC, seven source-only), zero inherited electrical edges, four TP anchors, 176 external interfaces, 116 shared-context components and 338 nested context terminals, twelve supplementary requirements. Terminal sensitivity A/B/D 26/17/2. Cumulative 183/286 components and 463/672 named terminals. Context is not additional coverage. All source facts and inherited limits retained; no new binding limits or waivers.
- Cumulative standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_SCH106_Rev_A0.md; canonical SHA-256 64C4A8AD979E8BEAF0D73E6D310D22DA055E65D48991DA7863574BA9415AB306. Previous cumulative standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_Rev_A0.md, blob 95b85f7e77461936e86c29c3e0e4757d541d1da6, SHA-256 4A05DCB9F7FABE1304AA2F27A14E231B009BD49790C263A40AEBBEE90B4863D9, and all earlier standards unchanged. Exact prior accepted prefix and original SCH106 proposal suffix preserved. Governing acceptance notice includes three approved clarifications: typical idle-current estimate and planned resistive loads are planning evidence, not qualified margin; ideal charge/voltage rise is not fault authority; system grounding and test equipment must be evaluated without compromising protective earth. Retain R909 sole intentional 0VA–CHASSIS link and C909/D901/D902 DNP, ±17 V nominal with actual rail tolerance band OPEN; RUN13/RUN14, part qualification and extracted PDN remain OPEN. Previous SCH101/SCH103/SCH104/SCH105 acceptance notices and clarifications remain in force.
- **Next bounded phase: PH07C3C_FUNCTIONAL_LAYOUT_AUTHORITY_REVIEW_SCH107.** Review the complete SCH107 rumble filter functional block (inventory expectation 42 components, 91 named terminals, eight associated TP anchors; authenticate actual scope, inherited edges and external/shared context). Establish actual source/native topology, switching and branch-local DR-039, component evidence, tolerance, loading, return, coupling, parasitics and upstream BBM bias. Separate source facts, engineering judgement, existing numerical authority and proposed verification obligations. Proposal only; obtain independent review and separate user acceptance before another governed checkpoint. Preserve current rail authority, shared-control NKK/C&K discrepancy, all prior standards and holds. No repeated placement search, candidate generation, routing, inventory reconstruction or relaxation.
- Retain original inventory and eight witnesses, cases 0/111, 1/114, 8/327, 9/330, 16/579, 17/582, 24/813, 25/816. Retain >=3.5 mm any TP and >=5.976524910 mm L/R; case 1 provisional preference, case 8 alternative, no selection. TP503/C5093 projected gap ~0.1983 mm remains OPEN. Preserve all 170 edges, 42 anchors, 28 service masks, 8 supports, 4 TE columns, seven controls, H802 and all physical, mechanical, connectivity, DRC, probe, service, assembly and release obligations. Production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B; isolated rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. All four release permissions false. No develop merge, final routing, layout/BOM freeze, manufacturing or production promotion. Standard ChatGPT; consolidated fail-closed user-run scripts, isolated staging and verified publication; final lean design-pack and clean-room reproducibility obligations retained.

## HISTORICAL — S35B-R02 PH07C3C accepted SCH105 functional authority checkpoint (10 December 2026)

**Classification:** FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN; NOT FOR FABRICATION. User accepted SCH105 R2 functional authority on 10 December 2026. Overall placement acceptance OPEN. Functional characterisation only; not PASS_FOR_LAYOUT.

- Pre-transaction HEAD b377dedb4107e12ad8d6860b67787f5df67605e1, parent 8435f118563ec547eeafe59ecb314694f4933494, state blob d702191cf33488cd8e8d4673d69d0ccf7639b874. Independently authenticated exact-HEAD CI run 48495842934/job 148977794938, 847 passed in 50.46s. Local checkpoint regression 847 passed in 67.92s (0:01:07). Checkpoint evidence S35B_R02_PH07C3C_SCH105_FUNCTIONAL_AUTHORITY_CHECKPOINT_20261210T162258629371Z. Independently authenticate resulting commit, parent, working-state and standard blobs, archive and exact-HEAD CI before next substantive transaction. Prior Node.js CI warning deferred; no workflow edit.
- Accepted proposal S35B_R02_PH07C3C_SCH105_AUTHORITY_REVIEW_PROPOSED_20261210T132642740135Z; manifest SHA-256 8FE5813AB1E8CB6A8C73D8CB725EA65A1BADB655BCBDDA34D77CFA7314C8305C; executed R2 worker SHA-256 35AC302346C21415F44939C2B6059167A90A8C58334DB19214A13B3A3DF930E4. Independent chat verified 13 payload hashes, 92 source-record identities and exact prior standard prefix. R1 truncated inventory signature failed closed; R2 corrected provenance and passed production replay. Checkpoint authenticates 108 raw payloads across nine archives and replays six record sets, 59 nested terminal records, 64 ideal resistor corners, 162 ordered transition brackets, supplementary requirements and original witnesses. No inventory reconstruction, placement search or candidate generation.
- SCH105 accepted: 17 components, 46 named terminals (42 common, three intentional NC, one source-only), 12 inherited edges, six associated anchors, 11 external interfaces, 24 shared-context components, 59 nested terminal records, 11 supplementary requirements. Terminal A/B/D 24/21/1; edge A/B 6/6. Cumulative 161/286 components and 418/672 terminals. All source facts and inherited limits retained. No new binding limits or waivers.
- Cumulative standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_SCH105_Rev_A0.md; canonical SHA-256 4A05DCB9F7FABE1304AA2F27A14E231B009BD49790C263A40AEBBEE90B4863D9. Previous cumulative standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_Rev_A0.md, blob 0483cdbb810983e93b0ad2517d3ee4aedd6e0d75, SHA-256 9981FDDD3182A9C1AF2485948C8BB4532A8E996C532BAA438076506A01BF69FC, and all earlier standards remain unchanged. Exact accepted prefix and original SCH105 increment preserved; governing notice promotes only functional requirements and open obligations. Preserve SCH104 clarifications, direct feedback and output isolation, contact/bias/BBM dynamics, mono weighting, isolation, actual component evidence, loading/headroom, upstream BBM bias and shared-control NKK/C&K BOM/hold reconciliation. No claim of compliance; all physical/native/system qualifications remain OPEN.
- **Next bounded phase: PH07C3C_FUNCTIONAL_LAYOUT_AUTHORITY_REVIEW_SCH106.** Establish SCH106 actual circuit and interface topology, source/native terminal identity, component functions and sensitivity, inherited edges and associated TP anchors, shared context, applicable component evidence, tolerances, loading, return and parasitic mechanisms. Separate source facts and engineering judgement; sensitivity is not numerical authority. Propose only; separate user acceptance before cumulative standard extension. Continue remaining blocks, shared/mechanical/PSU requirements. No repeated placement search, candidate generation, routing, inventory reconstruction or relaxation.
- Retain original registers and eight witnesses, cases 0/111, 1/114, 8/327, 9/330, 16/579, 17/582, 24/813, 25/816. Retain >=3.5 mm any TP and >=5.976524910 mm L/R; case 1 provisional preference, case 8 alternative, no selection. TP503/C5093 projected gap ~0.1983 mm remains open. Preserve all 170 edges, 42 anchors, 28 service masks, 8 supports, 4 TE columns, seven controls, H802 and all physical, mechanical, connectivity, DRC, probe, service, assembly and release obligations. Production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B; isolated rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. All four release permissions false. No develop merge, final routing, layout/BOM freeze, manufacturing or production promotion. Standard ChatGPT; consolidated fail-closed user-run scripts, isolated staging and verified publication; final lean design-pack and clean-room reproducibility obligations retained.

## HISTORICAL — S35B-R02 PH07C3C accepted SCH104 functional authority checkpoint (10 December 2026)

**Classification:** FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN; NOT FOR FABRICATION. User accepted SCH104 functional dispositions and three clarifications on 10 December 2026. Overall placement acceptance OPEN. Functional characterisation only; not PASS_FOR_LAYOUT.

- Pre-transaction HEAD 8435f118563ec547eeafe59ecb314694f4933494, parent d13eeada63bb614e2166b60836e7a4b72aac4bb6, state blob 5c8d92b2a6d33b2be3f4cd8969ae7d7fd6202f45. Independently authenticated exact-HEAD CI run 48398855264/job 148642665592, 847 passed in 39.22s. Local checkpoint regression 847 passed in 75.46s (0:01:15). Checkpoint evidence S35B_R02_PH07C3C_SCH104_FUNCTIONAL_AUTHORITY_CHECKPOINT_20261210T072613289255Z. Independently authenticate resulting commit, parent, working-state and standard blobs, archive and exact-HEAD CI before next substantive transaction.
- Accepted proposal S35B_R02_PH07C3C_SCH104_AUTHORITY_REVIEW_PROPOSED_20261209T205629206185Z; manifest SHA-256 888B01FD39E1C1AD5B25924A1B6001F32B13744D19F2BD0E077BD8F11B1B1437; executed proposal worker SHA-256 E6E6FD00640217255D6093AE551EA84DF0EF89A4E8AC75FE49197855CA62E7CF. Independent chat verification authenticated 13 payloads, 93 source-record identities and 71 nested terminal records; independent ideal nodal recalculation reproduced all 256 corners. Checkpoint authenticates 89 raw payloads across seven archives and replays original records, witnesses and analysis; no inventory reconstruction, placement search or candidate generation.
- SCH104 accepted: 13 components, 28 common named terminals, 10 inherited edges, eight associated anchors, 18 external interfaces, 16 shared-context components, 11 supplementary requirements. Terminal A/B 14/14; edge A/B 6/4. Cumulative 144/286 components and 372/672 terminals. All source facts and inherited limits retained. No new binding limits or waivers.
- Cumulative standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_SCH104_Rev_A0.md; canonical SHA-256 9981FDDD3182A9C1AF2485948C8BB4532A8E996C532BAA438076506A01BF69FC. Previous cumulative standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_Rev_A0.md, blob bf4db34b7fa0f11ac27db5c559c00cf8344f260a, SHA-256 818CD88D1CAC25FBE9257631B28DF2AD1A084E0825F4282CCBB645552AA3EF51, and standalone SCH101 remain unchanged. Exact accepted prefix and original SCH104 increment preserved; governing notice records unity-gain bandwidth vs high-gain GBW, residual mono mismatch budget and switch contact voltage qualification. Finite amplifier, contact/return/PDN, actual part data, allocated budgets, switching, stability, operating envelope and all physical/native/system qualification remain OPEN. Retain unresolved upstream BBM bias and shared-control BOM/hold reconciliation.
- **Next bounded phase: PH07C3C_FUNCTIONAL_LAYOUT_AUTHORITY_REVIEW_SCH105.** Establish SCH105 actual topology, mode matrix and buffer functions, switch detent and interface authority, named and native terminal roles, inherited edges and associated anchors, context, actual component evidence, tolerances, loading, switching, isolation, return and parasitic mechanisms. Separate source facts and engineering judgement; sensitivity is not numerical authority. Extend cumulative standard only through proposed records and separate user acceptance. Continue remaining blocks, anchors and shared/mechanical/PSU requirements. No repeated placement search, candidate generation, routing, inventory reconstruction or relaxation.
- Retain original registers and eight witnesses, cases 0/111, 1/114, 8/327, 9/330, 16/579, 17/582, 24/813, 25/816. Retain >=3.5 mm any TP and >=5.976524910 mm L/R; case 1 provisional preference, case 8 alternative, no selection. TP503/C5093 projected gap ~0.1983 mm remains open. Preserve all 170 edges, 42 anchors, 28 service masks, 8 supports, 4 TE columns, seven controls, H802 and all physical, mechanical, connectivity, DRC, probe, service, assembly and release obligations. Production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B; isolated rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. All four release permissions false. No develop merge, final routing, layout/BOM freeze, manufacturing or production promotion. Standard ChatGPT; consolidated fail-closed user-run scripts, isolated staging and verified publication; final lean design-pack and clean-room reproducibility obligations retained.

## HISTORICAL — S35B-R02 PH07C3C accepted SCH103 functional authority checkpoint (9 December 2026)

**Classification:** FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN; NOT FOR FABRICATION. User accepted SCH103 functional engineering dispositions on 9 December 2026. Overall placement acceptance OPEN. Functional characterisation only; not PASS_FOR_LAYOUT; no new quantitative placement authority.

- Pre-transaction HEAD d13eeada63bb614e2166b60836e7a4b72aac4bb6, parent 95c35c717c8acaff52819bfd0e59f2b964af892e, state blob a31bc80cf60568da557c84eb650deaca4396632a. Independently authenticated exact-HEAD CI run 48370834620/job 148542308201, 847 passed in 43.56s. Local checkpoint regression 847 passed in 51.02s. Checkpoint evidence S35B_R02_PH07C3C_SCH103_FUNCTIONAL_AUTHORITY_CHECKPOINT_20261209T203114307502Z. Independently authenticate new HEAD, parent, state blob, standard blob and exact-HEAD CI before the next substantive engineering transaction.
- Accepted SCH103 proposal S35B_R02_PH07C3C_SCH103_AUTHORITY_REVIEW_PROPOSED_20261209T200032714142Z; manifest SHA-256 D5337810A8B39473C1E7844D9447EBE8B0EEDDC3B3047B31B393EE1DAF5E4080; executed R2 worker SHA-256 6C087A56D931F43E0CF3BC28275E8F1695634597B6FC2C68F946C4E10B5B4FEB. R1 stopped on list-versus-dictionary witness schema; R2 validates eight exact case/assignment identities, 170/42 coverage and 25 negative witness controls. Independent chat review authenticated all 13 payloads (two extracted Unicode artefacts reversed to exact hashes), complete source-record identities and limits and 375 ideal frequency samples across all 25 states. Checkpoint re-authenticates 70 raw payloads across the five archives and replays the existing review records/analytical model, not inventory reconstruction or placement search. Prior SCH101 checkpoint S35B_R02_PH07C3C_SCH101_FUNCTIONAL_AUTHORITY_CHECKPOINT_20261209T180839018598Z, manifest SHA-256 4B39A64C7A5E59C93B1D3140C1FA41EF96FF662D7F4A615C236D78A6454A0522; original inventory S35B_R02_PH07C3C_FUNCTIONAL_LAYOUT_INVENTORY_20261209T165811477183Z, manifest SHA-256 276057559E656651E182C256275229D9B57AD04700753B031A1F4076A316B798; prior SCH101 review and inventory checkpoint preserved.
- SCH103: 80 components (76 physical, four source-only), 174 named terminals (168 common, two intentional NC, four source-only), 16 no-net unnumbered mechanical pads, 16 inherited edges, 10 associated TP anchors, 14 direct external terminal interfaces and six shared control components, 11 supplementary requirements. Terminal A/B/C/D 102/68/0/4; edge A/B/C/D 12/4/0/0. Four D named terminals are logical only, intentional NC throws class B. All original records, limits and witnesses preserved. Cumulative reviewed 131/286 components, 344/672 named terminals. No new binding limits, no waivers, no automatic relaxation.
- Cumulative developing standard: docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_SCH103_Rev_A0.md; canonical Git SHA-256 818CD88D1CAC25FBE9257631B28DF2AD1A084E0825F4282CCBB645552AA3EF51. Accepted standalone SCH101 standard docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_Rev_A0.md remains unchanged, SHA-256 B2E9400B22B536F11F90AD38512CC826A0A1CB6972FF80D601753B06FB4968B0; exact SCH101 prefix and exact SCH103 proposed increment preserved with a governing acceptance notice. Retain SCH101 clarifications. SCH103 finite fixed feedback during BBM, LF/HF timing/return and contact/loop integrity, 25 independent EQ states per channel (625 stereo pairs; 10,000 shared control contexts before gain/personality/source recognised, not claimed simulated). Exact MPN and dielectric, NKK suffix/contact switching and parasitics, supply extrema/return-loop extraction, allocated error budgets, finite amplifier, overload/stability and integrated/native qualification remain open. All supplementary requirements are functional review dispositions, not new numerical authority.
- **Next bounded phase: PH07C3C_FUNCTIONAL_LAYOUT_AUTHORITY_REVIEW_SCH104.** Review 13 SCH104 components, 28 associated named terminals, 10 connected inherited edges and 8 associated TP anchors, relevant cross-block interfaces and shared controls. Establish actual topology, device/part authority, operating conditions, parasitic mechanisms, return paths, coupling and verification; separate sensitivity and authority, retain existing numerical limits until explicit justified approval. Extend cumulative standard and traceable separate proposed records. Then progress through remaining blocks, all anchors and shared/mechanical/PSU requirements. No repeated placement grids, candidate generation, routing, inventory reconstruction or constraint relaxation.
- Retain all original registers and eight witnesses, SHA-256 5FAF9AABD84C2A271EB981C1300CB8DF89ED8E3AD14F353A116F993846FE1657; cases 0/111, 1/114, 8/327, 9/330, 16/579, 17/582, 24/813, 25/816. Retain >=3.5 mm any TP and >=5.976524910 mm L/R; case 1 provisional preference, case 8 alternative, no selection. TP503/C5093 nominal projected gap ~0.1983 mm remains open. Preserve all 170 edges, 42 anchors, 28 service masks, 8 supports, 4 TE columns, seven controls, H802 and all existing physical, mechanical, electrical, connectivity, DRC, probe, service, assembly and release obligations. Production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B; isolated rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. All four release permissions false. No develop merge, final routing, layout or BOM freeze, manufacture or production promotion. Standard ChatGPT; consolidated fail-closed user-run scripts, isolated staging, verified publication; final lean design-pack and clean-room reproducibility obligations retained.

## HISTORICAL — S35B-R02 PH07C3C accepted SCH101 functional authority checkpoint (9 December 2026)

**Classification:** FUNCTIONAL_REVIEW_ACCEPTED_NUMERICAL_AUTHORITY_OPEN; NOT FOR FABRICATION. Overall placement acceptance OPEN. User accepted the engineering dispositions on 9 December 2026. Functional characterisation accepted; not PASS_FOR_LAYOUT; quantitative authority and qualification remain open.

- Pre-transaction HEAD 95c35c717c8acaff52819bfd0e59f2b964af892e, parent 2da6e7836fa3bf3023da8f280b3e518b65486df4, working-state blob e2e2a16055b14fe166d4a5c27f1dcc06e6bb36b9. Independently authenticated exact-HEAD CI run 48360284027/job 148504659864, 847 passed in 29.38s. Local checkpoint regression 847 passed in 153.78s (0:02:33). Evidence S35B_R02_PH07C3C_SCH101_FUNCTIONAL_AUTHORITY_CHECKPOINT_20261209T180839018598Z. Independently authenticate resulting commit, parent, state blob, standard blob and exact-HEAD CI before next substantive transaction.
- Accepted separate SCH101 proposed review archive S35B_R02_PH07C3C_SCH101_AUTHORITY_REVIEW_PROPOSED_20261209T173830778243Z, manifest SHA-256 269726D43FCCBDD1E2F9AAF2DCC57E4F6F311D82C83F0ECFA38131ADE5DD4F96, executed worker SHA-256 47C5B22F3EF53EF0F0FD172C0E20A6502521342E8611BD518D488887833DB488. Independent chat authentication of all eleven payload hashes and source record bijections, and local checkpoint raw authentication of review, inventory and predecessor checkpoint payloads. Original inventory archive S35B_R02_PH07C3C_FUNCTIONAL_LAYOUT_INVENTORY_20261209T165811477183Z, manifest SHA-256 276057559E656651E182C256275229D9B57AD04700753B031A1F4076A316B798; preceding checkpoint S35B_R02_PH07C3C_FUNCTIONAL_INVENTORY_CHECKPOINT_20261209T171851187645Z, manifest SHA-256 CBD0C9F56D0666091611D0512E449F5EC19F93E35EE18D46FE69DF737BE23EE8. No inventory reconstruction, placement search, native export or candidate generation.
- Review coverage 51 source components (49 board, 2 panel), 170 named terminals (160 source endpoints, 10 native-only; 146 common, 8 intentional NC, 6 source-only), 8 unnumbered pads, 74 edges, 12 supplementary requirements. Terminal A/B/C/D 118/34/0/18; edge A/B/C/D 58/16/0/0. All source facts, inherited limits and eight archived per-edge witness measurements preserved. No new numerical limit, waiver or constraint relaxation.
- Developing standard: docs/knowledge/SHELLAC_PCB_LAYOUT_AND_PLACEMENT_DESIGN_STANDARD_SCH101_Rev_A0.md, staged content SHA-256 B2E9400B22B536F11F90AD38512CC826A0A1CB6972FF80D601753B06FB4968B0 (Git canonical LF). Accepted functional review only, original proposal reproduced with governing acceptance clarifications: 47.4k differential at internal nodes, approximately 47.6k at cartridge interface DC including series resistors; normalise absolute contact-gain derivatives by nominal leg gain for CMRR budget; Class B edges not pre-authorised for relaxation. Retain separate sensitivity and authority dimensions. All performance-derived limits require approved error budget, physical translation and verification. Source metadata stale 4x annotation does not override actual resistor topology. RUN09/10/13/14, loop stability, source/cable/common-mode, connector and physical layer qualification remain open.
- **Next bounded phase: PH07C3C_FUNCTIONAL_LAYOUT_AUTHORITY_REVIEW_SCH103.** Review 80 SCH103 source components, all relevant source/native terminals, inherited edges and cross-block interfaces using authenticated registers and actual topology, controlled specifications, manufacturer sources and parasitic mechanisms. Extend proposed standard and separate traceable component/terminal/edge records. Preserve existing constraints until explicitly approved quantitative review. Continue other blocks, 42 anchors, physical/mechanical/shared requirements and external PSU separately. No new placement trials, routing or automatic relaxation.
- All three original registers and retained witnesses unchanged, witness SHA-256 5FAF9AABD84C2A271EB981C1300CB8DF89ED8E3AD14F353A116F993846FE1657; cases 0/111, 1/114, 8/327, 9/330, 16/579, 17/582, 24/813, 25/816. Retain >=3.5 mm any TP and >=5.976524910 mm L/R. Case 1 provisional preference, case 8 alternative, no selection. TP503/C5093 nominal projected gap ~0.1983 mm remains open. Preserve all 170 electrical edges, 42 TP anchors, 28 service masks, 8 supports, 4 TE columns, seven controls, H802 and full physical, mechanical, connectivity and release obligations from preceding history. Production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B; isolated rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. All four release permissions false. No develop merge, routing, layout/BOM freeze, manufacture or production promotion. Standard ChatGPT, consolidated fail-closed user-run scripts, isolated staging and verified publication; final lean design-pack and clean-room reproducibility obligations retained.

## HISTORICAL — S35B-R02 PH07C3C functional layout inventory checkpoint (9 December 2026)

**Classification:** INVENTORY_ONLY_NOT_FOR_FABRICATION. Inventory accepted for functional review, not functional engineering closure. Overall placement acceptance OPEN; no placement selected or new binding limit approved.

- Pre-transaction HEAD 2da6e7836fa3bf3023da8f280b3e518b65486df4, parent f3665d13283f4ae08dd1e63b0c091001b98e7e5e, state blob b529deade10d8e74b2d72b09d44171ee3da8bc74; independently authenticated exact-HEAD CI run 48321917761/job 148366463647, 847 passed in 34.09s. Local checkpoint regression 847 passed in 52.02s. Evidence S35B_R02_PH07C3C_FUNCTIONAL_INVENTORY_CHECKPOINT_20261209T171851187645Z. Independently authenticate new HEAD, parent, state blob and remote CI before next substantive transaction.
- Accepted read-only inventory archive S35B_R02_PH07C3C_FUNCTIONAL_LAYOUT_INVENTORY_20261209T165811477183Z, manifest SHA-256 276057559E656651E182C256275229D9B57AD04700753B031A1F4076A316B798, V2 worker SHA-256 6A7D4F27889AD8B8C1FF5EBBC705A51F2F1083A001D80E9F599CA1BF30F815C9. V1 stopped on tuple-versus-scalar TP record schema; V2 corrected parsing and independently rechecked 6888 general and 2312 L/R pairs. No thresholds changed. Raw archived source/candidate and fresh native XML independently rechecked; 621 common endpoints incl. 14 intentional NC, 37 source-only, 14 PCB-only named, zero splits/merges/issues. Source signature 174318D28E95FC01D7D79CF04E1E4D30002348207900C1E4FBC6E57EB6B60544. Logical parity only, not physical clearance/shorts closure. Original failed scratch evidence retained.
- Reconciled 282 schematic components and 4 PCB-only mechanical references (286 total); 658 source endpoints, 672 named terminal records, 665 physical pad occurrences incl. 30 unnumbered. SCH101/103/104/105/106/107/108/109 component counts 51/80/13/17/22/42/44/13. Source-only and PCB-only identities, all declared pins and physical pad multiplicities retained. External PSU internal inventory remains separate. Source-derived function fields retained verbatim as evidence, not independently accepted engineering judgements.
- Three baseline registers in archive: component_functional_register.json SHA-256 F52424879B6343EC5EBFB95D8CFD3B17930D6F6C890964F7E42029B66402984F; terminal_sensitivity_register.json SHA-256 EB5C784213CA307EADE4A3036B92C211BD743EF7E9BAF231B3E0F4D532E64279; placement_constraint_register.json SHA-256 68C7531B67382822858D625DB2EDC74245D379297BB724DCB0351E332AE3BAB6. 170 edges and 42 anchors have exact inherited identities, nets, limits and eight archived measurements. All functional judgements and new numerical limits unresolved; retain all existing conservative constraints pending review. Checkpoint re-authenticates all 34 raw payloads and reconstructs register records from existing native evidence (no repeated native export or placement search).
- Retained witnesses byte-identical to selective archive, SHA-256 5FAF9AABD84C2A271EB981C1300CB8DF89ED8E3AD14F353A116F993846FE1657, cases 0/111, 1/114, 8/327, 9/330, 16/579, 17/582, 24/813, 25/816. Retain >=3.5 mm any TP and >=5.976524910 mm L/R. Case 1 provisional preference, case 8 alternative; no final ranking. TP503/C5093 nominal projected gap ~0.1983 mm remains open. No marking waiver, new candidate, native DRC/probe or search in this checkpoint.
- **Next bounded phase: PH07C3C_FUNCTIONAL_LAYOUT_AUTHORITY_REVIEW_SCH101.** Review all 51 SCH101 source components, every relevant terminal (160 source endpoints plus native-only), all 74 inherited SCH101 edges and relevant cross-block interfaces. Establish actual functions/topology and device identity from controlled source, manufacturer data, approved operating conditions and parasitic mechanisms. Separate source facts from derived judgements, sensitivity A/B/C/D from constraint authority (mandatory/performance-derived/optimisation/preference), and inherited geometry from new justified numerical limits. Record impedance, voltage/current/frequency, return paths, coupling and uncertainties. Review candidate requirements and verification before approval; unknowns retain existing limits. Then progress systematically through all remaining blocks and 42 anchors, shared/physical/mechanical requirements and separate PSU interfaces, into proposed Shellac PCB Layout and Placement Design Standard. No new placement trials until reviewed authority is accepted. Preserve all three original registers; proposed review records are separate versioned evidence.
- Preserve preceding full history and user-approved methodology, all existing protected SCH101/HF/feedback/bias/isolation/mono/TP/28 service-mask constraints and all physical/connectivity/release gates. Production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B; isolated rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. Eight supports, four TE columns, seven controls, H802; all tolerance/profile/seating/harness/H901/assembly/RUN/BOM/procurement/independent assurance and 42 native probe/DRC zero new identities/zero shorts/registered solids/service/byte-reversibility/fresh logical/full regression/integrated visual and routing feasibility obligations unchanged. All four release permissions false. No develop merge, final routing, layout or BOM freeze, manufacturing release or production promotion. Standard ChatGPT, consolidated fail-closed user-run scripts, isolated staging, verified publication; final lean design-pack and clean-room reproducibility obligations retained.

## HISTORICAL — S35B-R02 PH07C3C selective placement evidence and functional layout method (9 December 2026)

**Classification:** eight complete marking-conditional projected placement witnesses retained as diagnostic evidence, NOT FOR FABRICATION. Overall placement acceptance OPEN. candidate_07 remains isolated rollback reference, not production authority. No new electrical limits or marking waiver approved by this checkpoint.

- Pre-transaction HEAD f3665d13283f4ae08dd1e63b0c091001b98e7e5e, parent 9d7e3df2fb2934b293f3fe608c0fdea57e031608, working-state blob d3055bbd41390218fd36d4f47ffae6195e6659ac. Exact-HEAD CI 48270929152/job 148188311036 independently verified 847 passed in 39.91s. Documentation checkpoint regression 847 passed in 74.65s (0:01:14). Evidence S35B_R02_PH07C3C_SELECTIVE_FUNCTIONAL_CHECKPOINT_20261209T141454731240Z. Independently authenticate resulting HEAD, parent, blob and remote CI before next substantive transaction.
- Selective archive S35B_R02_PH07C3C_SCH104_SELECTIVE_PLACEMENT_CORRECTION_20261209T101302696160Z_PUBLISHED_101405909179Z; manifest SHA-256 D4A4C2D81BAB439DE0680F58167B7BF1AB4242846AE0F357B7800FC9EF3AC97A; worker SHA-256 B1D119AF55E091D4EFBAE50638C33A48C54ED6E71FE8755EE4405446B852BA47. Manifest and ten noncompressed payload hashes independently verified in chat; two compressed payloads authenticated locally at this checkpoint. Replay original and changed matrix identities, pair statistics, solver proofs, blockers and complete-witness geometry without repeating placement search. Exact approved delta (-1,+1.5) mm to R4001/TP4002/TP501 only. 22,417 affected and 6,139,058 unchanged pair occurrences, 1,059 unique changed domain relations, 1,092 including fixed/pinned, 256 fixed pair occurrences. Eight marking-conditional witnesses, 24 arc wipeouts, 72 DFS nodes, no caps. First wipeouts: 12 R4001/R4501, eight TP4001/TP4501, four TP4502/TP4501. Preserve all eight full tuples and historical rejected alternatives; do not pursue the 24 rejected cases absent a specific engineering rationale.
- Witness case indices / assignments: 0/111, 1/114, 8/327, 9/330, 16/579, 17/582, 24/813, 25/816. Each retains 42 named TP anchors, 170 named electrical edges, 861 centre pairings and TP505/R521 and TP506/R4502 horizontal +3.5 mm centre offsets with 2.5875 mm anchor distance. Case 1 provisional preference on TP separation (3.678532316 mm minimum any, 6.923539557 mm L/R, 27 marking owner records); case 8 alternative (3.526279909 mm any, 7.404063496 mm L/R, 23 marking records). No final ranking/selection; review under revised functional method. TP503/C5093 nominal probe/body projected gap ~0.1983 mm across eight witnesses is an open native/tolerance concern, not a measured installed clearance. Marking counts are owner diagnostics, not actual glyph collisions. No native DRC/probe, fresh netlist or new PCB candidate in the selective trial.
- **User-approved change of methodology (9 December):** derive placement constraints from actual circuit purpose and terminal-specific electrical sensitivity rather than treating all historical reference distances as immutable physical requirements. Establish permanent traceable Shellac PCB Layout and Placement Design Standard after evidence-led review. Distinguish (1) mandatory topology, mechanical fit/service and fabrication constraints; (2) performance-derived electrical constraints justified by device guidance/calculation/simulation; (3) optimisation objectives including locality/routability; (4) preferences such as regular pitch, visual symmetry and marking alignment. All mandatory physical, topology and release gates remain in force. No current gate silently relaxed, no new numerical limit presumed from historical geometry, no trade-off accepted without explicit engineering rationale and approval. Mandatory mechanical/manufacturing/electrical gates are conjunctive, not tradeable scoring terms.
- **Next bounded phase:** inventory every electrical component from authoritative schematic/generator and actual source netlist, by exact reference and functional block; account separately for PCB-only mechanical items, unused/no-connect pins, shared functions and multiple-role components. Reconcile source/native identities including intentional exclusions. For each component record value/part, function(s), connected nets and pin identities, signal/current/frequency and node impedance or explicit unknown, sensitive terminals, appropriate placement anchor(s), relevant parasitic mechanism, placement objective, candidate quantified requirement and provenance, verification method and review status. Distinguish HF decoupling versus bulk reservoir, feedback/summing nodes versus low-impedance interstage paths, RF entry/return, loading and personality, active versus passive filters, output isolation/sense/clamp and supply/control/test nodes. No classification inferred solely from C/R/U prefix or component value. For each of the 170 existing named edges and 42 TP anchors preserve identity/current limit, classify A electrically critical, B performance sensitive, C locality objective, D placement tolerant; category is per connection, may differ by terminal. Each proposed keep/tighten/relax/reclassify decision needs topology-derived function, mechanism, evidence/uncertainty, rationale and verification; unknowns remain unresolved with existing conservative limits retained. Do not use class labels alone to set numeric limits. Include supply/return loop and field-coupling constraints not captured by Euclidean edge lengths. Audit actual device/part datasheets and application guidance, calculated sensitivity, DFM and stackup/return-path design before proposing new binding limits. Capture both source-derived facts and engineering judgements distinctly. Produce machine-readable component/terminal/edge ledger and readable proposed standard; verify inventory and edge/anchor coverage, review block by block with user. Review eight witnesses against approved revised criteria only after this authority is accepted. Preserve candidate options and no new placement lattice. Do not create PCB candidates, undertake marking changes or routing before the applicable reviewed gates.
- Retain all historical evidence, production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B and rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. Until reviewed, retain 42 anchors, 170 named edges, TP any >=3.5 mm and L/R >=5.976524910 mm, 28 service masks, protected SCH101, HF bypass, unity feedback, R510/R520 bias, R511/R521 isolation, SW501 tethers, shared anchors and distinct mono legs. Native DRC zero added identities/zero shorts, 42 native probes, registered solids/service, exact byte reversibility, fresh candidate-bound logical guard, full regression, integrated graphical and routing feasibility review required. Retain eight supports, four TE columns, seven controls, H802, exact physical/tolerance/profile/seating/harness/H901/assembly/RUN/BOM/procurement/independent assurance gates. All four release permissions false. Standard ChatGPT only, consolidated fail-closed scripts, isolated staging, verified evidence publication. No develop merge, layout/routing freeze, BOM freeze, manufacturing or production promotion.

**ONE next substantive engineering transaction:** PH07C3C_FUNCTIONAL_LAYOUT_AUTHORITY_REVIEW. Begin with verified source inventory and component/terminal role mapping across all blocks; no changes to binding design criteria until user reviews the derived proposal. Preserve historical checkpoints and complete final lean design-pack/clean-room reproducibility obligations.

---

## HISTORICAL — S35B-R02 PH07C3C joint compatibility rejection and selective correction review (8 December 2026)

**Classification:** deterministic retained-domain joint screen exhausted; no compatible tuple. Accepted as diagnostic evidence only, NOT FOR FABRICATION. Overall placement acceptance OPEN. candidate_07 remains isolated rollback reference, not production authority.

- Pre-transaction HEAD 9d7e3df2fb2934b293f3fe608c0fdea57e031608, parent f0a512d315db938f391d1bab1a3cb0a4f023aa3e, working-state blob a2f44c170c97a05071eff27771d95aa438352dc6. Exact-HEAD remote CI 48089614254/job 147559343590 independently verified in chat, 847 passed in 45.95s. Documentation checkpoint local regression 847 passed in 77.65s (0:01:17). Publication evidence S35B_R02_PH07C3C_ALIGNED_TP_JOINT_COMPATIBILITY_CHECKPOINT_20261209T092532965096Z. Independently verify resulting HEAD, parent, blob and remote CI before next substantive transaction.
- Joint archive S35B_R02_PH07C3C_ALIGNED_TP_JOINT_COMPATIBILITY_20261208T200444778370Z_PUBLISHED_200709095794Z; manifest SHA-256 505353F0E65212330A383F9161EE17FBC23F00864BBB2B7CB7157C855728F5E0; worker SHA-256 3859CDE37461CF8A5770B741E28DE8AE84857654FCEBBAB8D610B7A5EEEBE3FA. Manifest and ten accessible payload hashes independently verified in chat; remaining three payloads verified locally at this checkpoint, original compressed bytes preserved. Replay exact archived relation identities, 6,161,475 pair-option occurrences, 22,943 unique relative relations and deterministic search proofs; no new placement or geometry lattice. All 32 options / 28 assignments / 11 retained domains exhausted by arc wipeout, zero DFS nodes, no caps, zero tuples. Retain 540 rejected option relations and 660 earlier local-empty assignments. Strict pinned cause union bit 2, no marking waiver.
- All 32 first wipeouts SCH104_R_ISOLATION against singleton SCH104_L_ISOLATION. Exactly 96 blocked pair occurrences (3 per case), bit union 3, sole hard owner R4001/R4501 PRIMARY_PROJECTION; separate same-owner REFERENCE_ENVELOPE. Six centre-relative vectors R4001 minus R4501: (2,1), (0,1), (1,1) mm each 20 occurrences; (3,-1), (1,-1), (2,-1) mm each 12. Nominal body positive overlap 52, contact 32, separated 12; all projected envelopes overlap. Four cases (indices 7,15,23,31; assignments 188,422,674,890) also have zero SCH104_R_ISOLATION/TP4001 compatible pairs. This is finite projected-domain infeasibility only, not general physical impossibility.
- Collaborative graphical review: user approved deliberate selective repositioning rather than native discrimination of already-overlapping options or another expansive search. Case 0: R4001 (172,129) to (171,130.5), TP4002 (176.9125,125.5) to (175.9125,127), TP501 (180.9125,123) to (179.9125,124.5) mm. Exactly these three refs comprise SCH104_L_ISOLATION. Approved trial delta (-1,+1.5) mm (KiCad Y positive down), applied to its existing singleton offset separately in each of the 32 exact cases; no other group offsets changed. Representative partial geometry: 0.6 mm primary-envelope Y gap and 1.3 mm nominal body Y gap; R4001.1 to U401.1 and .2 distances 11.32035473163275 and 10.533500427208423 mm vs limits 11.597863219145154 and 11.568259646550123 mm; TP4002 and TP501 anchor distances unchanged 5.315072906367325 and 10 mm. Nearest affected TP separation 3.849695604849814 mm and affected L/R 7.404063495810931 mm in 38-TP partial panel only. Four reference-envelope diagnostics, no marking waiver; not integrated acceptance.
- **Next bounded method:** PH07C3C_SCH104_SELECTIVE_PLACEMENT_CORRECTION. Use exact 32 retained domains and previous matrices, with only SCH104_L_ISOLATION singleton translated (-1,+1.5) mm in each case. Reuse unchanged pair relations; regenerate only affected cross-group relations and local board/service gates (including moved resistor and both TP probes). Recheck against every pinned/fixed group, filter all retained domains against corrected singleton and run deterministic AC-3/MRV existence solver with explicit exhaustion/caps. Preserve original offset identities and prior ledgers; no new offsets for other groups, no expanded search. Check all 42 anchors, 170 named edges, 861 TP centre pairs, aligned TP505/R521 and TP506/R4502 (+3.5,0) mm and 2.5875 mm anchor distances on each complete witness. Separate hard/marking attribution and supported planar diagnostics. Produce representative partial or complete scaled graphical review; no native candidate until user review. No relaxation of named edges, outline/service, anchor, probe, copper, courtyard or marking constraints. If no tuple, graphically identify remaining owners and propose deliberate local changes.
- Retain entire historical evidence, production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B, rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC, 42 anchors, 170 named edges, any TP >=3.5 mm, L/R >=5.976524910 mm, HF bypass, direct unity feedback, R510/R520 bias, R511/R521 isolation, SW501 tethers, shared R4001.2/R4501.2 anchors, distinct mono legs and C5094 negative-rail locality. Preserve PH07C3A/B geometry, native DRC zero added identities/zero shorts, all 42 native probes, registered solids/service, byte-reversible permitted changes, fresh candidate-bound logical guard, full regression and integrated visual review. Retain eight supports, four TE columns, seven controls, H802, all physical/tolerance/profile/seating/harness/H901/assembly/RUN/BOM/procurement/independent assurance gates. All four release permissions false. No develop merge, routing, layout freeze, BOM freeze, production promotion or fabrication. Standard ChatGPT, consolidated fail-closed scripts, isolated staging, hash-verified publication, disposable GUI copies, final lean design-pack and clean-room reproducibility obligations remain.

**ONE next substantive engineering transaction:** PH07C3C_SCH104_SELECTIVE_PLACEMENT_CORRECTION, fixed deliberate delta only, projected screening; PH07C3D integrated review only after qualification, then PH07D atomic successor authority trial, not production promotion.

---

## HISTORICAL — S35B-R02 PH07C3C aligned test-point placement review (8 December 2026)

**Classification:** completed deterministic projected screen accepted as evidence. 32 conditional options across 28 assignments have every remaining forward domain nonempty, no joint tuple or native qualification established. NOT FOR FABRICATION. Overall placement acceptance OPEN. candidate_07 is an isolated development rollback reference, not production authority.

- Pre-transaction HEAD f0a512d315db938f391d1bab1a3cb0a4f023aa3e, parent 270e6996db74421b6ecb0d4bb0d128f9da1d0d9e, working-state blob 90b87ea9a8e257a9cd93afdf2f37fae59efa101c. Exact-HEAD remote CI 48069984723/job 147489935470 independently verified 847 passed in 39.96s. Documentation checkpoint local regression 847 passed in 73.96s (0:01:13). Publication evidence S35B_R02_PH07C3C_RIGHT_BRANCH_TP_ALIGNED_CHECKPOINT_20261208T150531285859Z. Independently verify resulting HEAD, parent, blob and remote CI before next substantive transaction.
- Aligned archive S35B_R02_PH07C3C_RIGHT_BRANCH_TP_ALIGNED_20261208T143328685892Z_PUBLISHED_143401862984Z; manifest SHA-256 8B66B814E6A0D3F9E31191999181AF248DDDBBC44BAF7FECE01454040E4F0A4A; worker SHA-256 330B420B0F960882C1EACE03BD9D596F0804AAB948F96578022C0CE0CA13D058. Manifest and five payload hashes and 7669 relation IDs/cause unions independently verified in chat. OPTION_SCREEN.jsonl (142818061 bytes) exceeded connector limit; checkpoint authenticates all six payloads locally, exact replay of the archived finite screen and full case ledger, no new lattice or joint search. Preserve 540 rejected option relations and 660 prior local-empty assignments.
- User-directed TP505 in-line at resistor-relative (+3.5,0) mm (KiCad Y positive down), additional (+3.5875,-3.5) mm from original rigid isolation translation; R521.2 ROOT__MODE_R anchor distance 2.5875 mm vs original 3.640054944640259 mm. Three TP506 positions relative to R4502: A_RETAIN (+1.5,+5.5), B_CLOSER (+1.5,+2.75), C_INLINE (+3.5,0) mm; additional offsets from rigid mono translation (0,+11), (0,+8.25), (+2,+5.5) mm respectively. R4502.2 ROOT__MONO_R_LEG anchor distances 5.5312888416715325, 2.8120555204334083, 2.5875 mm, nonregression. No resistor, bypass, bias or other component move beyond archived group offsets.
- 576 exact cases over 192 options / 72 assignments. A and B each 192 local/pinned hard-clear, zero forward survivors; SCH104_R_ISOLATION empty in all 192 each (TP506/R4501 projection and probe proxy), SCH104_L_ISOLATION empty in 180/184 respectively, overlapping. C: 72 fail 3.5 mm TP separation; remaining 120 locally and pinned hard-clear, 88 SCH104_L_ISOLATION domain empty, 32 have all forward domains nonempty across 28 assignments. No C right-isolation empty domain among pinned-clear cases. All configurations local/pinned strict-clear zero; marking conflicts remain. Owner counts in authenticated summary, non-native projection and exact supported shape diagnostics distinct. All 42 anchors and 170 named edges retained. No native DRC/probe, fresh netlist, PCB candidate, promotion or new placement search.
- **Next bounded method:** prefer C_INLINE unchanged. Read checkpoint REVIEW.json exact 32 survivor identities, fixed/pinned offsets and retained domain offsets. Reuse only these finite domains for complete pairwise/joint compatibility screening, including TP4001/TP4501, all remaining SCH104/SCH105 groups and bulk positions. Preserve exact group ownership and cause-bit semantics, check each pair against the original rollback baseline, distinguish strict and marking-only conditional tuples, prove all tested relations and search exhaustion or explicit cap/truncation (no infeasibility claim if capped). Do not rerun previous placement grid, expand offset domains, move C5091/R520 or change any gate without review. If a conditional joint tuple is found, record exact tuple(s), marking owners and engineering trade-offs; review graphically before any native candidate creation. If no tuple, identify the precise remaining obstruction and discuss graphically. No automatic marking waiver or authority.
- Retain entire historical evidence, production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B, rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC, all 42 anchors, 170 named edges, any TP >=3.5 mm, L/R >=5.976524910 mm, HF bypass, direct unity feedback, R510/R520 bias, R511/R521 isolation, SW501 tethers, shared R4001.2/R4501.2 anchors, distinct mono legs and C5094 negative-rail locality. Preserve PH07C3A/B geometry, native DRC zero added identities/zero shorts, all 42 native probes, registered solids/service, byte-reversible permitted changes, fresh candidate-bound logical guard, full regression and integrated visual review. Retain eight supports, four TE columns, seven controls, H802, all physical/tolerance/profile/seating/harness/H901/assembly/RUN/BOM/procurement/independent assurance gates. All four release permissions false. No develop merge, routing, layout freeze, BOM freeze, production promotion or fabrication. Standard ChatGPT, consolidated fail-closed scripts, isolated staging, hash-verified publication, disposable GUI copies, final lean design-pack and clean-room reproducibility obligations remain.

**ONE next substantive engineering transaction:** PH07C3C_ALIGNED_TP_JOINT_COMPATIBILITY, exact 32 surviving C_INLINE option domains, projected joint screening only. PH07C3D integrated visual/placement review only after qualification, then PH07D atomic successor authority trial, not production promotion.

---

## HISTORICAL — S35B-R02 PH07C3C right branch TP reflection review (8 December 2026)

**Classification:** completed deterministic projected diagnostic accepted as evidence; reflected pair locally hard-clear under the tested screen, no pinned or joint survivor. NOT FOR FABRICATION. Overall placement acceptance OPEN. candidate_07 remains isolated development rollback reference, not production authority. No global/continuous infeasibility established.

- Pre-transaction HEAD 270e6996db74421b6ecb0d4bb0d128f9da1d0d9e, parent 7a0c5e0b68e2ffe793db99a4329b93baab8156d8, working-state blob 2a19ae6ebbc871a795e0038facf79e952f6932ed. Exact-HEAD remote CI 48030265048/job 147353168224 independently verified 847 passed in 45.80s. Documentation checkpoint local regression 847 passed in 57.03s. Publication evidence S35B_R02_PH07C3C_RIGHT_BRANCH_TP_REFLECTION_CHECKPOINT_20261208T132412768484Z. Independently verify resulting HEAD, parent, blob and remote CI before next substantive transaction.
- Reflection archive S35B_R02_PH07C3C_RIGHT_BRANCH_TP_REFLECTION_20261208T130005464991Z_PUBLISHED_130024767995Z; manifest SHA-256 2832107ACC85B64E70D90322D23706991C477C3B81BA97DC6E0E595527A2B6DE; worker SHA-256 11DB29EF625EFCC1DB26AC96794ADCDDFA5E57ECF45A35B513254B5827005CCF. All six payload hashes independently matched in chat; replay exact 316 cached relations, 768 case records and original 192 priority options/72 assignments. No new lattice, full joint search, native execution, PCB creation or promotion. Retain 540 rejected options and 660 prior local-empty assignments.
- User-directed reflection of TP505 above R521 and TP506 below R4502 (KiCad Y positive down): TP505 additional offset (0,-7) mm relative to original rigid isolation translation; TP506 (0,+11) mm relative to original rigid mono translation. TP505/R521.2 ROOT__MODE_R anchor radius 3.640054944640259 mm; TP506/R4502.2 ROOT__MONO_R_LEG radius 5.5312888416715325 mm. Both distances exactly preserved; no resistor or amplifier movement beyond original archived offsets. Control, TP505-only, TP506-only and both-reflected each 192 cases. Local hard-clear counts 0/0/0/192 respectively; all local strict counts zero. All four pinned hard-clear counts zero; no forward-domain test reached, no remaining-domain joint feasibility claim. The two single reflections fail under the exact tested offsets only, not all possible single-TP displacements.
- Both-reflected C_BOTH: all 192 cases retain TP505/C5091 projected probe-body obstruction and exact courtyard diagnostic; 132 retain exact copper diagnostic, 36 TP505/R520 courtyard diagnostic. Counts are distinct per option per owner/cause, overlapping, not necessarily native contact or copper overlap. TP506 has no remaining hard cause among the four local target and pinned relations; unassigned domains remain untested in this configuration. All C_BOTH local records retain marking-only diagnostic bits; no marking waiver. Existing HF supply bypass placement, R520 bias, direct feedback and amplifier group offsets remain intact.
- **Proposed next bounded method, review before execution:** keep TP506 at its reflected offset (0,+11) mm, retain all 192 option identities and pinned resistor/amplifier/witness positions. Examine TP505 movement towards R521.2 pad side, starting with deterministic additional displacement (+3,+1) mm from its reflected position, i.e. (+3,-6) mm from original rigid isolation translation. Example assignment 57/relation 9340: R521.2 (170.9125,121) mm; reflected TP505 (169.9125,117.5) mm; proposed (172.9125,118.5) mm, anchor distance sqrt(10.25)=3.201562119 mm. This graphical hypothesis is not tested or accepted. Use exact anchor disk nonregression, all target/pinned local relations, service/outline, copper/courtyard and nominal probe screens, marking separated; only if pinned hard-clear, filter all remaining archived domains including TP4001/TP4501. Do not claim full joint feasibility or native qualification. Review residual exact owner causes before authorising a bounded TP505-only disk screen or any changes to C5091/R520/other components. No automatic wider search or relaxation.
- Retain entire historical evidence and authority, production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B and rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. All 42 anchors, 170 named edges, TP minimum 3.5 mm and L/R 5.976524910 mm, HF bypass and direct unity feedback, R510/R520 bias, R511/R521 isolation, SW501 tethers, shared R4001.2/R4501.2 anchors, distinct mono legs, C5094 negative-rail locality. Preserve PH07C3A/B geometry, native DRC zero added identities/zero shorts, all 42 native probes, registered solids/service, byte-reversible permitted changes, fresh candidate-bound logical guard, full regression and integrated visual review. Retain eight supports, four TE columns, seven controls, H802 and all physical/tolerance/profile/seating/harness/H901/assembly/RUN/BOM/procurement/independent assurance gates. All four release permissions false. No develop merge, routing, layout freeze, BOM freeze, production promotion or fabrication. Standard ChatGPT, consolidated fail-closed user-run scripts, local isolated staging, hash-verified publication, disposable GUI copies, final lean design pack and clean-room reproducibility obligations remain.

**ONE next substantive engineering transaction:** PH07C3C_RIGHT_BRANCH_TP505_BOUNDED_RECOVERY, first deterministic pad-2-side displacement after review; no placement authority. PH07C3D integrated visual/placement review only after qualification, then PH07D atomic successor authority trial, not production promotion.

---

## HISTORICAL — S35B-R02 PH07C3C right mono/isolation native discrimination review (8 December 2026)

**Classification:** completed bounded native pair diagnostic accepted as evidence; all 20 sampled nonzero relative vectors retain hard obstructions. NOT FOR FABRICATION. Overall placement acceptance OPEN. candidate_07 remains isolated development rollback reference, not production authority. No global or continuous infeasibility established.

- Pre-transaction HEAD 7a0c5e0b68e2ffe793db99a4329b93baab8156d8, parent 10384ea178157c2a58d4cbc0a18dca43281e71e1, working-state blob cf18ef8783aeb190d5dda39e4cef2510a19fd5c6. Exact-HEAD remote CI 47931680293/job 147021472545 independently verified 847 passed in 44.89s. Documentation checkpoint local regression 847 passed in 70.18s (0:01:10). Publication evidence S35B_R02_PH07C3C_RIGHT_MONO_ISOLATION_NATIVE_CHECKPOINT_20261208T093001683033Z. Independently verify resulting HEAD, parent, blob and remote CI before next substantive transaction.
- Native archive S35B_R02_PH07C3C_RIGHT_MONO_ISOLATION_NATIVE_DISCRIMINATION_20261208T061243225390Z_PUBLISHED_061310689080Z; manifest SHA-256 95A7AFD8ECB357E35CB5E2C020CBC307583A285DE7B3DD0C0CC90609228D6BAF; worker SHA-256 CBC511ADB7D96637F9FA917FC3502F08851C1701EA9500DEA34995716B591D33. All ten payloads independently hashed in chat; replay local hashes, exact 732 options/96 assignments/20 vectors, native result coverage and planar geometry; retain 660 other local-domain failures. FreeCAD 1.1.4, 75 assembly objects and 196 registered component identities; 21 vectors including baseline, 84 pair measurements, 189 planar copper comparisons. Zero baseline contacts. No new offsets, native DRC, fresh source export, PCB, production change or new native run at checkpoint.
- All 732 options retain native contact and courtyard interior overlap; 636 different-net copper contact, 672 different-net copper 0.18 mm diagnostic increase, all 732 reference-envelope increase. R4502/R521 contact 444 options/8 vectors, positive volume 396/6, two contact-only vectors 48 options; positive volume 0.080652345..1.000228140 mm3. R4502/TP505 probe 288/12 (all positive), 0.020261238..0.999280127 mm3. TP506/R521 probe 96/6 (all positive), 0.093305473..0.928606691 mm3, subset of 288. TP506/TP505 zero contacts; minimum centre separation 4.021213281 mm, minimum cylinder gap 1.021213281 mm. Counts overlap except 444 solid-solid and 288 solid-probe partition; nominal cylinder radius 1.5 mm, depth 10 mm towards negative Z from Z16.045 mm. Native measured nominal contacts are not installed access/tolerance qualification. No hard-clear option or assignment; no marking-only recovery of rigid subgroup configuration.
- Pair-local counterfactual: remove only TP505/TP506-related causes from the diagnosis (not physical parts or nets). 444 options remain hard resistor-obstructed; 96 additional options at relative Y=1 mm retain resistor-only courtyard diagnostic increase and conservative primary envelope. Prioritise 192 options on nine relative vectors X=-18/-17/-16, Y=2/3/4 mm, across 72 assignments, with neither resistor-only hard cause nor exact-clearance diagnostic increase; some marking remains. All 288 non-solid-contact options cover 72 assignments; 24 of 96 assignments have no such option. Review ledger preserves exact identities, not an approved placement or feasible tuple. No relaxation of 0.18 mm diagnostic gate or actual KiCad rules.
- **Next bounded method:** separate TP505 and TP506 only from rigid right isolation/mono subgroups; begin with exact 192 priority option occurrences, reuse existing absolute resistor/group offsets, four rumble witnesses, existing amplifier assignments and other archived domains. Preserve TP505/R521.2 ROOT__MODE_R and TP506/R4502.2 ROOT__MONO_R_LEG, derive finite TP offset domains from named anchor-pad baseline nonregression (verify exact archived geometry; no arbitrary radius), retain all 42 anchors, 170 electrical edges, 3.5 mm any TP and 5.976524910 mm L/R minima, all fixed/service/outline, same/different-net copper, courtyard, nominal solid/probe and marking distinctions. Re-evaluate both target TP domains and their joint compatibility with the other retained subgroups including TP4001/TP4501 bounded domains; retain exact option and assignment IDs, distinguish projected screens and native gates, assess residual marking only separately. No repeated core/rigid placement grid or automatic waiver. Leave 96 residual diagnostic and 444 resistor-contact options and 660 prior local-empty assignments rejected under tested domains; if TP-only recovery fails, review exact owner/edge causes before any resistor/other branch split or wider search. A recovered pair-local configuration is not whole-board acceptance.
- Retain entire prior authority/history, production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B and rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. Preserve exact topology, HF bypass and direct unity feedback, R510/R520 switch-open bias, R511/R521 output isolation, SW501 fixed tethers, shared R4001.2/R4501.2 anchors, distinct mono legs, C5094 negative-rail locality, PH07C3A/B geometry and native DRC zero added identities/zero shorts, all 42 native probes, registered nominal solids/service, byte-reversible authorised changes, fresh candidate-bound logical guard, full regression and integrated visual review. Eight supports, four TE columns, seven controls, H802, actual physical/tolerance/profile/seating/harness/H901/assembly/RUN/BOM/procurement/independent assurance obligations retained. All four release permissions false. No develop merge, final routing, layout freeze, BOM freeze, production promotion or fabrication. Standard ChatGPT; consolidated fail-closed user-run scripts, isolated local staging, hash-verified publication, disposable GUI copies, final lean design-pack and clean-room reproducibility obligations remain.

**ONE next substantive engineering transaction:** PH07C3C_RIGHT_BRANCH_CONSTRAINED_TP_RECOVERY. Review before native candidate generation or wider search. PH07C3D integrated visual/placement review only after qualification, then PH07D atomic successor authority trial, not production promotion.

---

## HISTORICAL — S35B-R02 PH07C3C right branch obstruction discrimination review (7 December 2026)

**Classification:** completed bounded projected diagnostic accepted as evidence; no compatible sampled tuple. NOT FOR FABRICATION. Overall placement acceptance OPEN. candidate_07 remains isolated development rollback reference, not production authority. No global or continuous physical infeasibility established.

- Pre-transaction HEAD 10384ea178157c2a58d4cbc0a18dca43281e71e1, parent 8dee7da8c9e13480ba9b6e6894f6ee6259293a33, working-state blob d7f614762f289f2752c9556075f19af60412baa5. Independent exact-HEAD CI 47926353024/job 147002641393: 847 passed in 50.42s. Documentation checkpoint local regression 847 passed in 54.93s. Publication evidence S35B_R02_PH07C3C_RIGHT_BRANCH_DISCRIMINATION_CHECKPOINT_20261207T221210492456Z. Independently authenticate resulting HEAD, parent, working-state blob and remote CI before next substantive transaction.
- Archive S35B_R02_PH07C3C_RIGHT_BRANCH_DISCRIMINATION_20261207T215852166486Z_PUBLISHED_215940970433Z; manifest SHA-256 25DEB3A73FDC1559F7DD3E144B3E03DBB2D6DCC209DF1B433F06ADDE9C1C569E; worker SHA-256 166D6C4122D0A915CC2AA5CA68DB3E4C1FA80F549374FF92BACE457643FBDD53. Six payloads; 14,346 unique canonical relations, 14,177 cause records, 964 supplementary supported shape pairs. Reconciled 756 assignment identities, 660 empty and 96 singleton failures, all archived tested domains and relation references, owner-level and overlapping cause aggregations. Retain all 42 anchors and 170 electrical edges. No new offsets, whole-core search, PCB, native DRC, native probe or fresh native source export. Supplementary shape evidence does not override proxy gates.
- Local empty domains remain SCH104_R_ISOLATION (R4501/TP4502/TP502) 300, SCH104_R_MONO (R4502/TP506) 273, SCH105_R_ISOLATION (R521/TP505) 432; union 660. Local owner evidence includes named edge/anchor nonregression R4501/U401 6780, R4502/U401 25683, R521/U501 14112 rejected option relations; these are overlapping counts, not assignments or independent proof of infeasibility. Preserve all electrical constraints.
- All 96 singleton failures have only SCH105_R_ISOLATION as empty counterpart after selecting SCH104_R_MONO; 24 per witness. Nine exact mono offsets X -14/-13/-12 and Y 2/3/4 mm, with 8/12/12 assignments per Y for each X respectively. All 732 rejected option relations have primary projection and reference envelope causes. Primary owner counts R4502/R521 540, R4502/TP505 288, TP506/R521 96. Reference envelope owner counts R4502/TP505 732, R4502/R521 700, TP506/R521 468, TP506/TP505 32. No named edge, anchor or separation failures at this joint interface in the tested relations; not an assertion of electrical qualification. Counts overlap and are assignment-option occurrences, not distinct relative vectors. Checkpoint review records exact vector identities and supplementary planar cause classification for these relations. Native registered solid and probe measurements not run. Conservative reference envelopes not rendered glyphs.
- Next: bounded native discrimination of the existing 96 singleton failures / 732 option relations only, no new placement search. Preserve exact assignment, option and relative-vector bijections; deduplicate relative vectors only for measurements. Reconstruct exact native pad/net/UUID and courtyard geometry for R4502/R521/TP505/TP506; review copper contact (same/different net), courtyard overlap and 0.18 mm diagnostic nonregression separately from marking and conservative primary projections. Authenticate registered R4502/R521 solids at rollback poses and native nominal TP cylinders (1.5 mm radius, depth 10 mm, surface Z 16.045 mm); compare resistor-resistor solid and both cross resistor/probe relations against baseline, and account for TP pair separation. Evaluate all four pairs at each exact vector, including baseline. Retain signed diagnostic gaps, exact nominal BRep contact/volume and owner identities; do not equate projections or planar evidence to native DRC. No new PCB or source; no automatic marking or geometry waiver, split, relocation or promotion. If all vectors retain hard obstructions, report evidence and choose a targeted selective split only after review; if physical-proxy false positives exist, identify conditional survivors without declaring joint feasibility. The other 660 assignments remain rejected under their tested domains. No change to HF, bias, shared anchor or mono topology.
- Retain entire prior authority/history, production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B, rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. Preserve exact topology, HF bypass and direct unity feedback, R510/R520 switch-open bias, R511/R521 output isolation, SW501 fixed tethers, shared R4001.2/R4501.2 anchors, distinct mono legs, C5094 negative-rail locality, all 42 anchors, TP4001/TP4501 bounded anchor domains, L/R TP separation >=5.976524910 mm and any TP separation >=3.5 mm; no automatic relaxation. Preserve PH07C3A/B local geometry, native DRC zero added identities and zero shorts, all 42 probes and registered nominal solids/service, byte-reversible permitted origin/reference changes, fresh candidate-bound logical guard, exact full regression, integrated visual review and all physical/tolerance/profile/seating/harness/H901/assembly/RUN/BOM/procurement/independent assurance obligations. Eight supports, four TE columns, seven controls and H802 remain governed. All four release permissions false. No develop merge, final routing, layout freeze, BOM freeze, production promotion or fabrication. Standard ChatGPT; consolidated fail-closed user-run scripts, isolated local stage and hash-verified publication, disposable GUI copies; final lean design-pack and clean-room reproducibility obligations remain.

**ONE next substantive engineering transaction:** PH07C3C_RIGHT_MONO_ISOLATION_NATIVE_DISCRIMINATION. Review causal evidence before any renewed placement search; PH07C3D integrated visual/placement review only after qualification, then PH07D atomic successor authority trial, not production promotion.

---

## HISTORICAL — S35B-R02 PH07C3C constrained TP Stage A review (7 December 2026)

**Classification:** completed bounded diagnostic accepted as evidence; no compatible sampled projected tuple. NOT FOR FABRICATION. Overall placement acceptance OPEN. candidate_07 remains isolated development rollback reference, not production authority. Neither global nor continuous physical infeasibility established.

- Pre-transaction HEAD 8dee7da8c9e13480ba9b6e6894f6ee6259293a33, parent dd61ce2445144ee2acf6ce1e3a1d0638c5441df2, working-state blob 25b21da63fb053dcfc06f0ef0b73c6c1dc31003f; independent exact-HEAD CI 47903932861/job 146923685889: 847 passed in 39.84s. Documentation checkpoint local regression 847 passed in 76.94s (0:01:16). Publication evidence S35B_R02_PH07C3C_CONSTRAINED_TP_STAGE_A_CHECKPOINT_20261207T214316610336Z. Independently authenticate resulting HEAD, parent, working-state blob and remote CI before next substantive transaction.
- Stage A archive S35B_R02_PH07C3C_CONSTRAINED_TP_STAGE_A_20261207T204355577120Z_PUBLISHED_204431810488Z; manifest SHA-256 B90D3062EBE68DB0F60D0DE8BD1B88C7651A62F749643E981B3C95937BD5E53E; executed script 1DA629472929C931ECD357FBA4124A3A3F29F8B57188AD011AC3DB63BECF0095; six payloads. Reviewed exact byte hashes, prior authority and inputs, 756 original assignment identities, all 42 anchor identities and 170 electrical edge identities (168 original + two C5094 diagnostic edges), recomputed finite TP offset domains and independent ledger aggregation. No repeat of placement search, native DRC, native probe or fresh source export at this checkpoint. Source parity remains archived candidate-bound logical evidence, not a new export.
- Stage A evaluates exactly the 756 screened assignments (252 without listed non-TP causes; 504 marking-only), four unchanged rumble witnesses and unchanged other archived survivor domains. TP4001 549 offsets within U401.3 baseline 6.519202405202649 mm; TP4501 798 offsets within U401.5 baseline 7.922414404712747 mm. 0.5 mm anchor-centred lattice plus original and axial boundary points. All 756 have local physical-proxy survivors: TP4001 range 47–112, TP4501 range 303–441. TP4001 has zero strict survivors in all 756 because reference envelopes are conditional; TP4501 has nonzero strict survivors in all 756. No actual TP position accepted. Conservative reference envelopes not rendered glyphs; physical proxy is not native geometry or physical access qualification.
- 660 assignments have at least one other empty projected domain; 96 have all local physical-proxy domains nonempty but no compatible sampled tuple. All 252 non-TP-clean assignments are in the 660; the 96 are all non-TP-marking-only. Per witness X 141/140.5/140/139.5 mm at Y -6.835 mm, empty-domain counts 192/165/165/138 and joint failure 24 each. No cap reached: 96 total nodes, exactly one conditional node per remaining assignment, zero strict nodes. Deterministic MRV selects SCH104_R_MONO first in all 96, with one surviving offset each, and forward checking fails. This identifies a bottleneck, not the actual obstructing counterpart or proof of physical infeasibility. Joint rejection counts are encountered, short-circuited and not exhaustive cause attribution.
- Only three other domains ever physically empty in the archived Stage A proxy: SCH104_R_ISOLATION (R4501/TP4502/TP502) 300, SCH104_R_MONO (R4502/TP506) 273, SCH105_R_ISOLATION (R521/TP505) 432; counts overlap. All three account for the union of 660. SCH104 right isolation and right mono each have zero strict survivors in all 756; their nonempty physical-proxy domains are marking-conditional. All remaining other subgroup domains have local physical-proxy survivors for all 756. No basis to infer that an amplifier, HF bypass or bias movement is required or that marking relocation alone suffices.
- Next transaction: cause-specific, bounded read-only attribution of these three right-branch domains. Prioritise the 96 joint failures and exact MRV singleton SCH104_R_MONO; reconstruct its surviving offset and test against each remaining domain without early-exit truncation; identify exact counterpart groups, owner references, pad/net pairs, critical/anchor and separation constraints, courtyard, body/probe and marking causes. Reconcile all 660 local-empty classifications against original archived survivor offsets, retaining witness/assignment IDs and overlapping causes. Separate physical/probe projections from supported exact copper/courtyard and marking-only causes; where supported, registered native BRep discrimination of specific implicated pairs may supersede conservative rectangle evidence, but no new PCB, offset lattice, unrestricted subgroup relocation, or automatic constraint waiver. Preserve TP domain bounds and the prior 756 IDs; do not repeat the whole core or rigid-body lattice. Review causal evidence before choosing any further selective split or new bounded offset domain.
- Retain entire prior authority/history, production SHA-256 063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B, rollback SHA-256 1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC. Preserve exact topology, HF bypass and direct unity feedback, R510/R520 switch-open bias, R511/R521 output isolation, SW501 fixed tethers, shared R4001.2/R4501.2 anchors, distinct mono legs, C5094 negative-rail locality, all 42 anchors, L/R TP separation >=5.976524910 mm and any TP separation >=3.5 mm; no automatic relaxation. Preserve prior PH07C3A/B local geometry, native DRC zero added identities and zero shorts, all 42 probes and registered nominal solids/service, byte-reversible permitted origin/reference changes, fresh candidate-bound logical guard, exact full regression, integrated visual review and all physical/tolerance/profile/seating/harness/H901/assembly/RUN/BOM/procurement/independent assurance obligations. Eight supports, four TE columns, seven controls and H802 remain governed; no silent mechanical authority change. All four release permissions false. No develop merge, final routing, layout freeze, BOM freeze, production promotion or fabrication. Standard ChatGPT; consolidated fail-closed user-run scripts, isolated local stage and hash-verified publication, disposable GUI copies; final lean design-pack and clean-room reproducibility obligations remain.

**ONE next substantive engineering transaction:** PH07C3C_RIGHT_BRANCH_OBSTRUCTION_DISCRIMINATION. Diagnostic evidence review before any renewed placement search; PH07C3D integrated visual/placement review only after qualification, then PH07D atomic successor authority trial, not production promotion.

---

## HISTORICAL — S35B-R02 PH07C3C amplifier-interface discrimination review (7 December 2026)

**Classification:** completed bounded diagnostic accepted as evidence; existing rigid amplifier subgroup configuration rejected. NOT FOR FABRICATION. Overall placement acceptance OPEN. candidate_07 remains isolated development rollback reference, not production authority. No global/continuous infeasibility or qualified replacement placement established.

- Pre-transaction HEAD `dd61ce2445144ee2acf6ce1e3a1d0638c5441df2`, parent `4ef4f3ee7c87c5e98c1a837cd974ff5cf7ca8b9d`, working-state blob `7ba436d15d94852ea331ca336e9ee3343863814f`, branch `feature/s35b-r02-seven-control-implementation`. Independent CI run 47894050412/job 146891711327 exact HEAD: 847 passed in 50.39s, success; preceding local checkpoint 847 passed in 51.44s. This documentation checkpoint regression: 847 passed in 52.22s. Publication evidence `S35B_R02_PH07C3C_AMPLIFIER_INTERFACE_CHECKPOINT_20261207T194052569903Z`. Independently verify resulting commit/parent/blob and remote CI before next substantive transaction.
- Amplifier archive `S35B_R02_PH07C3C_AMPLIFIER_INTERFACE_20261207T192956720111Z_PUBLISHED_193147955390Z`, manifest SHA-256 `41B66E30AED132679AC79D4209F712A750EB4B05597F40B5BB64FA62CABF4FEA`, eight payloads; executed script `500A7523FBCA71CA1AEDCC0C5408D158DB3BB5458C50B1875C3F37F2B262E265`. Predecessor selective checkpoint manifest `64E8562EE8DB1427E02C16D8355269636F2A7D1D2F78F727DAA188608B7B69EB`, selective trial manifest `325A62E5ECDAB247BD847F0DBC956854E90D017D4174EB7BF9549D0C96020191`. Replayed exact Cartesian states, nine source footprints, all 42 anchors, supported copper/courtyard geometry, archived native result identities and cause aggregation. No fresh native execution in checkpoint. FreeCAD 1.1.4 authenticated 196 registered component identities, 75 archive objects, seven target solids; 60 relative offsets plus baseline, 12 solid and eight probe relations per vector (1220 measurements). Nominal probe radius 1.5 mm/depth 10 mm toward negative Z from surface Z 16.045 mm. Baseline no cross-interface native contacts; no whole-board requalification.
- 1008/1008 assignments exhibit native probe contact, positive probe intersection volume, courtyard interior overlap and increased marking envelope; 828 different-net copper contact, 852 increased different-net copper diagnostic intrusion, 252 increased nominal-body rectangle intrusion, 84 native component-solid contact (83 U401/U501 positive-volume, one additional contact-only, overlapping C4091/U501 13 contacts). Overlapping causes, not mutually exclusive. No marking-only recovery of original rigid configuration. Native registered solid/probe evidence supersedes bounding rectangles for exact nominal cross-interface contact diagnosis, not release authority. Copper/stepped courtyard diagnostic geometry only; 0.18 mm is not native KiCad netclass clearance; marking envelope not exact glyph. Actual tolerances and probe access remain OPEN.
- Independent counterfactual removal of only TP4001/TP4501-related owner causes (not removal of components or nets): 756/1008 assignments over 40 relative vectors have no listed remaining non-TP different-net copper diagnostic/contact, courtyard interior/diagnostic intrusion or native solid contact; per witness X 141/140.5/140/139.5 at Y -6.835 mm: 216/189/189/162. Of these, 252 have no listed non-TP causes, 504 have only remaining conservative reference-marking envelope increases. 252 remain non-TP physical/diagnostic obstructions. This is a screening population, not feasible TP placement, and does not establish any other subgroup relations. Preserve exact assignment IDs, original witness identities, and cause classifications. Prefer the 252 without listed non-TP causes before marking-only cases, subject to all hard gates; no scalar-only selection.
- **Next method:** separate only TP4001/TP4501 initially; keep U401/C4091/C4092 and U501/C5091/C5092/R520 arrangements, other subgroup boundaries and the four exact rumble witnesses. Reuse existing 756 screened assignments, no repeat rigid-body or core lattice. Derive bounded TP offsets from exact native anchor-pad geometry and baseline anchor-distance nonregression (preserve TP4001 to U401.3 and TP4501 to U401.5 per authenticated source); verify anchors/nets and 42 TP identities, baseline TP separation including L/R >=5.976524910 mm and any >=3.5 mm, fixed/rumble/service/outline, copper/courtyard/probe access and electrical nonregression, joint compatibility with all remaining domains. Where conservative marking geometry is sole obstruction, separately assess permitted marking relocation and native DRC; do not automatically waive a gate. If bounded TP offsets insufficient, report cause attribution, not global infeasibility; no automatic HF or bias relocation. Review before any native placement candidate creation.
- Retain prior authority and history, production SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B`, rollback SHA-256 `1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC`; no PCB/source change. Preserve HF bypass edges, direct unity feedback, R510/R520 switch-open bias, R511/R521 output isolation, SW501 fixed tethers, shared TP anchors R4001.2 and R4501.2, distinct mono legs and C5094 diagnostic negative-rail locality. Retain native DRC zero added identities/zero shorts, registered nominal solids/service, all 42 probes, byte-reversible permitted origin/reference changes, fresh candidate-bound logical guard, full regression and integrated visual review as mandatory successor gates. Retain PH07C3A/B local geometry, eight supports, four TE columns, seven controls, H802, carrier/reinforcement/apertures, PH06C extraction and actual profile/tolerance/seating/harness/H901 production binding/assembly persistence/RUN/procurement BOM/independent assurance obligations. All four release permissions false. No develop merge, routing, promotion or fabrication. Standard ChatGPT, consolidated fail-closed user-run scripts, local staging outside Dropbox/Git, hash-verified publication and disposable GUI copies. Preserve historical evidence, final lean design-pack and clean-room reproducibility obligations.

**ONE next substantive engineering transaction:** PH07C3C_CONSTRAINED_TP_REPOSITIONING, bounded read-only recovery of the two named TP offsets on existing screened amplifier assignments; review results before renewed joint search or native candidate generation. PH07C3D integrated visual/placement review only after qualification, then PH07D atomic successor authority trial, not production promotion.

---

## HISTORICAL — S35B-R02 PH07C3C selective subgroup rejection review (7 December 2026)

**Classification:** completed bounded selective subgroup diagnostic accepted as evidence; tested configuration rejected. Global/continuous infeasibility not established. NOT FOR FABRICATION. Overall placement acceptance OPEN. candidate_07 remains isolated development rollback reference, not production authority.

- Pre-transaction HEAD `4ef4f3ee7c87c5e98c1a837cd974ff5cf7ca8b9d`, parent `8194e7bd8cf69c90ccf8facd973e9e9707af1d50`, working-state blob `e8b53a359b1407ca22cb4d479307b7bd1db7d810`, branch `feature/s35b-r02-seven-control-implementation`. Independently verified CI run 47680082177/job 146178851927 exact HEAD: 847 passed in 40.84s, success. Prior local checkpoint 847 passed in 48.37s. This documentation checkpoint regression: 847 passed in 51.44s. Publication evidence `S35B_R02_PH07C3C_SELECTIVE_SUBGROUP_CHECKPOINT_20261207T184244611972Z`. Independently verify resulting commit/parent/blob and remote CI before next substantive trial.
- Selective archive `S35B_R02_PH07C3C_SELECTIVE_SUBGROUP_20261207T113516913002Z_PUBLISHED_113528678662Z`, manifest SHA-256 `325A62E5ECDAB247BD847F0DBC956854E90D017D4174EB7BF9549D0C96020191`, 11 payloads; executed script `C55097087F43DCF17355678BB24C6EDEDDB3246819904CAC5335CD7D734DE3CC`. Prior attribution checkpoint manifest `A5CC4AAFA1310DCAC7B7E0CE797723238E26F72039A719723DD1969D74CF89A1`; attribution manifest `B49D915F097DF72C51A61C4A1F8F1D11BBA75F358BC303C40B57FE5E90BD09CD`. Verified archived candidate-bound native source (not freshly exported), source signature `174318D28E95FC01D7D79CF04E1E4D30002348207900C1E4FBC6E57EB6B60544`, registered nominal geometry and exact 42 named TP associations. R510/R520 2.2M switch-open input bias; R511/R521 100R output isolation, not feedback resistors; direct unity feedback remains on U501 output/inverting-input nodes. C5094 negative-rail 10u bulk, C5091/C5092 HF bypass. Retain R4001.2 with TP4002/TP501 and R4501.2 with TP4502/TP502, distinct MONO_AVG and MONO_R_LEG, and fixed SW501 tethers. All source/PCB bytes unchanged.
- Four exact witnesses X 141/140.5/140/139.5, Y -6.835 mm, 13 independently movable domains each, no empty local domains; 0 tuples, nine nodes each, no bound or cap reached. SCH104 amplifier/HF subgroup survivors 32/28/28/24; SCH105 amplifier/HF/right-bias survivors 9 each. Sole reached pair relation rejects 288/252/252/216 = 1008/1008 combinations; no further subgroup relation needed to establish rejection. Other branches not established jointly feasible. No rigid grids repeated. Diagnostic domain policy: amplifier subgroups +/-2 mm, branches +/-4 mm, 1 mm about exact witness seeds plus zero; prior bulk survivor domains unchanged. Additional C5094.2 to U501.4 and C5092.2 nonregression diagnostic, not release authority.
- Independent direct unpruned arithmetic over the authenticated local survivor Cartesian products confirms 1008/1008 increased projection, zero TP or cross-amplifier critical-edge failures. TP4001/U501 1008, U401/U501 919, TP4501/C5091 864, TP4501/U501 852, TP4001/C5092 576 (overlapping owner counts); increased nominal-body rectangle intrusion in 252/1008, not actual native solid collision proof. TP4001 primary projection vs U501 primary projection in 960/1008; TP4001 marking vs U501 primary projection in all 1008. Primary projected envelopes combine copper, courtyard and body where applicable; not exact physical clearance. Remaining 48 do not imply marking-only feasibility because other pair obstructions may exist. All named anchors and baseline distance constraints retained. No PCB candidates or native runs, no full regression during diagnostic trial. Reference SHA-256 `1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC`, production SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged.
- **Next method:** discriminate the exact existing 1008 amplifier-pair assignments using separate pad/courtyard/reference-marking and registered nominal solid identities, not another translation lattice or increased solver budget. Prioritise TP4001/U501, U401/U501, TP4501/C5091 and TP4501/U501. Identify whether the composite envelope overstates physical obstruction; use exact registered solids and probe envelopes in disposable staging where necessary; retain service/outline and native clearance rules. If justified by evidence, consider constrained TP4001/TP4501 relative offsets (preserve same named pad/net and anchor-distance nonregression, all 42 anchors, baseline separation screen, probe access and marking rules) or constrained HF capacitor/bias relocation with exact per-edge nonregression; protect direct unity feedback, local bypass, SW501 fixed tether and all other interfaces. Do not automatically split HF clusters or relax copper, TP or mechanical gates. Review cause-specific evidence before any revised placement search or native candidate generation. Projection diagnostics are not native qualification; no scalar-only selection.
- Retain native DRC zero added identities/zero shorts, registered nominal solids/service, all 42 probes, byte-reversible permitted origin/reference changes, fresh candidate-bound logical guard, full regression and integrated visual review as mandatory successor gates. Retain PH07C3A/B local geometry, eight supports, four TE columns, seven controls, H802, carrier/reinforcement/apertures, PH06C extraction and actual profile/tolerance/seating/harness/H901 production binding/assembly persistence/RUN/procurement BOM/independent assurance obligations. All four release permissions false. No develop merge, routing, promotion or fabrication. Standard ChatGPT, consolidated fail-closed user-run scripts, local staging outside Dropbox/Git, hash-verified publication and disposable GUI copies. Preserve historical evidence, final lean design-pack and clean-room reproducibility obligations.

**ONE next substantive engineering transaction:** PH07C3C_AMPLIFIER_INTERFACE_DISCRIMINATION, exact existing amplifier-pair obstruction decomposition and native registered-geometry discrimination where warranted; review before renewed selective search or candidate generation. PH07C3D integrated visual/placement review only after qualification, then PH07D atomic successor authority trial, not production promotion.

---

## HISTORICAL — S35B-R02 PH07C3C constraint attribution review (6 December 2026)

**Classification:** completed read-only exact-domain cause attribution reviewed. Rigid subgroup configuration rejected; global infeasibility not established. NOT FOR FABRICATION. Overall placement acceptance OPEN. candidate_07 remains isolated development rollback reference, not production authority.

- Pre-transaction HEAD `8194e7bd8cf69c90ccf8facd973e9e9707af1d50`, parent `59a2774b5a496f84c6d0c38379bf291f968fef5c`, working-state blob `55ca16596443d50323030b2380f9c4a6691fb00b`, branch `feature/s35b-r02-seven-control-implementation`. Independent CI run 47655976992/job 146102334416 exact HEAD: 847 passed in 33.33s. Previous local checkpoint 847 passed in 50.86s. This documentation checkpoint regression: 847 passed in 48.37s. Publication evidence `S35B_R02_PH07C3C_ATTRIBUTION_CHECKPOINT_20261206T173452149582Z`. Independently verify resulting commit/parent/blob and remote CI before next substantive trial.
- Attribution archive `S35B_R02_PH07C3C_CONSTRAINT_ATTRIBUTION_20261206T135042637491Z_PUBLISHED_135111424702Z`, manifest SHA-256 `B49D915F097DF72C51A61C4A1F8F1D11BBA75F358BC303C40B57FE5E90BD09CD`, six payloads, executed script `DCC2E41B3420BFF86FEBE7634BD8C457644F3381657472F3B4274271D9269F9D`. Prior subgroup checkpoint `5729F8141A8CD0A54D743B5202046FBE351FE5640F7DFC19FE0CBE033AC4D4BA`; V2 trial and PRL recovery identities retained in preceding historical section. 296 positions and exact prior local domains reproduced; no new grid, native run, candidate or production change. Reference SHA-256 `1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC`, production SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged. Large per-position ledger retained locally and in Dropbox; do not load wholesale through connector. Hash and stream individual records locally.
- Fixed domain SCH104_CORE 197/525 pass; 328 projection, 22 TP (all overlap projection), no critical/service/outline. SCH105_CORE 38/525 pass; 430 projection, 195 critical, 116 service, 18 TP. Exclusive combinations SCH105: 167 projection only, 57 critical only, 138 critical+projection, 107 projection+service, 9 projection+TP, 9 projection+service+TP. C5094 projected against TP904/TP903/TP9001 in 208/182/96 translations; H802 conflicts include TP505, C5092, R521, C5094 and service proxies. Fixed SW501.C1/U501.3 and SW501.C2/U501.5 critical tethers fail 187/189 translations (overlap). Preserve interfaces and named critical edges; the per-edge rule is diagnostic, not release authority.
- Against 296 SCH107R positions: SCH104 58312 combinations, 1022 pass, 56774 projection, 54090 TP, zero critical; SCH105 11248 combinations, four pass, 11244 projection, 676 TP, zero critical. Causes overlap. SCH105 principal moving obstruction pairs R510/C7502 6901, TP504/C75092 5803, R511/C75092 5476, R511/C7502 4844, TP504/U750 4834; SCH104 TP502/C7501 26405, TP501/U750 24594, TP4002/TP7502 23136, TP506/C7501 22865. Projection is not native 3D collision proof. Four witnesses SCH107R X 141/140.5/140/139.5, Y -6.835 all require SCH105 translation (0,+4); SCH104 7/5/5/4 possibilities all collide with SCH105, total 21/21 projection and 9/21 TP, none electrical. Bulk caps are not decisive in these witnesses. U401/R521, TP4001/U501, U401/TP505, TP506/C5091 and TP4502/TP505 are representative shared-core conflicts.
- **Next method:** evidence-led selective restructuring, not another rigid-core grid. First inspect exact source topology, package/registered body and pad identities for C5094, R510, R511 and SCH104 output branches. Consider separating C5094 only if its actual supply/decoupling role and local critical distances permit; preserve U501 with C5091/C5092 HF bypass, protect feedback pair R511 and its named anchor TP504, and preserve SW501 fixed tether. Evaluate R510 and R511+TP504 as individual constrained branches only with verified schematic topology and explicit distance nonregression to U501 pins; do not break the TP anchor relationship. SCH104 evaluate R4001+TP4002+TP501, R4501+TP502, R4002+TP503, R4502+TP506, and U401 with C4091/C4092 and TP4001/TP4501 as topology-verified local subgroups; retain TP4502 with R4501 (same named anchor). Preserve all critical output/feedback/decoupling edge identities. These are proposed diagnostic partitions, not approved placements; verify topology and full 42-anchor bijection before search. First use four exact witnesses and obstruction-owner evidence to discriminate local moves; justify any wider search or SCH107R subdivision by evidence, do not repeat rejected whole-group domains. Maintain baseline TP minima screens and named critical edge/maximum nonregression, exact fixed mechanical/service constraints. If projections remain limiting, discriminate component geometry with exact native registered solids, not arbitrary clearance relaxation. No selection by scalar/symmetry alone.
- Any successor still requires exact native DRC zero added identities/zero shorts, registered nominal solids/service, 42 probes, byte-reversible permitted origin/reference changes, fresh candidate-bound logical guard, full regression and integrated visual review. Retain PH07C3A/B local geometry, eight supports, four TE columns, seven controls, H802, carrier/reinforcement/apertures, PH06C extraction and all actual profile/tolerance/seating/harness/H901 production binding/assembly persistence/RUN/procurement BOM/independent assurance obligations. All four release permissions false. No develop merge, routing, promotion or fabrication. Standard ChatGPT; consolidated fail-closed user-run scripts, local staging, hash-verified publication, disposable GUI copies, historical evidence retained. Preserve clean-room reproducibility and lean design-pack obligations.

**ONE next substantive engineering transaction:** PH07C3C_SELECTIVE_SUBGROUP_RESTRUCTURING, topology-verified constrained local diagnostic partitions and targeted feasibility, review before native candidate generation. PH07C3D integrated visual/placement review after qualification, then PH07D atomic successor authority trial (not production promotion).

---

## HISTORICAL — S35B-R02 PH07C3C targeted subgroup trial Stage A rejection review (6 December 2026)

**Classification:** completed bounded projected diagnostic trial reviewed; tested rigid subgroup configuration rejected, not global placement infeasibility. NOT FOR FABRICATION. Overall placement acceptance OPEN. candidate_07 remains isolated development rollback reference, not production authority.

- Pre-transaction HEAD `59a2774b5a496f84c6d0c38379bf291f968fef5c`, parent `feb5ebfc69a37fbb771b1b40b1bed6481584f56f`, working-state blob `1e9e69b7416b386c2a38449a93afd2f208997437`, branch `feature/s35b-r02-seven-control-implementation`. Prior independent CI run 47649933295/job 146083406122 at exact HEAD: 847 passed in 40.61s. Previous local checkpoint 847 passed in 53.17s. This documentation checkpoint regression: 847 passed in 50.86s. Publication evidence `S35B_R02_PH07C3C_SUBGROUP_CHECKPOINT_20261206T133520547691Z`. Independently verify resulting commit/parent/blob, remote CI and clean baseline before next substantive trial.
- Completed V2 evidence `S35B_R02_PH07C3C_TARGETED_SUBGROUP_TRIAL_V2_20261206T132447068133Z_PUBLISHED_132456176764Z`, manifest SHA-256 `01BEAAA693A751436C136EFA3193B59CCD0CD94DC5423C1E4BFADF54558E3802`, ten payloads, executed script `746578128807D6CAA38A3050516FF433AE147A8AFDF7CAEE684D319AB6ED07C4`. Original trial interrupted during JSON output after 100 positions, archive retained `S35B_R02_PH07C3C_TARGETED_SUBGROUP_TRIAL_20261206T132034176700Z`, joint ledger SHA-256 `DA536459C2E702857BAD0A9C65579D4125BEB1F239B0EACB75EB96BD6604F57C`. V2 reproduced those 100 rows exactly, local staging outside Dropbox/Git, verified all published payloads; no engineering gate change. Prior candidate PRL preference file was modified after archive seal; exact original bytes restored from identical hash-bound sibling and modified bytes preserved separately in `S35B_R02_PH07C3C_PRL_RECOVERY_20261206T132018992670Z`, manifest `26332F6BC9DFFE82F8A41C7D33F79CCD328C29159CAD055F4C906A84701AD3C1`; all 47 original payloads reauthenticated. Use disposable copies for GUI inspections, local staging and verified publication for future evidence; no mutable CAD preference writes to sealed evidence.
- Exact 2597 SCH107R rigid translations (0.5 mm grid x=132..158, y=-24.335..-0.335), 296 fixed-obstruction-clear and all 296 static TP/critical-clear. Local domains: SCH104_CORE 197/525, SCH105_CORE 38/525, bulk C4093 549/825, C4094 248/825, C5093 480/825. Only these three independently evidenced bulk caps split, C5094 remains with SCH105 core, all 42 TP anchors preserved. 292 positions have empty subgroup domain, 4 reject joint compatibility, zero solutions, four assignment nodes, zero search-bound stops. Empty domains SCH105_CORE 292, SCH104_CORE 173, C4094 3, C4093/C5093 zero (overlapping counts). Only four positions with all local domains nonempty: (141,-6.835), (140.5,-6.835), (140,-6.835), (139.5,-6.835); SCH104 domain 7/5/5/4, SCH105 one each. No shortlist, no native candidate written; no DRC/mechanical/probe/connectivity run or regression rerun during trial itself. Production PCB SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B`, reference candidate SHA-256 `1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC` unchanged.
- **Next method:** no repetition of completed rigid/coupled grids or increased node budget. Discriminate rejection cause on exact existing domains: for SCH105_CORE and SCH104_CORE separately attribute eliminated translations to fixed and SCH107R projection identities, service/edge, TP separations and named critical pad-edge nonregression, including overlapping causes. For the four nonempty-domain positions determine singleton SCH105 coordinates and exact incompatible relations against SCH104/bulk domains; distinguish projection versus TP versus named critical edges. Inspect SCH105 fixed SW501 C1/C2 tether and R510/R511/U501 paths, SCH104 TP502/R4501 etc. Exact per-edge nonregression is an additional diagnostic, not release authority; any counterfactual attribution must not be represented as acceptable placement. Only propose additional explicitly justified local subdivisions or native discrimination after causal evidence, retaining local HF bypass, feedback, named TP anchors and fixed interfaces. Do not change engineering gates or select coordinates by symmetry/scalar alone. Native DRC zero added identities/zero shorts, registered solids/services and 42 probes, byte-reversible permitted translations/markings, fresh candidate-bound guard, full regression and integrated visual review remain required before any candidate acceptance. No inference of actual 3D interference solely from projections.
- Retain PH07C3A/B accepted local geometry, eight supports, four TE columns, seven controls, H802, carrier/reinforcement/apertures, PH06C extraction, all open actual profile/tolerance/seating/harness/H901 production binding/assembly persistence/RUN/procurement BOM/independent assurance obligations. All four release permissions false. No develop merge, routing, promotion or manufacturing. Standard ChatGPT, consolidated fail-closed user-run scripts, historical evidence retained. Preserve final lean design-pack and clean-room reproducibility obligations in preceding history.

**ONE next substantive engineering transaction:** PH07C3C_CONSTRAINT_ATTRIBUTION, read-only exact cause ledger on the already tested domains; review before additional subgroup redesign or native candidate generation. PH07C3D integrated visual/placement review after qualification, then PH07D atomic successor authority trial (not production promotion).

---

## HISTORICAL — S35B-R02 PH07C3C independent rigid-body floorplan survey review (6 December 2026)

**Classification:** read-only survey diagnostic evidence reviewed; no global placement candidate qualified or selected. NOT FOR FABRICATION. Overall placement acceptance OPEN. PH07C3A/B candidate_07 remains the isolated development rollback reference, not production authority.

- Pre-transaction HEAD `feb5ebfc69a37fbb771b1b40b1bed6481584f56f`, parent `2b1f407ec314fb0f18654ea5938d3d277d4bd852`, working-state blob `5483fc9c7baf6d8b30d77a93e65022de67111d1a`, branch `feature/s35b-r02-seven-control-implementation`. Independent remote CI run 47639981395/job 146051911763 completed success at exact HEAD: 847 passed in 51.07s. Prior local publication regression 847 passed in 58.60s. This documentation checkpoint regression: 847 passed in 53.17s. Publication evidence `S35B_R02_PH07C3C_SURVEY_CHECKPOINT_20261206T123212533877Z`. Independently verify resulting commit/parent/blob, remote CI and clean local baseline before next substantive trial.
- Survey evidence (relative to established Dropbox reports root): `S35B_R02_PH07C3C_SURVEY_20261206T112348378340Z`, manifest SHA-256 `3FDDB6ED315DCC0CC534FC9EF0CBAE809A4C7C4F49A3510F0051721C0377F0DB`, seven payloads. Executed script SHA-256 `1F97BB16D023E94EC049FA64BE08FD8DC3F9F742D2F9E3A901085356A0559491`. Governed local/remote checkout, checkpoint and four prior manifests, source candidate and holds verified by user-run script. Reference candidate SHA-256 `1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC`. No PCB written, native qualification or regression rerun during survey itself. Baseline 263 footprints/665 pads, accepted analogue score reproduced; 42 exact TP anchors retained. Production PCB SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged.
- Stage electronic origin X bounding midpoints SCH101/103/107/108 L: 62/62.5/57/50 mm; R: 166/169.5/57/196.9 mm. Vertical-axis RMS midpoint deviations L 5.029599885, R 53.518151127 mm; peak-to-peak L 12.5, R 139.9 mm. Mean primary ROOT stereo same-net cross-stage endpoint distances excluding TP endpoints (L/R mm): PRE_EQ 36.968896/34.522486, POST_EQ 53.800124/153.134524, FILTERED 64.051442/62.814160, BUFFERED 59.594330/52.228392, MODE 69.457537/49.632595. SCH103R-to-SCH107R is the principal signal locality defect. Full 5680 cross-block pairs retained, of which 5610 are +17V/-17V/0VA/CHASSIS; do not optimise global aggregate rail/ground all-to-all distances as signal paths. Combined SCH101+analogue weighted baseline 21457.982866643 and asymmetry 1659.791904322; TP minimum any 3.678532316 and L/R 5.976524910 mm. These remain geometrical proxies, not routed parasitics/noise/crosstalk performance.
- Independent group sweep tested 277 states including five zero controls (272 nonzero); group refs incl. anchor-following TP: SCH101R 22, SCH103R 38, SCH107R 17, SCH104_SHARED 17, SCH105_SHARED 11. Tested per group 36/30/76/75/60 respectively. Zero nonzero projected-clear results in all groups; all zero controls pass. Fixed interfaces, 28 service masks, support/column sites, fixed gain headers incl. H112, seven controls, connectors, and outline retained. All 42 TPs stay with named actual anchors when their anchors move; TP7504 stays with fixed SW1071. Conservative XY projections only; no inference of actual 3D interference from rectangle intersections.
- Full SWEEPS review partitions increased obstacles into those owned by the five movable groups and all other stationary obstacles (incl. service and board-edge constraints). Nonzero states with no increased stationary obstruction/service/outline: SCH101R 0, SCH103R 0, SCH104_SHARED 0, SCH105_SHARED 1 (0,+4), SCH107R 1 (+140,-7.335). The two remaining states both obstruct stationary-in-this-domain SCH104 and violate 3.5 mm general TP screen (minimum 2.061553 and 0.979617 mm respectively). Thus the existing discrete grid cannot yield a nonzero all-projection-clear combination even with simultaneous whole-group translations; no need to repeat that grid. This is a bounded grid/model conclusion, not continuous infeasibility or actual native collision proof. SCH101R's only independent nonzero critical-maxima-clear state (0,-4) also violates edge/service constraints; outward rigid translation worsens input RF/series paths to fixed H201 and cannot be accepted merely to straighten axes. SCH103R fixed switch/header footprints obstruct whole-group movement; centralisation of whole SCH104 is constrained by fixed supports/control/output obstacles. SCH105 at (0,+4) does not centralise X.
- Important diagnostic counterfactual: SCH107R (+148,-15.335) mm aligns its Y translation with the left homologues and moves to right region; right POST_EQ mean 38.900046 mm (max 51.789949) vs 153.134524 (max 169.376067), right-axis RMS 16.890604 vs 53.518151 mm, combined absolute delta -276.781860 and asymmetry delta -167.758826; critical maxima and TP separation screen pass, but 26 increased projected envelope identities (10 fixed, mainly SW3502; remainder SCH104_SHARED). NOT an approved coordinate. Alternative (+140,-7.335) gives right POST_EQ mean 46.674703 and RMS 14.652389, with 51 increased projected records, no fixed obstruction, and failed TP spacing. The projected record counts are envelope pair records, not native DRC violations or unique components.
- **Next engineering method:** do not repeat whole-group independent or coupled search on same lattice. Prioritise SCH107R relocation by targeted finer rigid translation and collision-owner discrimination; allow bounded local relocation of specific obstructing SCH104/105 clusters while preserving U401/U501 feedback/decoupling geometry and exact TP anchors, then subdivide SCH107R only where supported by fixed obstacles. Keep SCH101 input RF/loading/feedback/bypass critical paths protected; investigate interface-tethered subgroups only if global benefit without regression. For SCH103 preserve local feedback/bypass and exact fixed switch terminals, consider coupled local subgroups rather than forcing full translation. Compare unchanged reference, partial and global options against signal paths, axis deviation, all named critical maxima, relative geometry, L/R and polarity, TP access, fixed mechanical/service constraints. Any diagnostic subgroup or relaxed projection envelope is not a release or gate relaxation; exact native DRC (zero added identities/zero shorts), registered nominal solids/service, 42 probe sites, byte-reversible authorised translations/markings, fresh candidate-bound logical guard and full regression required before candidate acceptance. Retain visual review and explicit evidence of trade-offs.
- Retain all PH07C3A/B accepted local geometry and its unresolved obligations as indexed immediately below. Option 2 eight supports, four TE columns, all seven controls, H802, carrier/reinforcement, apertures, PH06C nominal extraction, actual profile/tolerance/seating/harness/H901 production binding/assembly persistence/RUN/procurement BOM/independent assurance gates unchanged. All four release permissions false. No develop merge, routing or production promotion. Standard ChatGPT only, consolidated fail-closed user-run scripts; native scratch outside Dropbox; independently seal completed candidates. Preserve final lean design-pack consolidation, clean-room reproducibility, historical dead-end archive and no cleanup during qualification as recorded below.

**ONE next substantive engineering transaction:** PH07C3C targeted subgroup/global floorplan trial on authenticated candidate_07, prioritising SCH107R and obstructing shared circuitry. Use the exact reviewed survey ledger and manifest; no repeat of completed whole-group grid. First evaluate feasible rigid subgroups and fixed-obstacle constraints before candidate generation; only explicitly justified local adjustments, exact origin/reference byte proofs and all native gates before any candidate acceptance. PH07C3D integrated visual/placement review only after qualification, then PH07D atomic successor authority trial (not production promotion).

---

## HISTORICAL — S35B-R02 PH07C3A/B intermediate local analogue and test-point qualification checkpoint (6 December 2026)

**Classification:** candidate_07 scripted qualification accepted as an isolated development reference for global floorplanning. Overall placement acceptance and integrated visual review remain OPEN. NOT FOR FABRICATION. No source topology change, production PCB promotion, routing permission, freeze or manufacturing release.

- Pre-transaction HEAD `2b1f407ec314fb0f18654ea5938d3d277d4bd852`, parent `8b8c81af5831223652b39492b8cd3bee2754db7c`, prior working-state blob `3b7fee6e534086ab8a637ebbae323716f7250bb0`, branch `feature/s35b-r02-seven-control-implementation`. Guidance blob `4ffdb4d40f10b220f9a4b80c915f013fde25f956`. Prior remote CI run 47527387242/job 145696847618 independently reviewed at exact HEAD: 847 passed in 39.87s. Publication regression: 847 passed in 58.60s. Publication evidence `S35B_R02_PH07C3AB_CHECKPOINT_20261206T104221057679Z`. Verify the resulting commit, exact parent/blob, remote CI at exact HEAD and clean local baseline before PH07C3C. The current source-control commit cannot self-identify in its own committed content.
- All evidence directories below are relative to Dropbox `000_Projects/000_Audio/Shellac_Engineering_Staging/reports/`. PH07C3A V1 `S35B_R02_PH07C3_ANALOGUE_20261205T160210559075Z` manifest `5B636DD1E92A4B0AA3E825AEED76ECA86C5A9DDEFAF796138B29ABADCDF7A2B3`: six candidate trials, four locality passes, all six remove both nominated SCH104 shorts; all added DRC identities were reference-related silk overlaps or clipping. No all-gates pass. Preserve V1, not an accepted authority. V2 interrupted archive `S35B_R02_PH07C3_V2_SILK_20261205T215222891821Z` remains explicitly incomplete: candidate_06 qualified after 82 marking-search DRC calls; subsequent candidate_03 timed out. Do not retrospectively seal or resume this archive. Recovery `S35B_R02_PH07C3_V2_RECOVERY_20261206T084710233895Z` manifest `8D6A6709F3959C124B52BAE54D15DF417DE23D12C76312D25C332748B30E06E0` (41 payloads) authenticated its own candidate_06, SHA-256 `A1BC60D0F0120AEF4551232E1A3F5F72B3E6C8B7197C71087CD4BCA90BA480B4`. 136 moved registered component origins, 28 reference-field XY changes with exact byte reversal; fresh native DRC 234->99, 135 removed, zero added; 847 passed in 75.11s. Nominal represented gap 1.900 mm; zero represented intersections and increased service overlaps; 196 registered references, 75 archive objects, 42 case solids, zero actual socket solid models. Reuse accepted registration; do not repeat search, extraction or acquisition absent contrary evidence.
- PH07C3B whole-board test-point trial `S35B_R02_PH07C3_TP_CHANNEL_20261206T094334869530Z` manifest `4231D0892CD61B97C7CA16BCBA48ACF815206655A794BA5715EAA7AA44AA63E2` (133 payloads), 12 projected-qualified candidates, 39 of 42 TP origins moved per candidate, all eliminate the last short (TP503/TP506), no added non-silk DRC identities; candidate_07/10/11 have only TP9001/C90041 reference overlap. 847 passed in 73.68s. V2 `S35B_R02_PH07C3_TP_CHANNEL_V2_20261206T100723852837Z` manifest `DF32101A16B4CE4E86E37A0F32843B8C47A404171133343A499CD110BE4DF33C` (47 payloads), selects `candidate_07/ProjectShellac.kicad_pcb`, SHA-256 `1DC2A1C83B00A6C05BDBF6D40EA3C927B2CCBA2CC9B32DADBC4B3174231D34BC`, seed SHA `9347A7FDA6B2FDD08D2AF928F3B1492F7718A8172D045496D3E767958903D6CC`. TP9001 reference XY (0,-1.648)->(0,-2.0) mm only, byte-exact reversal, all origins/pads invariant from seed; no other nine seeds pursued or alternative repair needed. Full regression 847 passed in 51.44s. Open exact candidate for visual review without saving archive changes.
- Final candidate native DRC 85 (PH07C2 234->85, 149 removed identities, zero added; recovered 99->85, 14 removed, zero added). Physical shorts 9->0 from PH07C2; solder-mask bridges zero. Remaining 40 silk_over_copper, 28 silk_overlap, 10 lib_footprint_issues, 5 lib_footprint_mismatch, 2 courtyards_overlap (R909/H901 and C904/C902). 490 unrouted MST records vs PH07C2 482; placement-dependent, NOT routed. Preserve open footprint, marking, power-entry and routing defects as distinct obligations. Fresh candidate-bound successor logical guard passes KiCad 10.0.7, 621 common endpoints, 37 source-only, 14 PCB-only, 14 intentional NC, zero issues/splits/merges; source signature `174318D28E95FC01D7D79CF04E1E4D30002348207900C1E4FBC6E57EB6B60544`, contract `D8D43825E6BE5778F44E08E7B471E7C981D3AD34B4404FCEA8973B1B0FA22B42`. Guard `physical_shorts_closed=false` is logical-only scope, not a contradiction of zero native DRC shorts. Preserve R4002.1 Net-(U401A-IN-), R4502.1 Net-(U401B-IN-), R4002.2 ROOT__MONO_AVG and R4502.2 ROOT__MONO_R_LEG; no topology change. Production PCB SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged, not qualified successor.
- Local analogue weighted absolute score 34712.991173->18229.646169 (47.5% reduction), asymmetry 1474.140777 on recovered reference; SCH103/104/105/107/108 block locality all improved. TP absolute anchor distance 1486.188525->376.043967 mm (74.7% reduction); L 609.969348->108.345595, R 620.951992->114.712511; pair anchor-length mismatch 87.581192->24.989797, relative-vector mismatch 296.209114->97.944692, nearest L/R TP centre gap 4.200->5.976525 mm (TP4001/TP4501). Output POS/NEG spacing L 10.111874, R 10.569480 mm; anchor mismatch L 0.367153, R 0.295649 mm. All previous analogue metrics invariant through TP trial. Use exact named same-net anchor and audit ledgers, not rounded numbers. TP native nominal access 42/42, minimum 0.586539554 mm TP7001 vs C7502, 3 mm diameter x 10 mm probe envelope into negative Z from F.Cu Z=16.045; screening margin 0.18 mm. Not an installed access, actual probe or tolerance qualification. Electrical pad-centre distance proxies only; not routed parasitics, noise, CMRR, crosstalk or bench proof.
- Agreed TP principles: 42 bare pads (17 L, 17 R, 2 mono, 6 common); absolute electrical anchor locality first; segregate L/R, replicate relative geometry, preserve balanced POS/NEG symmetry, keep control/supply away from sensitive nodes, require physical/probe clearance, prefer uniform axis-aligned pitch within functional groups, sequential numbering subordinate to all preceding priorities. TP503 MONO_AVG and right-derived TP506 MONO_R_LEG distinct mono nodes; maintain their isolation and physical segregation. Previous six-point row proposal superseded; no repeat TP-only optimisation unless relocation or contrary evidence requires local correction. Retain 5 mm minimum L/R centre gap and nonregression against accepted reference where practicable; 10 mm preference and 3.5 mm minimum general TP spacing are diagnostic screening assumptions, not electrical performance limits.
- **User visual-review decision (6 Dec): global longitudinal channel axes are inconsistent; placement acceptance OPEN.** SCH101 L/R dominant electronic translation (104,0) mm; SCH103 33 electronic pairs (107,0); SCH107 14 electronic pairs (0,15.335) with both channels X=31..83 mm; SCH108 15 electronic pairs (146.9,0). Right SCH101 and SCH103 are drawn inward relative to SCH108R, creating an unwanted diagonal channel path. PCB centreline X=130 mm, outline X20..240/Y20..168. Illustrative bounding midpoints SCH101 L/R 61.8/165.8, SCH103 62.5/169.5, SCH108 active 50.0/196.9 mm; exact mirrored midpoint shifts +32.4/+28.0/+13.1 mm are diagnostic references, NOT approved coordinates. User agrees to investigate two parallel longitudinal channel axes, move SCH101R and SCH103R further right, move SCH107R into right region, assess shared U401 (176,122) and U501 (165,113) nearer centre if practicable. Preserve fixed mechanical/control/connector interfaces and do not translate entire blocks indiscriminately. SCH101 local placement is protected except for explicitly justified controlled global floorplan shifts; retain intra-group geometry rigidly first, preserve local pad geometry/orientation and test-point relative-to-anchor geometry wherever feasible; permitted local adjustment only with explicit rationale. Quantify complete inter-stage same-net endpoint distances and global channel-axis deviation, alongside existing intra-block maxima/weighted locality, L/R and polarity metrics; do not mistake straightness or geometric mirroring for electrical optimum. Fixed switch/header/socket/harness interfaces, local HF/RF/bypass/feedback critical distances and service constraints may limit attainable translation. Establish explicit before/after trade-offs; do not silently relax existing gates. Use actual registered-model nominal mechanical screen and service masks, full TP access screen, identity-level native DRC (zero added, zero shorts), byte-exact authorised origin/reference changes, fresh candidate-bound connectivity, full regression. Integrate visual review of whole-board distribution, test point grouping, annotation legibility, routing congestion and clearances after floorplan trial. No routing or promotion during PH07C3C/D.
- Preserve Option 2, eight supports, four TE columns, seven controls, H802, carrier/reinforcement, apertures, PH06C nominal extraction; true connector/socket/card profiles, tolerance, seating, harness, H901 production binding, assembly persistence, RUN gates, procurement BOM and independent assurance remain OPEN. All four permissions false: final_routing, layout_freeze, bom_freeze, manufacturing_release. No develop merge. Do not repeat earlier investigations without contradictory evidence. Use standard ChatGPT and fail-closed user-run consolidated scripts; native scratch outside Dropbox, seal completed candidates independently before next trial, never accept incomplete archive.
- **Agreed future finalisation policy (not authorisation to delete or release):** after closure of engineering/qualification gates, reconcile complete inventory of material artefacts with hashes and dispositions; establish one current design authority; promote a complete lean final GitHub design/qualification pack (source/spec, accepted decisions and rationale, end-design evidence, required generators/tests, manufacturing/assembly/commissioning/maintenance data), large CAD via governed LFS or controlled release asset if appropriate; independently reproduce from clean checkout without local/Dropbox dependence, validate manifest and archive recoverability; immutable release tag and explicit controlled release status only when authorised. Remove obsolete designs, rejected candidates, dead-end investigations and superseded scripts from ACTIVE final pack only when no longer needed to substantiate the final design; consolidate duplicates and residual historical evidence into controlled archive (Dropbox secondary evidence/backup). Preserve Git history; no history rewriting. Local housekeeping last, only after verified controlled copies and recoverability. No cleanup during placement qualification.

**ONE next substantive engineering transaction:** PH07C3C global channel floorplanning on authenticated candidate_07 above. Read guidance and this working state directly from GitHub; verify checkpoint parent/blob/HEAD, independent remote CI and local clean checkout before work. Begin with non-destructive footprint/anchor/mechanical free-space analysis; rigid-body translations first, compare feasible options against complete inter-stage and intra-block locality and channel axes. Retain qualified candidate as rollback reference. PH07C3D integrated visual/placement review and checkpoint only after successful global qualification; then PH07D atomic successor authority trial. No production promotion or develop merge. Do not reopen accepted analyses absent contradictory evidence.

---

## HISTORICAL — S35B-R02 PH07C2 compact SCH101 placement checkpoint (5 December 2026)

**Classification:** preferred isolated development placement accepted within bounded electrical locality and nominal represented-geometry scope. NOT FOR FABRICATION. Production PCB and source topology unchanged; no routing or release authority.

- Pre-transaction HEAD `8b8c81af5831223652b39492b8cd3bee2754db7c`, parent `2069b7d1af86e6dc0205b45961e52cf8b7ed1586`, prior working-state blob `68a0e083ffbaab7c01cd21edc5adb62921c2924d`, branch `feature/s35b-r02-seven-control-implementation`. Independent preceding GitHub Actions run 47509995544/job 145642841136 checked out this HEAD and reported 847 passed in 49.61s, success. Publication regression: 847 passed in 54.24s. Publication evidence `S35B_R02_PH07C2_CHECKPOINT_20261205T135137166985Z`. Independently verify new remote CI before PH07C3.
- PH07C2 V1 `S35B_R02_PH07C2_COMPACT_SCH101_20261205T115520706029Z` manifest `B5A9F7956975C01D3330821C1365F931AEBF83CCFB198EDCEE0677D468680E00` (268 payloads): six electrical/DRC/connectivity passes, zero nominal mechanical passes due to increased input connector body/withdrawal and socket proxy intersections; zero represented-solid collisions. V2 `S35B_R02_PH07C2_V2_SERVICE_CONSTRAINED_20261205T130946148660Z` manifest `295883FAA63106F8C3CF2F3BFCD7C9A067A8E6284C3E213B267F3CA194C19884` (320 payloads): exact retained 28 fixed connector service states imposed in projected search, moving socket envelopes follow sockets; 8/12 all trial gates pass, 847 regression passed in 167.72s. No relaxed clearance or re-registration. 196 registered components, 75 archive objects, 42 case solids; actual socket solid models absent.
- Select V2 `candidate_01/ProjectShellac.kicad_pcb` SHA-256 `98730EBF7FB430EABC601092E1FE844EB401216173F08E14795D4A37CBDA5DDA`; retain candidate_02 SHA-256 `7F6938A95BFD289E876D8107DA922AD34BBC9528A47B31D94746CC8AE8ABC1BC` as alternative (1.920 mm represented gap, HF bypass maximum 3.320 mm). Candidate 01 lowest combined score 3413.987824 and weighted asymmetry 185.651127 vs 1206.857428 (84.6% reduction); nominal minimum represented-solid gap 1.430 mm, zero represented intersections, zero reported service overlap/increases. Exact 46 translated origins, 22 L/R pairs at (104,0) mm and two shared headers H110/H111; orientations, 665 pad identities, all non-origin bytes, controls and fixed references invariant. Candidate 01 H110=(110,25), H111=(115,37), H120=(37,49), H220=(141,49) mm. Full absolute origin ledger in ORIGIN_PROOF.json, not inferred from summary. H112 PARK stationary.
- Named endpoint maximum mm baseline->selected: personality 175.609775->6.308922; load-to-input 74.263586->9.712900; HF bypass 64.064382->6.376492; high feedback 50.930635->8.748693; low feedback 33.862769->5.736256; RF return 19.631244->12.413278; RF signal 16.842894->9.913067; shared gain 79.670488->60.651461. Shared gain mean 52.132438->52.561915 mm, an acknowledged trade-off; no claim of complete gain locality. All nonshared group maxima nonincreased. Geometry proxies only, no proof of routing lengths, parasitics, CMRR, stability or noise. Bounded 1 mm translation-only search, not global optimum.
- DRC 292->234, zero added violation identities and 58 removed. 482->482 unrouted MST records; 67 added and 67 removed identities in selected candidate (placement-induced MST change, NOT routing completion). Both existing SCH104 shorts R4002.1/C4094.2 and R4502.1/R4501.2 retained and OPEN. Fresh native successor guard PASS on exact selected board, 621 common, 37 source-only, 14 PCB-only, 14 intentional NC, zero issues/splits/merges; signature `174318D28E95FC01D7D79CF04E1E4D30002348207900C1E4FBC6E57EB6B60544`, contract `D8D43825E6BE5778F44E08E7B471E7C981D3AD34B4404FCEA8973B1B0FA22B42`. Preserve intentional mono asymmetry and R4002/R4502 bindings. Production PCB SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged and explicitly not a qualified successor.
- Preserve Option 2, eight supports, four TE columns, seven controls, H802, carrier/reinforcement, apertures, PH06C nominal extraction and SCH101 selected placement. Exact connector/socket/card profiles, tolerance, seating, harness, H901 production binding, assembly persistence, RUN gates, procurement BOM and independent assurance remain OPEN. All four holds false: final_routing, layout_freeze, bom_freeze, manufacturing_release. No develop merge or production promotion.

**ONE next substantive engineering transaction:** PH07C3 on authenticated V2 candidate_01, prioritise remaining analogue blocks' feedback, decoupling, RF and L/R locality, explicitly eliminate two SCH104 physical shorts without changing topology. Retain SCH101 placement unless contradictory evidence mandates review. Compare identity-level native DRC, mandatory fresh successor guard bound to specific candidate SHA, nominal registered-solid and service-envelope screen. Then PH07D atomic successor authority trial only. No repeated registration, extraction, OEM acquisition or accepted investigations without contradictory evidence.

---

## HISTORICAL — S35B-R02 PH07C1B successor connectivity guard checkpoint (5 December 2026)

**Classification:** permanent logical successor guard and regression source installed on the feature branch only, subject to independent checkpoint CI verification. Preferred PH07C1 corrected development board remains NOT FOR FABRICATION. No production PCB change, schematic topology change, routing or release authority.

- Pre-transaction HEAD `2069b7d1af86e6dc0205b45961e52cf8b7ed1586`, parent `070e2c3d0735790c5d874f9b88500ad196d4b207`; branch `feature/s35b-r02-seven-control-implementation`; prior working-state blob `ccf00f068039c196a1e0e6005ed7f52c5bbf364a`. Prior remote CI run 47504139297/job 145624512389 independently reviewed: 821 passed in 39.10s. This checkpoint requires independent remote CI verification before PH07C2.
- PH07C1B trial evidence `Shellac_Engineering_Staging/reports/S35B_R02_PH07C1B_CONNECTIVITY_GUARD_20261205T100301003724Z`; manifest SHA-256 `C08A5047064724564424040941EBC245CDC7035A7F93FC73C88720D7A0C826B9`. Five exact trial source files authenticated by manifest and candidate-scope ledger. Trial 26 focused tests, 847 full tests in 81.41s, eight actual native-file negative controls. Publication regression: 847 passed in 69.88s (0:01:09). Publication evidence directory: `S35B_R02_PH07C1B_CHECKPOINT_V3_20261205T103217312826Z`.
- Production PCB SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged and explicitly rejected by successor guard. Preferred corrected development candidate `29B4D1E1D2BC05B3EF197148594CC239D5D073D47D4F072F5A6981C363C57CBF` passes fresh generated native XML with KiCad 10.0.7: 621 common endpoints, 37 source-only, 14 PCB-only, 14 intentional NC, zero splits/merges and zero issues. Source signature `174318D28E95FC01D7D79CF04E1E4D30002348207900C1E4FBC6E57EB6B60544`; contract SHA-256 `D8D43825E6BE5778F44E08E7B471E7C981D3AD34B4404FCEA8973B1B0FA22B42`.
- Installed `generator/layout/successor_connectivity.py`, versioned contract `generator/layout/s35b_r02_successor_connectivity.json`, native pipeline entry point `qualify_successor_candidate`, fixture `tests/fixtures/s35b_r02_ph07c1_connectivity.json`, and `tests/test_s35b_r02_successor_connectivity.py`. CI projection tests are not native DRC or fresh KiCad export. The native gate is explicit, not automatically invoked by arbitrary PCB edits; every successor acceptance transaction (including PH07C2/C3 and PH07D) must call it with fresh generated XML and authenticate the specific candidate hash. PH07D must make failure fatal before atomic successor authority acceptance. No claim that existing production passes. Legitimate source/terminal changes require deliberate contract review, not automatic regeneration.
- Preserve R4002.1 -> Net-(U401A-IN-), R4502.1 -> Net-(U401B-IN-), R4002.2 -> ROOT__MONO_AVG and R4502.2 -> ROOT__MONO_R_LEG. Negative controls reject left/right omissions, crossed assignment, lost asymmetry, NC assignment, retention-pad assignment, unreviewed alias and removed pad. Two PH07C1 SCH104 physical shorts R4002.1/C4094.2 and R4502.1/R4501.2 remain OPEN; logical parity is not physical connectivity or DRC closure. No global DRC relaxation.
- Preserve all PH07B locality findings, Option 2, eight supports, four TE columns, seven controls, H802, carrier/reinforcement, apertures and PH06C nominal extraction. Exact profiles, tolerances, seating, harness, H901 production binding, assembly persistence, RUN gates, procurement BOM and independent assurance remain OPEN. All four holds false: final_routing, layout_freeze, bom_freeze, manufacturing_release. No develop merge or production promotion.

**ONE next substantive engineering transaction:** after independent remote CI verification, PH07C2 compact SCH101 placement on the authenticated PH07C1 corrected development PCB. Prioritise RF/loading/personality/feedback/gain/decoupling locality, replicated L/R placement and applicable within-channel +/- symmetry. Preserve source topology, mechanical decisions and exact connectivity; run fresh successor guard and native DRC, compare identity-level deltas. PH07C3 remaining analogue locality and two SCH104 shorts, then PH07D atomic successor authority trial only. Do not repeat completed registration/extraction/acquisition without contradictory evidence.

---

## HISTORICAL — S35B-R02 PH07C1 connectivity trial checkpoint (5 December 2026)

**Classification:** PH07C1 two-endpoint electrical trial ACCEPTED as preferred
corrected development baseline only. NOT FOR FABRICATION. Existing native DRC
shorts, unrouted connections, permanent parity guard and other release gates OPEN.

- Pre-checkpoint HEAD `070e2c3d0735790c5d874f9b88500ad196d4b207`, parent
  `a9c83644a65e5f0bf575ec1f33276325a3d07927`, branch
  `feature/s35b-r02-seven-control-implementation`; working-state blob
  `15c3b9452b448703a053e4dc9d0a0cef4579a684`. Production PCB SHA-256
  `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged.
  PH07B checkpoint remote CI 47451360685/job 145453670759: 821 passed in 50.53s
  independently verified. PH07C1 local 821 passed in 74.45s; new checkpoint CI
  must be verified independently before next substantive engineering transaction.
- PH07C1 archive `Shellac_Engineering_Staging/reports/
  S35B_R02_PH07C1_CONNECTIVITY_20261205T005836367535Z`; manifest
  `3DAF5553E001C6FFFEBE4A30BCE10314C6CDDA1D4D5308DDE1BA5D10E974AAC7` (20 payloads).
  Prior paired board `04061CC066B21E7E4021E81332A5970BA253C0A88BA4E255C13ED68055FC8922`;
  preferred corrected candidate `29B4D1E1D2BC05B3EF197148594CC239D5D073D47D4F072F5A6981C363C57CBF`.
  Only R4002.1 unconnected -> Net-(U401A-IN-) and R4502.1 unconnected ->
  Net-(U401B-IN-) changed. 665 pad identities/geometries and all other bytes
  preserved. Actual-candidate omission, crossed-net and unrelated-byte negative
  controls passed. 621 common endpoints, source-bound PCB-unbound 2 -> 0,
  zero source net splits/PCB net merges. Not full product parity certification.
- Raw native DRC strict identity gate FALSE: 292 -> 292, two removed and two
  added shorting_items records. Review accepts only these exact description
  changes, NOT the physical shorts. Each added record has identical UUIDs,
  coordinates, type and severity to its removed record, and the exact two
  source-authorised net-name substitutions explain the descriptions.
  R4002.1/C4094.2: 54e7ba1a-2211-43e8-b524-37841fbfeacf /
  f944cb14-fc9e-4bbf-a111-e78a1ffeac66; amplifier output to -17V.
  R4502.1/R4501.2: 5b4cfc06-dacc-40ec-a7bc-2cd230cc613d /
  8b3a4700-a4fd-48f2-aa53-ff5c4650abaa; output to BUFFERED_R (100R bypass).
  Both existing physical shorts remain fabrication blockers; resolve in SCH104
  corrective placement. No global DRC relaxation. Unconnected 480 -> 482:
  replace U401.2/R4001.1 edge with U401.2/R4002.1 and R4002.1/R4001.1;
  add R4501.1/R4502.1. All changed edges confined to the two corrected nets.
  No routing attempted or authorised.
- Live final_gain.py blob 2514133b1a6bf884b8b3a03928493f3c8d921915
  already connects both summing branches correctly. Native PCB production
  has BOTH pads of R4002/R4502 unconnected; PH02 native migration only
  corrected pad 2 of each. Archived source netlist and current builder agree.
  Native placement pipeline blob eee3acea77654d4c6a33f6d8ee67d9229484a5bb
  assigns KiCad ownership of PCB nets; generator owns placement intent.
  Native audit blob 505c9d0648ae662d6e75b9b2c8f57bca28fc8fb8 is structural
  and not comprehensive source-to-PCB parity. No evidence justifies altering
  schematic topology. Historical origin of stale assignment not established.
  Permanent successor parity guard, regression tests and mandatory integration
  remain OPEN; do not make production tests falsely green by accepting stale
  net assignments as valid. Preserve intentional MONO_AVG/MONO_R_LEG distinction.
- Exception ledger: 37 source-only endpoints are explicitly excluded from
  board and have empty footprint fields: seven hierarchy anchors, 17 panel
  connector terminals, four LED terminals, two power-source symbols and seven
  logical UI-control symbols. 14 PCB-only named pads all have no net: eight
  connector retention pads and six unused OPA1655 terminals. Four board-only
  mounting holes retained. These are explained absence categories, not full
  physical qualification; retain harness/panel bond, terminal/NC physical
  validation, H901 binding and shared-switch authority reconciliation gates.
- PH07B locality findings retained. No coordinate selected or modified here.
  Preserve Option 2, eight supports, four TE columns, seven controls, H802,
  carrier/reinforcement, apertures and PH06C nominal extraction. Exact profiles,
  tolerance, seating, harness, H901 production binding, assembly persistence,
  RUN gates and procurement BOM OPEN. All four holds false: final_routing,
  layout_freeze, bom_freeze, manufacturing_release. No develop merge/promotion.

**ONE next substantive engineering transaction:** PH07C1B permanent successor
source/PCB parity guard and negative regression controls. Require corrected
mono binding and correct distinct destination nets; verify exact allowed
non-board/NC exception identities, fail on unexpected endpoint omissions or
net splits/merges. Establish explicit successor candidate gate without
pretending the unchanged production PCB passes it. Then PH07C2 compact SCH101
RF/loading/personality/feedback/gain/decoupling placement; PH07C3 remaining
analogue locality, including the two SCH104 shorts; PH07D atomic successor
trial, not promotion. Do not repeat prior registration/extraction/acquisition.

---

## HISTORICAL — S35B-R02 PH07B whole-board audit checkpoint (4 December 2026)

**Classification:** PH07B diagnostic ledger ACCEPTED, electrical source/PCB parity
and locality qualification OPEN. NOT FOR FABRICATION. No new design authority,
production placement, routing or release authorised.

- Pre-checkpoint HEAD `a9c83644a65e5f0bf575ec1f33276325a3d07927`, parent
  `6f47de384d3b93e293e283e5f1b6cfe94cd701c4`, branch
  `feature/s35b-r02-seven-control-implementation`; prior working-state blob
  `14037f28d8da860557a4032431a925c2bd917d3d`. Production PCB SHA-256
  `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged.
  PH07A checkpoint remote CI run 47442561997/job 145423774524: 821 passed in
  40.88s independently verified. PH07B local 821 passed in 47.85s.
  Checkpoint regression archived separately; new remote CI to be verified.
- PH07B evidence `Shellac_Engineering_Staging/reports/
  S35B_R02_PH07B_WHOLE_BOARD_SYMMETRY_20261204T230755877867Z`, manifest
  `056E7D318733C0F261FF0B397E611236DDA2C478E7BA3C80F21B178680415D26` (11 payloads).
  Unchanged PH07A paired-left development board SHA-256
  `04061CC066B21E7E4021E81332A5970BA253C0A88BA4E255C13ED68055FC8922`.
  263 footprints, 665 pads, 109 pairs, 45 shared/unpaired, zero unclassified.
  All 109 match normalised source value, source footprint, local pad geometry,
  orientation and layer, and projected paired-endpoint partitions. 43 flags are
  Function/Logical Function descriptions including intended asymmetric mono legs;
  no differing component values or footprints identified. This is not complete
  graph isomorphism, shared-terminal or procurement BOM certification.
- Dominant placement offsets: SCH101 16/23 (104,0), six (68.43,0), one (11.2,0);
  SCH103 38/40 (107,0), two (108,0); SCH107 18/18 (0,15.335); SCH108 15/20
  (146.9,0) with five exceptions including connectors/test points. SCH104 four
  pairs and SCH105 four pairs have mixed offsets in shared circuitry.
- Source parity: 621 common endpoints; 23 source-only refs/37 endpoints and
  four PCB-only mounting-hole refs/14 PCB-only endpoints (connector mechanical
  pads and OPA1655 unused pins). Explicit per-item disposition still required.
  Two source-bound PCB-unbound endpoints: R4002.1 must bind to
  `Net-(U401A-IN-)` (U401.1/.2), R4502.1 to `Net-(U401B-IN-)` (U401.6/.7).
  Currently singleton unconnected names. No other such endpoints found. No net
  split/merge among remaining bound common endpoints; the partition check
  excludes unbound pads and therefore does NOT exonerate the two defects.
  AE-045 interim review corroborates 4.7k mono branches taken before 100R
  isolation; consult live source/authority before correction. Preserve intentional
  MONO_AVG vs MONO_R_LEG distinction, existing physical TE map and all other nets.
  Correct candidate and responsible source/generator contract with negative
  regression controls before production promotion. Existing 821 tests miss defect.
- SCH101 HF bypass rail pad to assigned op-amp rail pin L/R mm: C191/291
  4.588766/31.848288; C192/292 15.126576/20.536431; C193/293
  3.984163/39.367426; C194/294 28.702566/64.064382. Locality poor even
  on some left-channel paths. Prior service-proxy issues C291-293 retained.
- SCH101 personality sockets C102.2/H120.2 vs C202.2/H220.2 =
  175.609775/82.955078 mm; POS C101.1/H120.1 vs C201.1/H220.1 =
  160.391675/67.593975 mm. Loading resistors to input amp pins POS
  39.310181/74.263586 mm, NEG 37.764921/72.837323 mm. RF CHASSIS
  returns POS 19.631244 mm vs NEG 6.337977 mm in each channel; equality L/R
  is not +/- symmetry. R112/R212 to PLUS_FB amp input 33.862769 mm vs
  R122/R222 MINUS_FB 21.816502 mm. Shared LOW header NEG disparity
  79.670488/24.507947 mm. All distances Euclidean pad centres only;
  no routed length, loop area, parasitic, CMRR or stability proof.
- Prioritise source connectivity correction first, then compact coupled SCH101
  RF/loading/personality, feedback/gain and local decoupling clusters. Preserve
  local circuit topology, exact pad mapping, matched +/- and L/R parasitics;
  do not blindly reproduce poor absolute locality or move service interfaces
  without assessing exact-profile gates. No new coordinates selected.
  Other blocks need named absolute feedback/decoupling/RF endpoint review;
  dominant translations alone do not establish adequate layout.
- Preserve Option 2 selected-next, eight supports, four TE columns/spider,
  seven centres, H802, carrier/reinforcement, apertures, PH06C nominal extraction
  and historical SR-040, AE-076B, G3-OUT-007, PH06B contract. Exact profiles,
  tolerances, seating, harness/strain relief/isolation, H901 production binding,
  full assembly persistence, RUN gates and procurement BOM remain OPEN.
  All four holds false: final_routing, layout_freeze, bom_freeze,
  manufacturing_release. No develop merge or production promotion.

**ONE next substantive engineering transaction:** PH07C1 isolated source/PCB
parity reconciliation for R4002.1/R4502.1 and disposition of remaining endpoint
exceptions, using authenticated paired-left candidate and current source.
Determine generator ownership, correct only proven defects in a staged trial,
verify exact connectivity partition and native DRC delta, and add negative
controls. Preserve existing intentional mono branch asymmetry and all other
nets. Subsequently PH07C2 compact SCH101 locality/symmetry placement review,
then remaining blocks and PH07D atomic successor authority trial. No repeat
of completed registration, extraction or OEM acquisition without contradiction.

---

## HISTORICAL — S35B-R02 PH07A nominal SCH101 symmetry checkpoint (4 December 2026)

**Classification:** PH07A isolated nominal comparison ACCEPTED; paired-left
preferred development candidate, fixed-left retained alternative. NOT FOR FABRICATION.
Whole-board symmetry/locality assurance OPEN; no production/authority promotion.

- Governed pre-checkpoint HEAD `6f47de384d3b93e293e283e5f1b6cfe94cd701c4`, parent
  `0f58fc3dc236d0dec8b47d890f49228dc148e42b`, branch
  `feature/s35b-r02-seven-control-implementation`; prior working-state blob
  `c57a8e33e7d505d3bec1069cce65c312f484cbf1`. Production PCB SHA-256
  `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged.
  Independent remote CI run 47409522280/job 145308967503: 821 passed in 39.40s.
  PH07A local 821 passed in 78.22s. Checkpoint regression archived separately;
  verify new remote CI independently before next material transaction.
- PH07A evidence `Shellac_Engineering_Staging/reports/
  S35B_R02_PH07A_SCH101_SYMMETRY_20261204T224220820894Z`, manifest SHA-256
  `2F9146ED3CA1F10702A08D197995A566F3501C67B490767EB6FD394194ECF79A` (20 payloads).
  Fixed candidate is PH06F 02 SHA-256
  `400B07E478DF9745DC205F231AC00B2B5BFE4188EA69FEB3A71B03904FF1172C`;
  paired-left SHA-256 `04061CC066B21E7E4021E81332A5970BA253C0A88BA4E255C13ED68055FC8922`.
  Exact origin-only scope R112 (-0.5,-0.5) to (102.48,30.867), R114 (0,3.5)
  to (119.38,34.867) mm. 665 pad UUID/net/layer/size/drill identities invariant;
  all non-origin bytes invariant. Both native DRC 292, unconnected 480, zero
  added/removed identities. Existing errors and unrouted connections remain OPEN.
- Native 196 registered-solid reuse; seven target refs evaluated, zero positive
  intersections or increased diagnostic service proxy interference. R112 nearest
  represented-solid gap 4.533 -> 5.033 mm; R114 5.630431 -> 2.606866 mm to C294.
  R212 5.033, R214 6.285466 mm unchanged. Substrate excluded; exact profiles,
  tolerance, seating, complete assembly persistence and physical gates OPEN.
- Local feedback homologues R112/R212, R114/R214 restored to (104,0) mm
  translation; all matched local feedback anchors equal to numerical precision.
  R112 PLUS_FB to U101.2 = 33.862769 mm; R114 PLUS_FB to U101.2 = 50.930635 mm;
  locality itself remains to be reviewed, not validated by symmetry. Shared H110
  R112.1/H110.2 vs R212.1/H110.6 = 71.943067/32.683001 mm; H111 R114.2/H111.1
  vs R214.2/H111.5 = 61.929346/42.195942 mm. Shared header parasitic equivalence OPEN.
- C102/C202 CHASSIS-to-local-input connector endpoint 5.068926 -> 6.337977 mm
  each, unchanged by PH07A. Signal pad to homologous R105/R205 = 3.173745/36.095212
  mm; H120.3/H220.3 = 173.189341/80.676661 mm. Significant asymmetric cartridge
  loading branch geometry. These are Euclidean pad-centre distances, NOT routed
  length, capacitance, loop-area or impedance evidence. R909 sole intended bond.
- Preliminary PH02 archived snapshot SCH101 screen: 23 corresponding reference
  pairs, matching normalised pad connectivity, local pad geometry and layers;
  20 identical value strings, three channel-labelled equivalents. 16 pairs have
  (104,0) mm translation, six (C191-194/C291-294, R104/204, R105/205) have
  (68.43,0) mm, H120/H220 (11.2,0) mm. This is an initial archive-based screen,
  not a complete BOM, schematic or parasitic audit. Decoupling locality and
  both L/R and within-balanced-channel +/- matching need explicit review.
- User raised concern about nonduplicated L/R physical layout. Proposed design
  principle: translated replicated analogue blocks by default, justified deviations
  only; preserve electrical equivalence, RF return, local decoupling and matching.
  Record as engineering review criterion, not silently installed design authority.
  No assumption that geometric matching alone proves acceptable performance.
- Preserve selected-next Option 2, eight supports, four TE columns/spider, seven
  centres, H802, carrier/reinforcement, apertures, PH06C nominal extraction and
  historical SR-040, AE-076B, G3-OUT-007, PH06B contract. Exact profiles, tolerances,
  seating, harness/strain relief/isolation, H901 production binding, complete
  assembly persistence, electrical RUN gates and successor authority remain OPEN.
  All four holds false: final_routing, layout_freeze, bom_freeze, manufacturing_release.
  No develop merge, production promotion, rerouting or evidence deletion.

**ONE next substantive engineering transaction:** PH07B read-only whole-board
L/R symmetry and locality audit on authenticated paired-left development candidate,
with explicit shared/unpaired and within-channel +/- ledger. Compare authoritative
schematic/component specifications, native connectivity, local pad geometry,
orientation, placement offsets and endpoint/decoupling/RF/feedback locality;
identify mechanically justified deviations and priority defects. No blanket
relocations or general placement search until the ledger is reviewed. Then PH07C
bounded corrective work and PH07D atomic successor authority trial, not promotion.
Retain existing mechanical decisions and completed registration/acquisition/extraction.

---

## HISTORICAL — S35B-R02 PH06E/F nominal corrective placement checkpoint (4 December 2026)

**Classification:** PH06E/F corrective placement and marking evidence ACCEPTED within
nominal model scope; candidate 02 preferred selected-next, candidate 06 retained
alternative. NOT FOR FABRICATION. No production placement, authority supersession,
routing, layout/BOM freeze or manufacturing release authorised.

- Source baseline `0f58fc3dc236d0dec8b47d890f49228dc148e42b`, parent
  `712df53ce75ca381592cf1233f5f8f678e72440a`, branch
  `feature/s35b-r02-seven-control-implementation`; prior working-state blob
  `d79ca165c99b8b0fd44aade7636cbf3fd92f1e0d`. Production PCB SHA-256
  `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged.
  Baseline remote CI run 47349257302/job 145097069582: 821 passed in 44.99s.
  PH06E local 821 passed in 43.76s; PH06F local 821 passed in 82.36s.
  Checkpoint local regression: 821 passed (archive log); new CI to be independently checked.
- PH06E V1 failed closed on confusion between archived original and candidate
  KiCad project hash pins; V2 corrected both identities using the original
  PH02 report, without modifying archive evidence. V2 authenticated 263 footprints,
  665 pad geometries/nets and 256 registration poses. Individual screens passed
  H112 290/1256; C102/C202 167/796; R212 389/796; R214 453/796.
  All 12 joint candidates removed 28 native error records, introduced no errors,
  retained all 480 unconnected identities; strict gate initially rejected 6–8
  new silk warnings per candidate. PH06F screened all 12 against 196 registered
  solids and corrected only H112/H120/R214 reference-property local XY tokens.
- Both final candidates: 349 -> 292 DRC records, 57 removed, zero new identities;
  nine shorting records, six clearances, four courtyard overlaps, nine solder
  mask bridges, two hole-to-hole warnings, 12 silk overlap and 15 silk-over-copper
  warnings removed. Unconnected identities 480 -> 480, no additions/removals.
  Existing unrelated DRC and unrouted connections OPEN. No DRC rules relaxed.
- Preferred candidate 02 origins mm: H112 (170.96,43.30), C102 (35.35,38.85),
  C202 (139.35,38.85), R212 (206.48,30.867), R214 (223.38,34.867).
  Candidate 06 differs only H112 X169.96; equal strict DRC and native minimum
  clearance. Prefer 02 for alignment with H110 and lower total displacement.
  Final reference local XY mm: H112 (1.27,10.6), H120 (-3.3,1.27), R214 (0,1.65).
  Reference visibility, angle, layer, font, UUID, all non-reference bytes invariant
  relative to PH06E candidate; only five footprint origins differ from PH02.
  Candidate 02 PCB SHA-256 `400B07E478DF9745DC205F231AC00B2B5BFE4188EA69FEB3A71B03904FF1172C`;
  candidate 06 `63DC197341CB8ADC560D54651E8994444DDCD535B743EEF81222FBBAF4496982`.
- Native nearest represented-solid distances mm for both: H112/H110 1.040,
  C102/R105 1.925, C202/R202 2.758, R212/R223 5.033, R214/R224 6.285466.
  Zero positive intersections and zero evaluated service-proxy common volume
  for these five moved components. H110/H112 baseline 39.701633 mm3 overlap
  eliminated. Substrate excluded from solid collision (historical hole locations);
  drill persistence, exact hardware, tolerance and continuous service OPEN.
- Candidate 02 conservative projection margins: C102/C202 Molex restricted
  region +1.558 mm; pad/drill enclosing-circle +0.163851 mm (0.15 screen only,
  not the native 0.2 mm rule). Native DRC accepted; actual tolerance margin OPEN.
  R212/H120 +0.555 and R214/H220 +0.897 mm profile gaps. H112 pad circle
  +1.527918 mm. Exact mated profiles, seating, MNT shunt extraction and latch/wire
  envelopes remain OPEN. Preserve all other components unless evidence supports change.
- C102/C202 identical translations; CHASSIS endpoint proxy 5.068926 -> 6.337977
  mm on both channels (+1.269051); not actual routing or RF parasitic proof.
  R112/R114 fixed; R212/R214 moved independently; mirrored translation counterfactual
  R112 (-0.5,-0.5), R114 (0,3.5) passed conservative geometric screen only.
  Resolve physical feedback symmetry and route locality before PH07; no left-side
  change yet approved. Retain gain pairing, inactive PARK safe default, diagonal
  personality POS/NEG mapping, RF/decoupling intent.
- Preserve Option 2 selected-next, eight supports, four TE columns/spider,
  seven control centres, H802 (148.100001,125.7291), carrier/reinforcement,
  apertures and PH06C nominal extraction. Production interim four-hole PCB
  and historical SR-040, AE-076B, G3-OUT-007, PH06B contract unchanged.
  H901 production binding, exact mated profiles, NR01/UB226/TE seating and mapping,
  M3 effective engagement/load, rail tolerances, harness/strain relief/isolation,
  full assembly persistence and electrical RUN gates remain OPEN.
- Evidence under `Shellac_Engineering_Staging/reports`:
  `S35B_R02_PH06E_CORRECTIVE_PLACEMENT_20261204T172934251986Z` manifest
  `B1634341C4D567B7C49517B5111F598A01D4F964D22EA317533A8193A4BDDFA9` (90 payloads);
  `S35B_R02_PH06F_MARKING_AND_NATIVE_20261204T182944796522Z` manifest
  `98DB10DC743824C70E70CED21DA6F5615DBA4D178B9B0726D52073EB7E28E4DE` (24 payloads).
  Both evidence manifests and payloads authenticated during checkpoint; candidate
  DRC identity delta and byte invariance independently reconstructed from archives.
  PH07_SUCCESSOR_AUTHORITY_DRAFT.json remains draft, not authority.
- All four holds false: final_routing, layout_freeze, bom_freeze, manufacturing_release.
  No develop merge or deletion of old scripts/evidence.

**ONE next substantive engineering transaction:** isolated PH07 authority-readiness
and SCH101 placement review using preferred candidate 02. First resolve feedback
symmetry by comparing fixed-left versus paired R112/R114 translations with strict
native DRC, registered-solid geometry, gain/loading topology and quantified locality;
assess C102/C202 RF return/locality and exact profile/tolerance limitations without
repeating prior registration, mechanical extraction or corrective search. Prepare
atomic successor authority/spec/manifest/index/generator/native board/audit/tests and
blocker reconciliation in a staged trial, not promotion. Do not silently supersede
historical authority or close physical qualification; keep all four holds false.

---

## HISTORICAL — S35B-R02 PH06D drawing profile and corrective placement checkpoint (4 December 2026)

**Classification:** drawing-profile diagnostic evidence ACCEPTED; identity gate CLOSED;
corrective placement, exact profile and physical qualification OPEN. NOT FOR FABRICATION.
No mechanical authority supersession, routing, production migration or release.

- Baseline `712df53ce75ca381592cf1233f5f8f678e72440a`, parent `c7d6a73d98d42a596e577d40f9499c3a743826b2`, branch `feature/s35b-r02-seven-control-implementation`;
  prior working-state blob `64ab96041c4277a3cf4a91d4b0ec4743371fe18f`. Production PCB SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged.
- Prior checkpoint independent remote CI run 47321400795/job 145001518547:
  821 passed in 39.23s at the exact baseline commit. Profile screen local 821 passed
  in 44.61s; checkpoint local regression: 821 passed in 46.33s. New CI to be independently checked.
- Preserve Option 2 selected-next (not implemented), 220 x 148 interim board,
  eight supports, four independent TE columns/spider, seven centres, H802,
  carrier/reinforcement and apertures, and PH06C bidirectional nominal extraction.
  Preserve historical SR-040, AE-076B, G3-OUT-007 and PH06B interim contract.
- V2 native component identities 196/196, including all ten target identities,
  remain accepted; no reexport or registration repeated. H901 production binding OPEN.
- Drawing screen used registered F.Cu component AABBs, not exact hardware solids.
  Samtec SLW-1XX-01-X-X Rev X: 4.95 mm reference double-row width (5.59 is CES),
  5.08 +/- 0.25 mm length, 4.57 mm reference height, 2.54 pitch;
  insertion 2.16..2.92 mm. Centred nominal footprint projection gives
  H120/R212 +0.055 mm lateral gap; H220/R214 -1.805 mm projected overlap.
  Neither qualified to tolerance. Socket underside/relief, seating, card outline,
  engagement and clearance remain open. Preserve diagonal POS/NEG pad map.
- Molex 5055780002-SD PSD 000 Rev A nominal restricted region 10.6 x 8.1 mm
  three-way; 8.6 x 8.1 two-way. H101/C102 and H201/C202 nominal encroachment
  0.192 mm (header nominal gap +0.108, width-only tolerance overlap 0.042).
  Reconstructed nail-centre axial datum not certified; restricted-area projection
  not actual solid collision. C291 nominal restricted-area gap +0.2871 mm.
  H801/H802 no nominal header-area hits; actual seated and service profiles OPEN.
  Prior conditional receptacle lateral exclusion of C102/C202 is not sufficient.
  Application spec 5055700001 PS A03 Rev F requires full latch release and axial
  withdrawal; numerical stroke not established. Do not assume 12 mm sweep is required.
  C101/C201, C291/C292/C293 and C905 withdrawal concerns remain open.
- Confirmed gain placement blocker: H110 LOW (170.96,32.10) and H112 PARK
  (170.96,39.30) have 2.96 mm nominal TSW body overlap along 10.16 mm axis.
  H110.7/H112.1 and H110.8/H112.2 have distinct nets, 0.42 mm pad centre distance
  and 1.28 mm inscribed copper-circle overlap (1.7 mm lands). H110/H111 and
  H111/H112 have no mutual body or pad overlap in this screen. H112 is preferred
  relocation candidate (inactive PARK); preserve LOW/HIGH pin pairing, safe default
  and retain all three headers. No new coordinate selected or production move authorised.
  Exact MNT-104-BK-G profile/extraction grip remain open. Existing 821 tests do not
  catch this placement defect; add explicit geometry/DRC tests and negative controls.
- NR01 1.0 mm nominal drill/crimp and orientation witnesses, UB226 seat/latch,
  TE keyed seating/O-ring and effective engagement, M3 depth/runout/head/torque/load,
  harness insulation/strain relief and isolation (R909 sole intended bond),
  full assembly persistence and continuous extraction/rail tolerances all remain OPEN.
  No repeated OEM acquisition or H901/PH05C/PH06B/PH06C investigations absent new evidence.
- Initial profile checkpoint stopped at input-ledger comparison before any repository
  change: Python tuples had been serialised as JSON arrays. V2 reconstructs these
  as lists and retains strict ledger equality and all original hash checks.
- Evidence root Shellac_Engineering_Staging/reports:
  `S35B_R02_PH06D_PROFILE_SCREEN_20261204T123318262970Z` manifest SHA-256 `8C03B31627A2CD6B4AB31327D05152151A94846B648A5402613639EE7D4183BF` (five payloads);
  profile results `D52F7337E25ABE01B6B56C37E3434D6D5711DABF5BBDB3BE38FE4C52D38FD8FF`.
  `S35B_R02_PH06D_IDENTITY_CHECKPOINT_20261204T110032955217Z` manifest `C873F190F4B5779B005BC5C188C5F40DF2867E3241EEC61305D3D4921687FCB0`; V1 `S35B_R02_PH06D_TARGETED_DISCRIMINATION_20261203T152942148497Z` manifest `3C046D42FDFCB0D9F478390C302C00724B00237A604D8622C549AFE169F4698B`;
  V2 `S35B_R02_PH06D_V2_REGISTERED_REUSE_20261203T154015058364Z` manifest `79628C8C7CC91B2FFECA608D5E7EE9E0497ED7F29475C409232AA9510FFCCA9E`. `S35B_R02_PH06D_PROFILE_CHECKPOINT_20261204T135848506108Z` is this checkpoint archive.
  All four holds remain false: final_routing, layout_freeze, bom_freeze,
  manufacturing_release. No H901 production binding or develop merge.

**ONE next substantive engineering transaction:** isolated corrective placement
and authority-readiness trial (NOT promotion). Screen H112 relocation and symmetric
C102/C202 corrections, R212/R214 socket-clearance alternatives; first assess the
whole registered population, exact copper/drill geometry, net and footprint invariance,
board edges/supports/controls/service envelopes. Preserve RF/decoupling locality and
paired channel behaviour; no unsupported relocation of C101/C201, C291/C292/C293 or
C905. Produce quantified candidate margins, native DRC baseline/candidate comparison,
negative controls, and explicit exact-profile/physical gates. Retain prior selected
mechanics; consolidate successor authority/spec/manifest/decision index/generator and
blocker updates for PH07, not silent promotion. No production modifications without
reviewed evidence; all four holds remain intact.

---

## HISTORICAL — S35B-R02 PH06D native component identity checkpoint (3 December 2026)

**Classification:** Native component identity gate CLOSED; interface profile
and physical qualification OPEN. PH06D and PH06 overall remain OPEN.
NOT FOR FABRICATION. No design authority supersession or production migration.

- Source baseline `c7d6a73d98d42a596e577d40f9499c3a743826b2`, parent `97ef71b8529bdf17eeff0ecd9d0a24dc368b9384`,
  branch `feature/s35b-r02-seven-control-implementation`. Production PCB SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged.
- PH06C remote CI run 47136619208/job 144360342649 independently verified:
  821 passed in 43.81s, zero failures. PH06D V1 local 821 passed in 50.67s;
  V2 local 821 passed in 72.63s (0:01:12). Checkpoint local regression: 821 passed in 61.29s (0:01:01).
  New remote CI must be independently verified after publication.
- Implemented interim four-hole 220 x 148 PCB and historical SR-040,
  G3-OUT-007 Rev A0, AE-076B and PH06B interim contract remain distinct from
  selected-next Option 2. Preserve all eight selected supports, four TE
  columns/spider, seven centres, H802, 240 x 199 x 1.5 mm carrier,
  230 x 199 x 2 mm reinforcement, 13 mm NR01 and 16.5 mm UB226 apertures,
  and PH06C bidirectional nominal extraction. No relocation or authority
  supersession justified by identity evidence alone.
- V1 exported/imported all 196 reference-filtered components, zero export
  errors; all ten identity matches failed because the historical assembly
  frame transform was omitted. Retain V1 evidence, do not repeat exports.
- V2 reused all 196 authenticated exports, no reexport. Independently
  established PH06B transform: X rotation +180 degrees then translation
  (0,0,17.555) mm; historical export bearing Z15.960 mm is not the
  development substrate bearing Z16.045 mm. C191/H110/U101 independent
  non-target witnesses passed; zero untransformed and wrong +0.085 mm Z
  bounding-box candidates. Complete 196/196 unique solid-reference bijection
  (H901/index 58 excluded by previously accepted identity), zero bidirectional
  cut differences, maximum symmetric difference 2.2737367544323206e-13 mm3.
  No further component registration or H901 shadow investigation required
  absent contradictory evidence. H901 production binding remains OPEN.
- Ten native solid identities verified: 019=R214, 024=C293, 027=C292,
  045=C102, 049=C201, 066=C202, 077=R212, 097=C101, 134=C291, 181=C905.
- H101 C102 and H201 C202: conditional lateral exclusion for receptacle body
  only, +0.408 mm gap using 8.8 mm nominal housing width, drawing width
  allowance 0.2 mm and assumed centring allowance 0.2 mm. Not full header,
  latch, mating, wire or tolerance qualification. C101/C201 are symmetric
  47 pF input capacitors at local Y13.2..15.2 mm; assess real withdrawal
  distance rather than move them from arbitrary 12 mm diagnostic stroke.
- H201 C291/C292/C293 (100 nF) at local Y5.258..7.258, 9.658..11.658,
  14.058..16.058 mm are the asymmetric additional risk. Preserve input
  RF locality and decoupling intent; only move after exact profile proof.
- H802 C905 (1 uF 1206) local Y8.9309..10.5309 mm intersects withdrawal
  proxy; retain H802. Establish actual disengagement travel and wire/latch
  envelope before any capacitor relocation. H801 prior clear result retained.
- H120 R212 (999 ohm) and H220 R214 (866 ohm) overlap nominal socket axial
  range; exact registered SLW body outline is required. Do not treat both
  as equivalent lateral cases: R212 local Y -3.260..-1.260 mm, R214
  +1.940..+3.940 mm, both X0.133..1.333 mm. Prior card stack is illustrative.
  Preserve both sockets, diagonal POS/NEG map and paired card concept;
  service with carrier extracted remains preferred development sequence.
- Exact gain hardware TSW-104-07-G-D/MNT-104-BK-G at H110/H111/H112;
  personality SLW-102-01-G-D/TSW-102-07-G-D; Molex input 5055780321/
  5055700301, output 5055780221/5055700201, crimp 5055721200.
  Exact 3D profiles, gain pairing, physical orientation, access and card
  envelope remain CLOSE_BEFORE_FAB. Retain no-low/high fail-safe default.
- NR01 1.0 mm nominal holes, crimped retention, orientation witnesses;
  UB226 actual latch and seating; TE key/O-ring compression/load path;
  Harwin R30-1011602/R30-1012502 and actual M3 head/engagement, flatness,
  torque and structural qualification remain OPEN. Retain previous
  measurements and nominated hardware; no automated OEM reacquisition.
  Harness/strain relief, R909 sole intended bond, copper-to-metal isolation,
  actual rail tolerances/continuous service path, full assembly persistence
  and physical qualification remain separate gates.
- PH07 draft successor scope (NOT authority) archived with unchanged
  `SUCCESSOR_AUTHORITY_PLAN.json`. Current spec and manifest, decision index,
  document authority, active mechanical records, native/generator contracts
  and pre-routing blockers require one atomic reconciliation; preserve old
  records as history. No promotion, develop merge or Downloads deletion.
- Evidence under Shellac_Engineering_Staging/reports:
  - `S35B_R02_PH06D_TARGETED_DISCRIMINATION_20261203T152942148497Z` manifest SHA-256 `3C046D42FDFCB0D9F478390C302C00724B00237A604D8622C549AFE169F4698B` (410 files).
  - `S35B_R02_PH06D_V2_REGISTERED_REUSE_20261203T154015058364Z` manifest SHA-256 `79628C8C7CC91B2FFECA608D5E7EE9E0497ED7F29475C409232AA9510FFCCA9E` (9 files).
    Native results SHA-256 `6C931D9FAEE9C79DAE086428F39BC1E7428ED3D2511281B3647EC4AC0C857C0A`.
    Population registration SHA-256 `030FEECA3F2192E431CB98CD333FC3324AE5EE4C1CBE46B26B800C9E387A1D16`.
    Draft successor plan SHA-256 `F557D34A53D8CCA87B3DDB65C36850F746D58920CC0C9C16472CF51D51C2AF9A`.
  - `S35B_R02_PH06D_IDENTITY_CHECKPOINT_20261204T110032955217Z` is the prepublication checkpoint archive; manifest and
    resulting Git commit independently verified after execution.
- All four holds remain false: final_routing, layout_freeze, bom_freeze,
  manufacturing_release. No production H901 binding or mechanical migration.

**ONE next substantive engineering transaction:** PH06D targeted hardware
profile and authority-readiness closure using the authenticated 196-solid
registration (no reexports). Register exact Molex header and mated housing
profiles, justified latch disengagement/wire/service sweep; exact Samtec
socket, card and gain shunt profiles; discriminate named components with
quantified positive tolerance margin or explicit unresolved disposition.
Complete or explicitly hold physical NR01/UB226/TE/M3 and harness/isolation
witnesses; prepare consolidated atomic PH07 successor and implementation
trial with all four holds preserved. Do not repeat PH05C, PH06B, H901 shadow,
PH06C extraction, automated OEM acquisition or V2 identity analysis absent
contradictory evidence. Keep selected geometry unless supported change is
explicitly reviewed.

---

## HISTORICAL — S35B-R02 PH06C consolidated mechanical interface screening (3 December 2026)

**Classification:** PH06C analytical and native diagnostic evidence accepted
within the stated model limits. Physical qualification OPEN. NOT FOR
FABRICATION. PH06 overall remains OPEN. No production migration authorised.

- Source baseline `97ef71b8529bdf17eeff0ecd9d0a24dc368b9384`, parent `0c7ca5f022214e0982d5c195423b0bf89521b5f9`,
  branch `feature/s35b-r02-seven-control-implementation`.
  Production PCB SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged.
- PH06B remote GitHub CI run 47057161120 independently verified:
  821 passed in 27.77s, zero failures. Previous local regression:
  821 passed in 43.42s. PH06C publication preflight regression:
  821 passed in 52.75s. New remote CI remains to be checked after publication.
- Implemented authority remains unchanged: interim 220 x 148 mm native
  PCB with four existing mounting holes. Preserve historical SR-040,
  AE-076B, existing native ownership and release authority. Selected-next
  Option 2 is not yet live mechanical production authority.
- Retain eight PCB supports, four independent TE columns/spider, all
  seven control centres, H802, 240 x 199 x 1.5 mm carrier, 230 x 199 x
  2 mm reinforcement, 13 mm rotary and 16.5 mm UB226 apertures.
  No relocation justified by PH06C diagnostic envelopes.
- OEM acquisition: eight of ten essential documents locally recovered;
  UB2 catalogue and Molex 5055780002-SD Rev A header drawing independently
  reviewed online but local PDF acquisition OPEN. Do not repeat automated
  acquisition. Exact selected Molex order numbers covered by header
  family drawing. Receptacle drawing 5055700001 PSD 000 Rev C archived.
  Retain failed download artefacts; no deletion.
- NR01 manufacturer G42-G45 catalogue archived. Crimped retention feet;
  nominal 1.0 mm holes retained. Terminal numbers not physically marked.
  Absolute orientation needs product marking side, detent and continuity
  witnesses. Do not infer electrical numbering from unlabelled STEP solids.
- UB226 native datum: candidate housing top Z28.9954, OEM cap top
  Z36.9964, manufacturer latched cap height 7.0 above housing. Calculated
  latched protrusion 2.142888336 mm and depression 1.001 mm for both
  switches. Retain direct mounting; physical datum and cap state OPEN.
- M3 development candidates: Harwin R30-1011602 x8 and R30-1012502 x4;
  lower M3x8, PCB upper M3x6, TE upper M3x8. Nominal penetrations
  4.5, 4.4 and 4.4 mm respectively; opposing screw separation 7.1 mm,
  6.95 mm at minimum pillar length only. Actual screw head datum,
  effective thread engagement, countersink integrity, torque, matched
  heights, flatness, stiffness and preload OPEN.
- TE reported thread length 6.5-7.0 mm, illustrative 4.0 mm spider/
  washer/nut stack leaves 2.5-3.0 mm nominal budget; not verified
  usable thread engagement. Actual keyed seating, O-ring compression,
  load path and PCB preload OPEN. No reopening of accepted switch map.
- Native execution: FreeCAD 1.1.4; 75 objects, 42 enclosure solids,
  197 original component solids, all four sections completed with zero
  section errors. Bearing Z16.045 development only; substrate 1.510 mm.
  Corrected H901 development geometry reused, not requalified or promoted.
- Molex diagnostic rectangular envelopes: H101 seated hit COMPONENT_045
  1.140858 mm3; withdrawal COMPONENT_097 at 6/8/12 mm. H201 seated
  COMPONENT_134 2.889933 and COMPONENT_066 1.140858 mm3; withdrawal
  hits at all six samples, involving COMPONENT_134/027/049/024.
  H801 clear at all six samples. H802 seated clear; withdrawal
  COMPONENT_181 at 2/4/6/8 mm. No support/column collisions.
  Raw hit counts at 0/2/4/6/8/12 mm: H101 0/0/0/1/1/1;
  H201 1/2/2/4/3/2; H801 all zero; H802 0/1/1/1/1/0.
  Actual OEM body registration, component ownership, latch and wire
  envelopes OPEN. Do not relocate from conservative box results alone.
- H120/H220 illustrative personality connector column intersects
  COMPONENT_077 (0.104257 mm3) and COMPONENT_019 (1.000228 mm3)
  respectively, unchanged over four withdrawal allowances. SLW insertion
  specification 2.16-2.92 mm; TSW post 5.842 mm. Illustrative assembled
  stack 11.634-12.394 mm, nominal gap 3.651-4.411 mm and correlated
  disengagement gap 1.491 mm. Assumed card/header thicknesses are not
  released geometry. Actual seating, card envelope and gain-shunt
  handling OPEN. Prefer evaluating service with carrier extracted.
- Metcase bidirectional nominal extraction: 27 positions per direction,
  0-260 mm in 10 mm steps, hypothetical removal of lid, selected end panel
  and candidate screws. Only original carrier/rail residual at case
  solid 37; maximum 0.008696 mm3, monotonically reducing after 10 mm,
  first clear sample 220 mm. No other represented module collision.
  Retain this result. Actual fastener identities, stops, rail tolerance,
  harness disconnection, missing model population and continuous
  motion qualification OPEN.
- Evidence archives under Shellac_Engineering_Staging/reports:
  - `S35B_R02_PH06C_OEM_ACQUISITION_20261203T0745238364366Z` manifest SHA-256 `19971FB7598C8C9AC842E87088AB942D6401E6501375DCD1F9B2131228F1079E`.
  - `S35B_R02_PH06C_OEM_TARGETED_RECOVERY_V2_20261203T0855169613643Z` manifest SHA-256 `290F06106F998EB5C92B5DDD4DF672ED131B64784FD111C06B86E4654DCE443D`.
  - `S35B_R02_PH06C_CONSOLIDATED_INTERFACE_20261203T150814850485Z` manifest SHA-256 `08BCFDE2788D402CF7046845C0D45298F0805C8331398D84C542F2CC84BD861C`.
    Native results SHA-256 `CA4CA9C17112C39FBF197F6598B066F77753CE4D6A1A9D91B534176BBA77C88E`.
    Analytical results SHA-256 `D89529A46C062F08AD9033A8E8FC564BE5864D7CDDA9F93697F691246DAD2493`.
  - `S35B_R02_PH06C_CHECKPOINT_20261203T151540975758Z` is the PH06C checkpoint prepublication
    archive; its manifest and eventual remote commit are independently
    verified after execution, not self-recorded.
- All four holds remain false: final_routing, layout_freeze, bom_freeze,
  manufacturing_release. No develop merge, Downloads deletion, production
  PCB migration, H901 production binding or physical qualification.
  Full assembly persistence remains OPEN.

**ONE next substantive engineering transaction:** PH06D targeted interface
discrimination and authority readiness. Attribute the ten implicated
component solids (019,024,027,045,049,066,077,097,134,181) to exact native
footprints using independently verified registration, not proximity alone.
Discriminate genuine versus conservative envelope hits using exact
manufacturer geometry or dimensioned profiles; include H101/H201/H802
and H120/H220, actual personality and gain hardware, harness/service and
remaining isolation interfaces. Establish physical witnesses or explicit
pre-fabrication hold dispositions for NR01/UB226/TE and M3 hardware.
Prepare the atomic successor authority and implementation trial scope.
Do not repeat accepted general extraction, H901 analytical/native shadow,
PH05C or PH06B investigations absent contradictory evidence. Maintain
implemented versus selected-next separation until the atomic migration.

---

## HISTORICAL — S35B-R02 PH06B native binding verification and interim audit reconciliation (3 December 2026)

**Classification:** H901 native shadow binding geometry verified; interim native PCB
identity audit reconciled on the feature branch only; physical qualification and
production model binding OPEN. NOT FOR FABRICATION. PH06 overall remains OPEN.

- Source baseline `0c7ca5f022214e0982d5c195423b0bf89521b5f9`; branch `feature/s35b-r02-seven-control-implementation`. Production PCB SHA-256
  `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged. Original H901 manufacturer model unchanged. PH02-V5 development only.
- PH06B original and corrected filtered KiCad exports both succeeded; original
  solid registration witness passed. Exactly one isolated H901 model pathname
  replaced; no footprint, drill, net, offset or unrelated native change.
  Corrected local STEP SHA-256 `B72D430695DFC36C0F6565676DF392C7BEB3C9712DD2ED5F857BA22440A00C81`;
  corrected native STEP SHA-256 `C06F901B13FE2FEF0666210B4E8180B9F8A35A18CFA13CD87E450F00A92F183B`.
- PH06B V1 bounding-box prerequisite incorrectly rejected equivalent exported
  geometry. V2 compared authenticated archived solids without reexport: at
  Z15.960 mm, common-volume symmetric difference 2.274e-13 mm3 and bidirectional
  cut difference zero; independent local-pose comparison also passes. At
  Z16.045 mm, common symmetric difference 26.883612 mm3 and cut difference
  26.883596 mm3: correctly rejected. The two methods agree at 0.01 mm3 threshold.
  V3 reference STEP vs independent local pose also equivalent. Native export
  matches historical export datum, not development bearing plane; do not impose
  a permanent 0.085 mm offset merely to reconcile development coordinate systems.
  H901 pin numbering/polarisation, physical seating and elastic peg retention
  remain OPEN; retain 1.4 mm PTH and 3.0 mm NPTH. V3 in-memory collision result
  retained: 1.757738731 mm3 peg-only residual, no other represented collisions.
  V3 FCStd population persistence remains unverified; no new persistence claim.
  Production binding remains unchanged, not authorised for promotion by this record.
- Interim audit correction: preserve historical SR-040 and G3-OUT-007 Rev A0
  (220 x 140 mm). Independent S35B-R02 native identity contract expects 220 x
  148 mm with four existing board-local holes (5,8), (215,8), (215,132), (5,132)
  in KiCad Edge.Cuts frame (20,20); no hole movement. Native audit consumes the
  interim contract, not historical carrier-derived depth. Existing ownership,
  lock, output-exclusion, unrouted and four-layer checks retained; routing
  authorization remains separate. This is not full mechanical authority
  supersession, nor fabrication or eight-support implementation.
- Exact four-file candidate adopted from authenticated trial patch SHA-256
  `7CBB9E1E3289975376856854FDBE9515FC0D215B4BA39AC02B05390F2B7B38DC`:
  - `generator/layout/sr043_native_board_audit.py`
  - `generator/mechanical/s35b_r02_native_interim_contract.py`
  - `tests/test_ae071b_native_mechanical_ownership.py`
  - `tests/test_s35b_r02_native_interim_contract.py`
  Isolated trial: 821 passed in 46.83s; five additional tests include wrong
  hole position, wrong depth and unlocked-hole negative controls. Local
  publication preflight regression: 821 passed in 43.42s. No remote CI pass
  asserted until independently checked after publication. Existing native audit
  is not a comprehensive geometric DRC or physical qualification gate.
- Retain Option 2 eight PCB supports and four independent TE columns/spider,
  seven centres, H802, 220 x 148 PCB, lower carrier 240 x 199 x 1.5 mm and
  reinforcement 230 x 199 x 2 mm, candidate 13 mm rotary and 16.5 mm UB226
  apertures. NR01 retention/numbering, TE keyed hardware and seating, UB226
  latch and seating, exact M3 engagement/torque/coplanarity/stiffness, mated
  harnesses and Metcase actual service/extraction all OPEN. Preserve accepted
  PH05C/PH06 evidence, no repetition absent contradictory evidence.
- Evidence: 137 prior files authenticated before publication. Reports-root:
  - `S35B_R02_PH06B_BINDING_AUTHORITY_20261203T064721397090Z` manifest SHA-256 `F41E373C6386C5979CD1E03FC41EDB9E774159FA95915A6907F26447FBD7EA4D`.
  - `S35B_R02_PH06B_V2_NATIVE_COMPARE_AUDIT_TRIAL_20261203T065228436229Z` manifest SHA-256 `3E5C52B8AC4EF5EB956BCB025A77C204BEF9F1F09438C77ADD83F55B5BEDA769`.
  - `S35B_R02_PH06B_AUDIT_PUBLICATION_20261203T071945823601Z` manifest SHA-256 `AA7D2C7D2CA45053C4A8A4E3B649E9D7BE82A48281CB347C923FF537C3720CBA`;
    executed publication script SHA-256 `8A1C9FC14D2E3E48B4B6741A0D5746336A677F62E0453722047FF4D299E2751E`. Manifest is
    prepublication evidence, not proof of Git push or remote CI.
- Downloads inventory retained, no deletion. All four holds remain false:
  final_routing, layout_freeze, bom_freeze, manufacturing_release. No merge
  to develop, no production PCB or binding migration, no physical qualification.

**ONE next substantive engineering transaction:** consolidated PH06 remaining
local mechanical interface and authority reconciliation: recover exact manufacturer
mating/retention and hardware evidence; close NR01/UB226/TE seating/orientation,
Metcase actual fastener/service sequence, M3 engagement/coplanarity/stiffness and
harness/isolation interfaces wherever supported, then reconcile controlled current
mechanical selected-next vs implemented authority and plan atomic native migration.
Retain historical SR-040; do not reopen H901 analytical/native shadow verification
or PH05C absent new evidence. Production H901 binding and full assembly persistence
remain distinct later gates. No fabrication or release permission.

---

## HISTORICAL — S35B-R02 PH06 H901 analytical correction disposition (2 December 2026)

**Classification:** H901 analytical investigation accepted; local corrected
STEP established; persisted integrated population equivalence OPEN; physical
qualification OPEN. NOT FOR FABRICATION. PH06 overall remains OPEN.

- Source baseline `70e0372681a46ea044b525962cc8344f0478740b`; branch `feature/s35b-r02-seven-control-implementation`.
  Production PCB SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B` unchanged. PH02-V5 development only.
  No generator/model binding or design authority changed.
- Retain Option 2 eight PCB supports, four independent TE columns/spider,
  all seven control centres, H802, 220 x 148 mm PCB, carrier 240 x 199 x
  1.5 mm and reinforcement 230 x 199 x 2 mm, 13 mm rotary and 16.5 mm UB226
  candidate apertures. All PH05C results retained; no repeat absent contradiction.
- H901 exact source `mechanical/mcad/models/Molex_0039299063_5566-06A2.stp`,
  Git blob `3189e8a0e606754ef6d2d259534880c25e4e732c`, SHA-256 `40CD349DCD35A3AA04844D09E13F92A40D90F1A664E1AD8BAEC2CD010259E87A`.
  V1 observed ten contours (six contacts, four lobes of two split pegs);
  initial six/eight-contour assumption rejected valid sections. V2 paired
  lobes and established unique geometric orientation over six straight sections:
  active X +90 degrees then Z +180 degrees, translation [4.2,-2.55,0] mm.
  Pin-1 physical/polarisation and seating qualification still OPEN.
  Local 1.6 mm coupon residual 1.862504616 mm3 confined to split pegs;
  corrected local STEP `H901_LOCAL_CORRECTED_DEVELOPMENT.step` SHA-256 `B72D430695DFC36C0F6565676DF392C7BEB3C9712DD2ED5F857BA22440A00C81`.
- V2 world-transform witness failed; V3 authenticated the original solid 58
  by archived bounding box, volume and original 158.657881900 mm3 overlap.
  Actual assembly PCB F.Cu bearing Z16.045 mm, historical export Z15.960 mm;
  represented substrate 1.510 mm, NOT the nominal 1.600 mm fabrication thickness.
  Eight actual hole witnesses pass; six electrical terminals registered.
  Both Z cases: 1.757738731 mm3 residual (98.892120% reduction), four peg
  fragments only, no hits with other 196 represented components or represented
  mechanical objects. Adopt Z16.045 as development bearing candidate only.
  Retain 1.4 mm PTH and 3.0 mm NPTH; do not enlarge to remove a rigid-body
  snap-fit intersection. Actual tolerance, elastic retention and physical fit OPEN.
- V3 in-memory geometry gates all true; saved individual population signature
  comparison failed. Archived global STEP `H901_GLOBAL_BEARING_CANDIDATE_NOT_FOR_FAB.step` SHA-256
  `9E5B4D3BC3BA8F0971623906F82B0FC8EFA3464E4FDCCE28CBE2CF5BFC2565B2`. Archived FCStd `PH06_V3_H901_CORRECTED_ASSEMBLY_NOT_FOR_FAB.FCStd` SHA-256
  `36E9AFEE746F6BB0F4F2D21C7036A15CA75B02A598D801A48A35B8A22AD90302` is unverified development artefact, NOT assembly authority.
  V4 stopped before population matching: Part.Compound lacks CenterOfMass.
  No successful persistence verification, no evidence of a new fit collision.
  Defer persistence investigation; do not repeat V3 collision analysis merely
  to fix a serialisation or API check. Revisit when needed for final assembly.
- NKK NR01: retain 1.0 mm manufacturer nominal holes and 3.5 x 1.5 mm lands;
  crimped mounting feature retention, finished hole tolerance and absolute
  numbered orientation OPEN. No drill enlargement authorised. TE previously
  supplied physical measurements retained (shoulder-to-pin 11 mm, shoulder-to-
  shaft 27 mm, additional shoulder 1 mm, flat start 1 mm, axial flats 6.5 mm,
  thread 6.5–7 mm, nut 1.5 mm, washer 1 mm); uncalibrated user-reported evidence.
  Keyed engagement, compression, preload and physical orientation OPEN.
  UB226 seating and latch travel OPEN; retain four-lid-screw removal sequence
  as manufacturer-supported, actual fastener identity and module extraction OPEN.
  Eight 16 mm and four 25 mm nominal supports retained; actual M3 hardware,
  engagement, torque, coplanarity/stiffness, mated harness fit and isolation OPEN.
- Downloads V1 audit: 246 scripts, 235 no exact archive found within scoped
  search, six exact archive/checkpoint linkage unverified, four byte-identical
  copies linked to authenticated PH05C manifests, one executing script; no scan
  errors. No deletion authorised/performed. ZIP-contained scripts and external
  archives not covered. Preserve all; later consolidated audit/archive of
  unmatched legacy scripts, distinguishing executed and unexecuted material.
- Evidence: 92 prior files authenticated at publication, including all PH05C
  and PH06 V1–V4 evidence. Reports-root directories and manifest SHA-256:
  - `S35B_R02_PH06_INTERFACE_GATE_20261202T221507052753Z`: `C2AC244164CE8D068E3A414E1E7DB57BC8D2C074BC4EF2038F64ED3DA9349E60`.
  - `S35B_R02_PH06_V2_H901_LOCAL_CORRECTION_20261202T222111320871Z`: `AC2030EE884A570B7811206861316D9559F44F764ECB3DA38EEAB677EEE58140`.
  - `S35B_R02_PH06_V3_H901_BEARING_CANDIDATE_20261202T222532499763Z`: `B81B5CE5B5CDD2D9C3A548664385686D22E4D9FD2FB4502E7134DD1777AEC19F`.
  - `S35B_R02_PH06_V4_PERSISTENCE_20261202T223015552525Z`: `53346132694877737B070C0D679AE78FB6E587D726361579F83A88F39635F8AB`.
  - `S35B_R02_PH06_H901_ANALYTICAL_CHECKPOINT_20261202T223410554874Z`: `F9F9C59A4A94A255D9E834E5433C07AF28BD72445CFBA1342EBD314848ABEDE3`; checkpoint executed script SHA-256
    `2F26CC9EA7AA9E5972EC551E58C53D05108EA8ED51539EB34BB297BE0A65ADE8`. Archive is prepublication evidence, not proof of Git push.
- PH03-CI CLOSED as previously recorded; four historical mechanical regression
  failures OPEN. No new CI pass claimed. All four permissions false:
  final_routing, layout_freeze, bom_freeze, manufacturing_release.
  No production promotion or develop merge.

**ONE next substantive engineering transaction:** PH06 consolidated remaining
local interfaces and shadow-only binding implementation: authenticate V2 H901
STEP, reconcile generator binding and KiCad native export in isolated shadow
candidate (verify pin/peg registration and no unrelated changes; no production
promotion), recover exact manufacturer mating/retention and hardware evidence,
close NR01/UB226/TE seating/orientation, Metcase fastener/service sequence,
M3 engagement/coplanarity/stiffness and harness/isolation interfaces wherever
supported. Use one substantial consolidated gate; preserve open qualifications
when evidence is absent. Do not reopen architecture, support positions, PH05C,
PH03-CI or the completed H901 analytical screen without contradictory evidence.
Separate legacy archive audit may be combined administratively; no deletion.

---

## HISTORICAL — S35B-R02 PH05C integrated native interface discrimination (2 December 2026)

**Classification:** accepted analytical evidence; physical qualification OPEN.
NOT FOR FABRICATION. PH05C analytical investigation CLOSED; no physical design release.

- Source baseline `2684e282820ffab8181860a86eeef4670743691e`, branch `feature/s35b-r02-seven-control-implementation`.
- Retain Option 2 eight PCB supports, four independent TE columns/spider,
  all seven control centres, H802, 220 x 148 mm PCB, carrier 240 x 199 x
  1.5 mm and reinforcement 230 x 199 x 2 mm, existing candidate apertures
  (13 mm rotary, 16.5 mm UB226). No architecture reopening absent contradiction.
- PH05C V1 completed seven sections; V2 retained seven and added two;
  V3 retained all nine and completed the three lid-dependent sections.
  V3 return code 0, 12/12 sections, no section/fatal errors. Native execution
  success is not mechanical qualification. All nine PH05B raw hits reproduced.
- NKK residual 0.143368 mm3 per switch confined to four unnumbered mounting
  features (0.035842 mm3 each); six numbered contact sites clear at nominal.
  Existing 1.0 mm holes: first zero-volume sampled relief 1.35 mm at all
  four switches; 1.30 mm still 0.000244 mm3. Retain bearing translation
  27.592 mm. Do not authorise a drill change before confirming tab function,
  finished hole tolerance and 3.5 x 1.5 mm land geometry; 1.35 mm leaves
  only 0.075 mm nominal narrow-side land. Absolute numbered orientation OPEN.
- All populated substrate overlap 158.657882 mm3 belongs to one of 197
  represented solids (index 58); other 196 clear. Exact H901 source model
  `mechanical/mcad/models/Molex_0039299063_5566-06A2.stp`, Git blob `3189e8a0e606754ef6d2d259534880c25e4e732c`, SHA-256 `40CD349DCD35A3AA04844D09E13F92A40D90F1A664E1AD8BAEC2CD010259E87A`;
  1119.524711 mm3 common / 1119.525691 mm3 target. Source identity established;
  actual seating datum/model registration and cause of penetration OPEN.
- Right rail solid 37 overlap 0.008696 mm3, depth 0.000029064 mm; left
  groove throat ~2.000 mm vs 1.5 mm carrier. Retain geometry; actual
  fit, tolerance and populated module extraction remain OPEN.
- Lid source/PH04/PH05B index 38 identified using 120 witnesses, seven
  reconstructed cut volumes (total 2219.282205 mm3), 41 unchanged solid
  signatures. Sampled identity, not exact global BRep equivalence.
  +Z lift: 57 positions including zero; 33 positive-lift samples hit only
  enclosure solids 17,18,24,26,37; no represented internal object hit.
  First clear sample 15.5 mm, all subsequent sampled positions to 50 mm clear.
  Four 14.137167 mm3 peak hits are consistent with fasteners, identity OPEN.
  The reported -13.565905 mm fully-lifted metric is a signed global Z
  bounding-box projection, NOT a true separation distance or interference.
  Correct physical enclosure disassembly sequence and continuous path OPEN.
- UB226 candidate uppermost cap: 10 samples each, 0..2.3 mm depression,
  zero lid/spider overlap; protrusion 3.143888 to 0.843888 mm. Candidate
  cap overlaps adjacent actuator solid in diagnostic translation; not
  a physical kinematic proof. Seating, cap identity and latched travel OPEN.
- Twelve support sites: zero represented upper tool-envelope hits at
  radii 2.5, 3.5, 5 mm. Nominal support top elevations 16 mm (eight),
  25 mm (four TE columns). Actual engagement, bottoming, preload, flatness,
  stiffness and complete populated access OPEN. Uncoupled/coupled carrier
  ideal strip stiffness 3.37x/12.70x vs 1.5 mm sheet; not structural release.
- Conservative pad-to-metal clearance after provisional 0.25 mm radial
  allowance positive at 12 sites, minimum MH1/H101 pin 3 = 1.523 mm.
  R909 sole intended 0VA-CHASSIS link; final routed copper/physical
  isolation and mated connector/harness clearance remain OPEN.
- TE fused OEM model does not prove physical retaining hardware, keyed
  flat engagement, shoulder/O-ring seating or torque; retain selected
  architecture and earlier measured evidence. TE nut nominal lid gap
  0.752512 mm (0.502512 mm after illustrative 0.25 mm allowance).
- Exact mating models for Molex Micro-Lock Plus and Samtec personality
  not located in scoped evidence inventory; no substitute envelope qualified.
- All original evidence retained; V1/V2 failure records preserved.
  Evidence directories (relative to established Dropbox reports root):
  - `S35B_R02_PH05C_INTEGRATED_READONLY_20261202T213827509112Z` manifest SHA-256 `B51CAA706400410EC985E861EE80483CC34303536D6E835D1B1F5B82BFC08D90`.
  - `S35B_R02_PH05C_V2_CONTINUATION_20261202T214528388160Z` manifest SHA-256 `985E57371DC273244FD14D171DF6A28D9764C3A2E4AE7B03B7BF75B45F98D948`.
  - `S35B_R02_PH05C_V3_LID_CONTINUATION_20261202T215449142556Z` manifest SHA-256 `D2445AEFF1130B4A10DCAD477C2DB5054245AF15C89311CF29D4179734B1B1D8`.
  V3 payload SHA-256 identities:
  - `PH05C_ANALYTICAL_SENSITIVITY.json`: `001151BE49A7370C59951A939939EC8BCFE6E38D87C750AFB63604939238BF17`.
  - `PH05C_CONFIG.json`: `527740673E0C4F04A81DF2C46608323C1D6540786EC2DEE01A4A5AC71817359E`.
  - `PH05C_EXECUTED_SCRIPT.py`: `0BDF08BE0CB2FF7D7A4EB3B2A9B0E1A8D8318E0EADD1B5AED806F91ABEF52ABB`.
  - `PH05C_FOOTPRINTS.json`: `5F1DF843164073F095481DCCB772EE5F38455F25B176A939F7B3F48147E09BAE`.
  - `PH05C_FREECAD.log`: `A8BB33502D194EF19A405572E18CCE8B59ED7B0E52FE3D7B6F4752FE1B6153DB`.
  - `PH05C_INPUT_IDENTITIES.json`: `EBE2A7A82222C985CC77EC80FAF000D3515BA39AD79A56F51932B996B1909C10`.
  - `PH05C_NATIVE_RESULTS.json`: `BA142B1EE5C08905369C426044A30C373A04408C48766A5D4D7BC9FEFE24607E`.
  - `PH05C_SOURCE_INVENTORY.json`: `04F79E1CB3524F355BA856EFD6A6E62C3A0F9C527C0C8A2E353B426D217F762D`.
  - `PH05C_SUMMARY.json`: `32384C1E385CC45AE189CF8E90E652A01808BD47380BF69F882073D22EFA01ED`.

- Production PCB unchanged `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B`. PH02-V5 development only.
  PH03-CI CLOSED; four historical mechanical regression failures remain
  OPEN. No new CI pass claimed. No mechanical authority supersession.
- All four release permissions false: final_routing, layout_freeze,
  bom_freeze, manufacturing_release. No production promotion or develop merge.
- Archival policy: preserve exact executed script plus SHA-256 in evidence
  package. Downloads copies are redundant only after verified archive and
  accepted checkpoint. Legacy scripts not yet independently inventoried.

**ONE next substantive engineering transaction:** PH06 local mechanical
interface closure. Recover exact manufacturer mounting/retention and mated
connector evidence, correct H901 local seating/model registration, select
NKK finished hole/land geometry with tolerance and DRC, identify enclosure
fasteners and actual service sequence, qualify UB226/NKK/TE physical seating
and orientation, specify actual M3 hardware, tolerance/coplanarity/stiffness
and isolation/harness fit. Use one consolidated evidence/implementation gate;
recover previously supplied measurements first. Do not repeat PH05C nominal
screens, architecture or PH03-CI absent contradictory evidence. Preserve
four holds. New chat recommended using this governed checkpoint.

---

## HISTORICAL — S35B-R02 PH05B integrated nominal screen (2 December 2026)

**Classification:** user-accepted integrated nominal development screen;
physical qualification OPEN. NOT FOR FABRICATION.

- Source baseline `440dabbd4fcc85008a6ab99101645d9e4bc984bc`, branch `feature/s35b-r02-seven-control-implementation`.
- Retain Option 2 eight PCB supports: MH1 (25,28), MH2 (235,28),
  MH3 (235,152), MH4 (25,152), ADD_A (100,89), ADD_C (160,89),
  ADD_B (103,160), ADD_D (157,160), 16 mm nominal. Four independent
  TE columns P1 (113,89), P2 (147,89), P3 (113,153), P4 (147,153),
  25 mm nominal; spider Z27.1–28.6 mm retained. All coordinates KiCad mm.
  Retain H802, seven control centres, 220 x 148 PCB, 13 mm rotary and
  16.5 mm UB226 apertures. Do not reopen architecture without contradiction.
- Native integrated assembly replaces historical support proxies; twelve
  mounting locations, carrier 240 x 199 x 1.5 mm, reinforcement
  230 x 199 x 2 mm, candidate 1.5 mm countersink depth. Rail fit,
  hardware procurement and stiffness not qualified.
- NKK recovered bearing datum: local Y -9.992 mm, flange +2.308 mm;
  corrected nominal translation 27.592 mm, bearing Z17.6 mm,
  flange gap 1.952512 mm. Physical seating/numbered orientation OPEN.
- Nine raw intersections: four NKK/substrate 0.143368 mm3 each;
  fused TE/spider 97.066059, TE/nut 15.713829, TE/washer 14.040166 mm3
  unchanged from PH04, not proof of physical interference or retention;
  carrier/case 0.008696 mm3 unchanged, rail fit OPEN;
  partial populated components/substrate 158.657882 mm3 unclassified.
  Zero reported hardware/component hits against 197 represented solids;
  missing models and mated connectors not qualified.
- Lid-removal candidate count zero, samples empty: analysis did NOT run.
  Recover authenticated PH04 lid index 38 (42-solid source), independently
  cross-check geometry and apertured-lid identity before motion analysis.
- Evidence directory `S35B_R02_PH05B_INTEGRATED_20261202T165843290019Z` under established reports root.
  PH05_MANIFEST.json SHA-256 `F16AADB3A42629CE822DA0DBD1A40CB2701BAE5CF87EDDC291C4DC456F72BB25` (locally computed).
  - `PH05_CONFIG.json` SHA-256 `FC1888A6ADF5F14780D913A373770C805D721EFF541E379753DD1697411118B1`.
  - `PH05_FREECAD.log` SHA-256 `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855`.
  - `PH05_NATIVE_RESULTS.json` SHA-256 `553025B03C00B1108672E7AA728D6B08E4A8AE31292BA3CF462508609684B716`.
  - `option2_INTEGRATED_ASSEMBLY.FCStd` SHA-256 `8D36C4A054A80CF9A20A33A3BCD862397B89AB8D88C89BC3A029255CFE6AA383`.
  - `option2_INTEGRATED_ASSEMBLY.step` SHA-256 `566110894B1F48241A0DE4BDE763369A2B402E96CEF8DDA51B1EBAAA23AAAA4E`.

- Production PCB unchanged `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B`. PH02-V5 development only.
- CI workflow 46878743810 failed regression stage at source baseline;
  exact failure identities not verified. Four historical mechanical
  authority failures remain OPEN; PH03-CI CLOSED, no new CI pass claimed.
- All four release permissions false: final_routing, layout_freeze,
  bom_freeze, manufacturing_release. No production promotion or merge.

**ONE next substantive engineering transaction:** PH05C integrated physical
interface discrimination: isolate NKK substrate intersections by solid and
terminal geometry; classify populated substrate contact; quantify carrier
rail clearance and lid removal using authenticated lid; recover exact
mated connector models and physical measurements; assess UB226 seating,
TE retention, fasteners, tolerances/coplanarity/stiffness, harness service
and isolation. Explicitly retain unqualified items where evidence absent.
Do not repeat PH03-CI, support downselect or spider architecture screening.

---

## HISTORICAL — S35B-R02 PH05 V4 eight-support selection (2 December 2026)

**Classification:** user-accepted selected-next eight-support architecture;
nominal native support-envelope screen accepted, integrated qualification OPEN.
NOT FOR FABRICATION.

- Source baseline: `a1a932775007345c34c5f8b538b007b3ef58e46f`, branch `feature/s35b-r02-seven-control-implementation`.
- User requires lateral symmetry; accepted Option 2 after PH05 V4 native
  comparison. Retain four original PCB-only supports MH1 (25,28),
  MH2 (235,28), MH3 (235,152), MH4 (25,152) and four added supports
  ADD_A (100,89), ADD_C (160,89), ADD_B (103,160), ADD_D (157,160),
  all in KiCad XY mm. Eight independent PCB supports, 16 mm nominal,
  symmetry about X=130. Added passage diameter 3.4 mm development only.
- Retain PH04 selected four-post TE spider, P1 (113,89), P2 (147,89),
  P3 (113,153), P4 (147,153), independent load path, 1.5 mm plate,
  Z=27.1 to 28.6 mm, 25 mm columns and 2.1 mm upper stack.
  Retain all seven control centres, H802, 220 x 148 mm PCB, 13 mm
  rotary and 16.5 mm UB226 apertures; no architecture reopening absent
  contradictory evidence.
- Option 2 ten raw intersections are exact duplicate representations of
  MH1-MH4 and ADD_B bodies/heads; zero other reported intersections.
  Option 3 twelve raw intersections include same ten duplicates plus
  ADD_A body 1.528531 mm3 and head 0.351059 mm3 against modelled components.
  Reject Option 3; close standalone support-coordinate selection.
- Native assembly from authenticated PH04 V2, original unmodified PH02-V5
  substrate independently registered; 197 partial component solids.
  Native overlays are diagnostics, not actual revised carrier assemblies.
  No assertion of stiffness, tolerance, unmodelled connector or complete
  hardware clearance. MH1/H101 remains OPEN.
- V1-V3 stopped on hash transcription, substrate identity and native save
  errors respectively; V4 completed with local staging and verified copy.
- Evidence directory relative to established reports root: `S35B_R02_PH05_NATIVE_INTERFACE_V4_20261202T115404042836Z`.
  Local checkpoint authenticated complete manifest and all seven files.
  PH05_MANIFEST.json SHA-256: `65F458C703B631C5877717ABFEA4CA0559183012BEC210EBB088C4C1A09421F3`.
  - `PH05_CONFIG.json` SHA-256 `1831DEBB80C6C81970A9C916B7488B9446B06ED2AE759D77BDCFB02E8364EA2D`.
  - `PH05_FREECAD.log` SHA-256 `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855`.
  - `PH05_NATIVE_RESULTS.json` SHA-256 `03564DCE800644B47BFC26A88E0EF8CA8248F693DFBFE26E88E8B40F55401621`.
  - `option2_SUPPORT_OVERLAY.FCStd` SHA-256 `E3FC186E78A26978D01D2FC1052781D377481D938DD85285254AC6EA58E2E2A0`.
  - `option2_SUPPORT_OVERLAY.step` SHA-256 `B21387B2BFFF1010178DB545FF03F1D2D2BF482E1912CF9B65B503DFD5CA9A45`.
  - `option3_SUPPORT_OVERLAY.FCStd` SHA-256 `61552FF2F5E47BAA4EBF072A2FD62768990491BE0AFDB8D2C641843136B54D5E`.
  - `option3_SUPPORT_OVERLAY.step` SHA-256 `BC64551F526B1DBB7B6AA7A708F9E5C88ECB4CA6F25AF22485A0BA7CD0C4D21B`.

- Production PCB unchanged: `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B`.
- PH02-V5 remains development PCB; no source/PCB/generator/BOM/mechanical
  authority supersession. Four historical mechanical regression failures
  remain open; PH03-CI CLOSED. No new regression or CI pass claimed.
- All four release permissions remain false: final_routing, layout_freeze,
  bom_freeze, manufacturing_release.

**ONE next substantive engineering transaction:** integrated carrier and
interface qualification with selected eight supports and four TE columns.
Resolve NKK numbered orientation/load-bearing seating, UB226 cap/latched
seating, MH1/H101 actual mated clearance, TE physical retention, carrier
and fastener detailing, tolerance/coplanarity/stiffness, connectors,
harnesses, assembly/service access and isolation. Recover original physical
measurements before requesting additional measurements. Do not repeat
support-coordinate optimisation, PH03-CI or PH04 architecture studies.
No production promotion or manufacturing release.

---

## HISTORICAL — S35B-R02 PH04 V2 symmetrical four-post native screen (1 December 2026)

**Classification:** accepted native development screening; four-post
spider architecture selected; integrated physical qualification OPEN.
NOT FOR FABRICATION.

- Source baseline: `409fe5d427e022175d3ef65cf73b5c245018a1a9`,
  branch `feature/s35b-r02-seven-control-implementation`.
- User approved the symmetrical four-post spider after a bounded
  three-post symmetry investigation found no suitable local centreline
  support position without other design changes.
- Four-post architecture and nominal coordinates are selected.
  Close the standalone spider architecture investigation.
  Historical asymmetric three-post geometry is fallback only;
  do not develop it in parallel or reopen without contradictory evidence.
- Retain TE shaft centre (130,118) mm, all seven control centres,
  H802 position and the 220 x 148 mm PCB.
- Four independent column sites in KiCad XY (mm):
  P1 (113,89), P2 (147,89), P3 (113,153), P4 (147,153).
  Rectangular support pattern 34 x 64 mm; symmetry about X=130 mm.
- Selected spider: 1.5 mm aluminium, four 8 mm arms,
  18 mm hub, 12 mm end lands, double-D mounting candidate,
  lower elevation 27.1 mm, upper elevation 28.6 mm.
- Independent column concept: 25 mm body, 5.5 mm across flats,
  2.1 mm upper spacer stack, 8 mm PCB passage, 10 mm copper void.
  PCB not clamped by the TE columns. Nominal radial passage
  clearance 0.824574 mm. Actual fasteners and tolerances OPEN.
- Retain six independent 16 mm nominal PCB-only supports.
  MH1-MH4 retained at actual native coordinates.
  Revised provisional ADD_A (110,101), ADD_B (103,160) mm
  avoid the selected four-column pattern. Minimum column-to-
  added-support site separation exceeds 12 mm.
- Exact primitive pad-shape clearances after provisional 0.25 mm
  radial allowance, P1-P4 respectively: 2.7787, 3.2530,
  2.9862, 6.7073 mm. Conservative courtyard AABB clearances:
  3.0597, 3.6625, 3.7106, 4.6300 mm.
  All four selected sites PASS the development screen.
- MH1 remains OPEN: H101 exact pad clearance 1.5477 mm,
  conservative courtyard clearance 1.2215 mm after allowance.
  Do not infer physical interference from AABB alone.
- PH04 V1 stopped on a mistaken 1.6 mm substrate expectation.
  V2 authenticated and reused the successful V1 STEP exports.
  Native KiCad substrate is 1.510 mm; nominal finished PCB
  remains 1.600 mm. Installed substrate Z=16.045 to 17.555 mm.
  Six independent NPTH witnesses verify registration.
- Native FreeCAD 1.1.4 screen PASS: zero spider intersections
  with other controls, native board, uncut case, modelled
  components and six PCB supports.
- Imported 197 populated component solids; unmodelled components,
  actual connectors and mated harnesses remain unqualified.
- Actual Metcase lid identified and cut successfully for all
  seven controls. Retain 13 mm rotary and 16.5 mm UB226 apertures.
  Rotary -1 mm offset remains diagnostic, not seating authority.
- Each of the four NR01 controls retains a 0.140972 mm3 native
  board intersection requiring precise seating/contact review.
  Carrier proxy vs case overlap 0.008696 mm3 remains OPEN.
- UB226 diagnostic travel 0 to 2.3 mm gave zero sampled
  cap-to-lid and cap-to-spider intersections.
  Nominal outer-panel protrusion 3.143888 mm at rest,
  0.843888 mm at maximum diagnostic depression.
  Physical cap identity, latched position and seating OPEN.
- TE nominal retainer clearance 0.752512 mm, reducing to
  0.502512 mm after provisional 0.25 mm stack allowance.
  Upper screw-head clearance after allowance 1.002512 mm.
  Retained P21 user-measured flat-start elevation 27 mm.
  Fused OEM geometry cannot establish physical clamping;
  actual shoulder, O-ring, hardware and torque remain OPEN.
  Do not treat inferred physical dimensions as authenticated
  measurements without recovering the original evidence.
- Actual carrier detailing, stiffness, support coplanarity,
  hardware procurement, thread engagement, tolerance stack,
  connector/harness service access and electrical isolation OPEN.
- Evidence directory relative to established reports root:
  `S35B_R02_PH04_FOUR_POST_NATIVE_V2_20261201T201619212181Z`.
- Authenticated SHA-256 identities:
  - PH04_REPORT.json:
    F3F182A079EA17B2A4F92A2A8210A6C66CF99821167FAB4E1D69637DF0B9BACF
  - PH04_MANIFEST.json:
    AA761E69F967A3262C3080E019B67A214161083C334C86611BEB86D9C4DB86B9
  - PH04_NATIVE_RESULTS.json:
    B6A957A6BDC5684390AC0D39079B326DCA8ED0830A628A00995F7AF394061D3E
  - PH04_FOUR_POST_DEVELOPMENT.FCStd:
    5CCE7F1EE55E5FA78A86C06140A0D01821E4E5A31F5D8A32D65FC5558F1E96F3
  - PH04_FOUR_POST_DEVELOPMENT.step:
    D62545D34BB29B6478953304A2D3EF2B741E50CDCE7036B1C77CFDAB5CE22800
- Production PCB unchanged:
  063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B.
- PH02-V5 shadow PCB remains the authenticated development input:
  534D5736EE634337FF7FE15E056CD00C316DBCB57C210B124077570B46692501.
- PH03-CI remains CLOSED. Four historical mechanical regression
  failures remain unresolved; supersede authority only following
  controlled qualification. No tests relaxed or disabled.
- No production PCB, schematic, generator, BOM, historical
  mechanical authority or release permission changed.
- All four release permissions remain false:
  final_routing, layout_freeze, bom_freeze, manufacturing_release.

**ONE next substantive engineering transaction:** complete integrated
mechanical interface qualification using the accepted PH04 V2 native
assembly. Resolve actual NKK numbered orientation and seating,
MH1/H101 clearance, UB226 seating/cap access, physical TE retaining
hardware, carrier detailing, fasteners and tolerances, connectors,
mated harnesses and service/installation access. Preserve the selected
four-post spider architecture unless genuine contradictory evidence
requires a local correction. Do not repeat PH03/PH04 screening,
aperture optimisation, TE terminal geometry or CI remediation.
Complete mechanical authority supersession only after acceptance.

---

## HISTORICAL — S35B-R02 PH03 native mechanical screen (1 December 2026)

**Classification:** accepted native development screening evidence;
absolute physical registration and integrated mechanical qualification OPEN.
NOT FOR FABRICATION.

- Source checkpoint: `a2a093b6608e6152cd23090747cc3cf2426eb448`,
  branch `feature/s35b-r02-seven-control-implementation`.
- PH03-CI CLOSED: independent GitHub Actions run `46698774024`,
  job `142826101571`, exact source checkpoint verified.
  Full Git history checkout confirmed; generator compilation PASS.
  Linux regression 812 passed / four known mechanical failures,
  49.82 seconds. Exact failure identities match Windows.
  No unexpected failures; no further CI correction required.
  Overall GitHub conclusion remains failure until the genuine
  mechanical authority issues are resolved.
- PH03 native screen accepted after successful local FreeCAD 1.1.4
  execution. Evidence relative to the established reports root:
  `S35B_R02_PH03_NATIVE_SCREEN_20261201T172918543570Z/PH03_SCREEN_REPORT.json`.
  SHA-256 `6F023ABBFD574ED70F62E30DD17D9B698801CF44F983B91241AF1BD18F12D1D3`.
- All ten retained report/PCB/assembly input hashes and five original
  manufacturer STEP identities authenticated by the local transaction.
  Native topology and original P21 rotary interference reproduced.
- PH02-V5 shadow remains the selected development PCB, SHA-256
  `534D5736EE634337FF7FE15E056CD00C316DBCB57C210B124077570B46692501`.
  Production PCB unchanged, SHA-256
  `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B`.
- TE numbered correspondence: all 15 P19 source-labelled terminal
  coordinates match PH02-V5 installed XY coordinates at 0 degrees,
  without reflection, to numerical precision. Seven alternative
  mirror/quadrant transformations rejected. Retain candidate rotation
  and terminal mapping. Physical enclosure handedness and actual
  antirotation engagement remain OPEN.
- NR01-2A and NR01-2C have matching native geometry and screening
  results. Original P21 9 mm aperture interference reproduced at
  84.64262 cubic mm per rotary. Manufacturer AT3009 knob diameter
  12 mm, retaining flange diameter 16 mm.
- Select 13 mm rotary aperture for development, not fabrication.
  Nominal radial knob clearance 0.5 mm and flange retention 1.5 mm.
  Four screened axial offsets (-2,-1.5,-1,-0.5 mm relative to P21)
  give zero nominal cover interference at this diameter.
  Preferred diagnostic offset -1 mm: axial translation 28.0922 mm,
  flange-to-cover gap 1.452312 mm, terminal protrusion 1.402 mm,
  main rear housing gap 1.399 mm. Actual bracket seating and
  retention travel must determine final axial position.
- UB226: retain 16.5 mm square candidate aperture. All eight tested
  axial offsets returned zero nominal cover interference.
  Actual seating and alternate-action cap travel remain OPEN.
  Manufacturer total actuator travel 2.3 mm; assess latched and
  fully depressed positions relative to outer panel.
- Support screen uses actual PH02 pad data but circumscribed pad
  envelopes and provisional P21 XY sites; not exact copper DFM.
  Nominal conservative gaps from proposed 10 mm voids (mm):
  MHTE1 3.9634; MHTE2 2.2387; MHTE3 1.6650;
  MH1 -0.0268; MH2 5.3568; MH3 10.8826; MH4 2.2070;
  ADD_A 4.1719; ADD_B 7.0617.
  MH1 limiting H101 pad 3; MHTE3 limiting U401.
  At provisional 0.25 mm radial displacement, MH1 -0.2768 mm
  and MHTE3 1.4150 mm. Seven other candidate sites exceed 1.5 mm.
  Do not infer a true copper conflict solely from circumscribed
  envelopes. Verify actual support centres and exact pad geometry
  before authorising relocation.
- Retain independent TE spider candidate at lower elevation
  27.1 mm, upper elevation 28.6 mm, PCB B.Cu elevation 17.6 mm,
  upper spacer/shim stack 9.5 mm and lower supports 16 mm nominal.
  Nut-top elevation 31.1 mm; lid underside 31.852512 mm;
  nominal gap 0.752512 mm. Sensitivity after 0.25 mm stack
  increase is 0.502512 mm.
- At retained spider elevation, identified native flat overlap
  only 0.070 mm. Raising spider to 27.5 mm gives maximum lower
  flat overlap 0.315 mm but cover clearance only 0.352512 mm.
  At 28 mm and above, selected retainer envelope intersects cover.
  Raising spider alone is therefore not accepted as the solution.
  Reconcile previous physical bare-switch bushing measurements
  with fused OEM model and actual clamping hardware.
- Retain all seven control centres, 220 x 148 mm board,
  H802 position, six-support architecture and three-column
  TE spider. No footprint geometry, source PCB, routing,
  generator, BOM or historical mechanical authority changed.
- NKK absolute numbering remains OPEN. NR01 has no physical
  terminal numbers; manufacturer position-1 actuator and part
  number side supply potential physical witnesses. UB226 COM/NO/NC
  markings and fixed-body asymmetry supply potential witnesses.
  Reject ambiguous transformations; do not equate terminal
  population fit with proven electrical labelling.
- PH03 native screen did not construct a new populated assembly.
  Nominal aperture success does not establish tolerance-inclusive
  clearance, seating, service access or manufacturability.
  Screening assumptions 0.25 mm displacement and 0.5 mm minimum
  protrusion are not released manufacturing limits.
- All four release permissions remain false:
  final_routing, layout_freeze, bom_freeze, manufacturing_release.

**ONE next substantive engineering transaction:** authenticate this
checkpoint and the PH03 report, resolve manufacturer load-bearing
seating datums and fixed-body numbering witnesses, verify actual
support XY and exact pad/courtyard clearances at MH1/MHTE3, reconcile
TE physical bushing engagement, and construct the native integrated
assembly using the actual PH02-V5 development PCB. Apply the retained
13 mm rotary and 16.5 mm UB226 aperture candidates. Include actuator
travel, tolerance stack, connector/harness and service access checks.
If additional physical evidence is indispensable, request only the
minimum consolidated measurements; do not repeat the accepted
aperture sweep, TE numerical registration, switch selection or
previous native terminal geometry studies. No production promotion.

---

## HISTORICAL — S35B-R02 PH03-CI local acceptance (1 December 2026)

**Classification:** CI reproducibility correction; mechanical qualification
and production integration HELD. NOT FOR FABRICATION.

- Source baseline: `188c50e1d78d623f309d99abe58d69bc03d37b28`.
- Branch: `feature/s35b-r02-seven-control-implementation`.
- Prior GitHub Actions run `46684977277`, job `142776350257`:
  independently reviewed result 803 passed / 13 failed.
- Failure classification: seven shallow-history evidence retrieval
  failures, two platform-dependent TE development-footprint hash
  failures, four known mechanical authority failures.
- CI checkout now requests full Git history (`fetch-depth: 0`).
- Both immutable TE footprint candidates have explicit LF checkout
  policy. Historical P18 SHA-256 remains
  `9f2cc841de1a2692a9c461b72e5b1f9a55199a3c690bcd21078d5ccbed8913b3`.
- Development footprint canonical SHA-256 remains
  `999421f6605f8b228cfb8c81895402827692589c4461080780d023763a6ce1f0`.
  Canonical Git blob remains `e66a2d2a9822909a0e92ed535a36a5aa26516ccf`.
  Earlier Windows CRLF hash remains historical provenance.
- Two regression hash assertions corrected to the canonical development
  identity. No electrical, geometric or mechanical assertion relaxed.
- V1 transaction rejected three historical P18 identity failures
  and restored its edits. V2 independently reproduced the P18 CRLF
  discrepancy and corrected both checkout policies.
- User-reported V2 full Windows regression: 812 passed / four failed,
  43.08 seconds. All four failures match the previously recorded
  historical mechanical authority inconsistency.
- No footprint Git blob, production PCB, electrical design, generator,
  historical frozen authority or release permission changed.
- Production PCB SHA-256 remains
  `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B`.
- PH01/PH02-V5 authenticated evidence and shadow PCB identities remain
  unchanged; see the historical checkpoint immediately below.
- Remote Linux regression parity must be independently verified after
  publication. A successful CI correction is not a mechanical pass.
- All four release permissions remain false:
  final_routing, layout_freeze, bom_freeze, manufacturing_release.

**ONE next transaction:** after confirming Linux CI parity, undertake PH03
absolute numbered registration and integrated mechanical qualification
using the authenticated PH02-V5 shadow PCB and retained manufacturer
evidence. Preserve all seven switch centres and accepted TE geometry.
Resolve the four mechanical regression failures only through controlled
mechanical authority supersession.

---

## HISTORICAL — S35B-R02 PH01 / PH02-V5 qualified shadow checkpoint (1 December 2026)

**Status:** seven-control physical schematic implemented; PH01 nominal geometry and PH02-V5 shadow electrical/native roundtrip qualified. Absolute angular registration, production integration and fabrication remain HELD. This is a non-authoritative documentation checkpoint, not design promotion.

- Pre-checkpoint baseline: `aeedb5f40290b3d7d78a504a9e8acea21eb47139`, branch `feature/s35b-r02-seven-control-implementation`.
- Production PCB remains unchanged: `out/kicad/ProjectShellac.kicad_pcb`, 220 x 148 mm, 256 footprints, zero seven-control footprints, zero tracks/vias; SHA-256 `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B`.
- Evidence root: `Dropbox/000_Projects/000_Audio/Shellac_Engineering_Staging/reports` under the local user home.
- PH01: `S35B_R02_PH01_20261130T202829684305Z/PH01_REPORT.json`, SHA-256 `8A1266BCD17C40248016CAE4A4525EF0347700E4011902829BB18E0FA72E0531`. FreeCAD 1.1.4 and KiCad 10.0.7. Both NR01 variants and UB226 matched nine terminal sections each, best residuals 0.0127/0.0127/~0 mm. Geometry only: four mirror/rotation alternatives per family remained. Native footprint import/flip/reload passed; X reflection observed. UB226 six sites; NR01 six contacts plus four isolated bracket sites per switch. Exact numbering/orientation relative to OEM STEP and panel not closed.
- PH01 candidate hashes: `NR01_PH01_DEV_NONFAB.kicad_mod` `9E13F61897AE1C1FC39530D6B752D344742CA240378C3411549A32D23FCBF85B`; `UB226_PH01_DEV_NONFAB.kicad_mod` `842443C134B430D3CCEA176624CFA781676D9472E0065CEC73E7E10974C8AC8B`. Nominal signal pad/drill diameters 1.8/1.0 mm and 2.0/1.2 mm respectively; NR01 bracket lands 3.5 x 1.5 mm, 1.0 mm hole. DFM/tolerance not qualified.
- TE accepted development footprint remains 1.300 mm pad / 0.762 mm drill. Canonical Git blob `e66a2d2a9822909a0e92ed535a36a5aa26516ccf`, SHA-256 `999421F6605F8B228CFB8C81895402827692589C4461080780D023763A6CE1F0`; Windows CRLF checkout SHA-256 `65B97ACC962681E6AD04C053CC19065A0692CAF43F14A99F65EC8577569D0F21`. No change to prior TE continuity or geometry acceptance.
- PH02-V5: `S35B_R02_PH02_SHADOW_V5_20261201T154855088934Z/PH02_REPORT.json`, SHA-256 `FB5596C000D8DE3DC796FCCE16F20DCD8D33407CC1FF00FCD1D9DC3DC55D6E85`. Candidate `candidate/ProjectShellac.kicad_pcb`, SHA-256 `534D5736EE634337FF7FE15E056CD00C316DBCB57C210B124077570B46692501`. **Use this authenticated shadow, not the production PCB, for PH03 development.**
- Native source netlist: `S35B_R02_NKK_MIGRATION_20261130T180306831410Z/candidate/native_netlist.xml`, SHA-256 `08D314B1ABFF8C1F81B8D49A2E642C4F1903F14354C4A93B8FBDFBDE316F9106`. Migration evidence SHA-256 `39422446A97CB1D31DAE0FF7DA398FA0EAA22C650D6976DDD9467F5EF84F41EF`.
- Shadow: 263 footprints; 7 B.Cu controls, 51 numbered electrical sites including explicit NCs, 16 unnumbered mechanical sites, 67 total; zero tracks/vias. Existing footprint geometry and all but two authorised existing pad-net assignments preserved. R4002.2 moved from singleton `unconnected-(R4002-Pad2)` to `ROOT__MONO_AVG`; R4502.2 moved from singleton `unconnected-(R4502-Pad2)` to `ROOT__MONO_R_LEG`, matching native schematic. No production writes.
- Shadow provisional KiCad rotations and centres (mm): SW3001 (76,53,90deg), SW3501 (184,53,90deg), SW3002 (76,86,90deg), SW3502 (184,86,90deg), SW1071 (130,86,90deg), SW801 (130,153,90deg), SW501 (130,118,0deg). These are candidates, not final physical angular registration. F.Cu down, B.Cu controls up.
- Native semantic roundtrip PASS: 129 net-code renumbering records; no semantic differences or non-equivalent angle changes; 67 expected inactive copper wildcard expansions; four active copper layers and both masks preserved. Prior V1-V4 failed evidence retained, not qualification authority.
- Differential DRC: baseline 777, candidate 829; added 63, removed 11. Added/removed: unrouted 55/7; shorts 2/2; solder mask bridges 2/2; silkscreen-over-copper 4/0. The shorts and bridges are the same pre-existing physical R4002.2/C4094.2 (-17V) and R4002.2/R4001.1 conflicts under renamed nets, not new physical switch-induced shorts. Remediate both before routing. C70093 reference overlaps SW3002 pads (3 reports); C30014 reference overlaps SW3001 bracket pad (1). Full baseline DRC still requires review; no clean-board claim.
- Selected-next mechanical architecture: Metcase M5502119 lower G1 carrier, six nominal supports, separate TE three-post spider, 220 x 148 mm PCB. Use existing P16/P19/P21 evidence, not renewed part selection. H802 (148.100001,125.7291) retained. Support XY/Z, seating, apertures, service/access and tolerance stack open. P21 provisional orientation/height not final.
- Current-facing release authority still contains legacy C&K and upper-cover support statements; generator/footprint library, schematic UUID/path relinking, BOM and mechanical source authority need controlled reconciliation. Preserve historical frozen records; do not edit tests merely to obtain green results.
- Last reported full regression (schematic migration): 812 passed / four known historical mechanical failures; ERC eight historical dangling labels, zero warnings. No new full regression or CI result claimed by this documentation checkpoint. Four exact failure IDs retained immediately below in historical section.
- Remaining assurance: absolute NKK/TE numbered registration; integrated mechanical qualification and placement remediation; generator/source/authority/BOM and schematic parity; comprehensive baseline DRC and routing; finished hole/annular ring/mask/stackup DFM; remaining RUN10-RUN14 and gain/personality/PSU/grounding assurance as applicable; independent fabrication package review and explicit release. Distinguish pre-fabrication gates from necessarily post-build bench verification; no reliance on a speculative respin.
- All four permissions unchanged: `final_routing=false`, `layout_freeze=false`, `bom_freeze=false`, `manufacturing_release=false`. NOT FOR FABRICATION.

**ONE next transaction — PH03:** authenticate the V5 shadow and retained OEM/TE/Metcase evidence; close numbered NKK and TE model-to-pad/panel angular registration with independent physical datums and negative controls; qualify integrated PCB/lower carrier/six supports/TE spider/lid seating, clearances, tolerances and service access. Resolve placement conflicts using the qualified constraints, keeping all seven selected centres unless contradictory evidence requires controlled change. Retain all results in evidence and update this checkpoint before production promotion. If symmetry prevents unique numbering, explicitly identify the minimal physical evidence needed; do not infer a label from geometric fit alone. Do not reopen accepted geometry, TE continuity, switch selection or pad size absent contradiction. No release permission conferred.

---

## HISTORICAL — S35B-R02 six NKK physical schematic migration

**Status:** seven-control physical schematic migration verified.
Native PCB installation and fabrication remain HELD.

- Source baseline: `de12fbb324ea449fa6f78dc1a44f93c8854ccdd0`.
- Four NR01 switches use manufacturer C and 1-5 terminals.
- Two UB226 switches use manufacturer 1-6 terminals.
- Treble FLAT positions are explicit NC contacts.
- Raised pushbuttons: BYPASS and RUN.
- Depressed pushbuttons: FILTER IN and MUTE.
- Native translated connectivity partitions unchanged.
- Existing physical TE implementation preserved.
- Native ERC: {'total': 8, 'errors': 8, 'warnings': 0, 'categories': {'label_dangling': 8}}.
- Regression: {'passed': 812, 'failures': ['tests/test_ae071b_native_mechanical_ownership.py::test_ae071b_mounting_holes_are_board_owned_locked_and_output_excluded', 'tests/test_ae071b_native_mechanical_ownership.py::test_ae071b_native_audit_enforces_mechanical_ownership_and_pose', 'tests/test_ae075a_placement_and_sense_cap.py::test_ae075a_native_product_origins_are_inside_edgecuts', 'tests/test_sr043_native_board_audit.py::test_ae071b_board_owned_mounting_holes_are_persistently_protected']}.
- Evidence: `C:\Users\chris\Dropbox\000_Projects\000_Audio\Shellac_Engineering_Staging\reports\S35B_R02_NKK_MIGRATION_20261130T180306831410Z`.
- Evidence JSON SHA-256: `39422446a97cb1d31dae0ff7da398fa0eaa22c650d6976ddd9467f5ef84f41ef`.
- Native production PCB SHA-256: `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B`.
- All four release permissions remain false.

**Next transaction:** reconcile exact NR01 and UB226
manufacturer footprint geometry and board-side registration,
then integrate all seven physical controls into the native
220 x 148 mm PCB without reopening accepted part selection.

NOT FOR FABRICATION.

---

## HISTORICAL — S35B-R02 SCH105 physical migration

**Status:** physical schematic migration verified;
PCB installation and fabrication remain HELD.

- Source baseline: `270ea821e1e798751e1d2b5abec717a50bedf22a`.
- SW501 now uses the physical fifteen-terminal TE symbol.
- Twelve connected terminals and three explicit NC contacts.
- Approved four-mode truth table retained.
- Native KiCad 10.0.7 XML netlist verified.
- Non-SW501 native connectivity partitions unchanged.
- Native ERC: {'total': 8, 'errors': 8, 'warnings': 0, 'categories': {'label_dangling': 8}}.
- Full regression: {'passed': 806, 'failures': ['tests/test_ae071b_native_mechanical_ownership.py::test_ae071b_mounting_holes_are_board_owned_locked_and_output_excluded', 'tests/test_ae071b_native_mechanical_ownership.py::test_ae071b_native_audit_enforces_mechanical_ownership_and_pose', 'tests/test_ae075a_placement_and_sense_cap.py::test_ae075a_native_product_origins_are_inside_edgecuts', 'tests/test_sr043_native_board_audit.py::test_ae071b_board_owned_mounting_holes_are_persistently_protected']}.
- SW501 remains excluded from native PCB population,
  pending physical registration and footprint installation.
- PCB SHA-256 unchanged: `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B`.
- Native evidence directory: `C:\Users\chris\Dropbox\000_Projects\000_Audio\Shellac_Engineering_Staging\reports\S35B_R02_SCH105_MIGRATION_20261130T175011111982Z`.
- Evidence JSON SHA-256: `68ea874d6e766d1dc17f61a27a2e744f29178360783ed2600ff06f81b1842dfd`.
- All four release permissions remain false.

**Next transaction:** migrate the four NR01 and two UB2
controls using manufacturer terminal identities, then integrate
the seven controls into the native 220 x 148 mm PCB.
Do not reopen accepted TE investigations without
contradictory evidence.

NOT FOR FABRICATION.

---

## HISTORICAL — S35B-R02 TE physical symbol staged; integration held (30 November 2026)

- **Authority:** local R02 implementation branch, parent HEAD
  `92b82515b2b27d3cc9a1bf5c53f0417232b0b70d`.
  This entry describes the *transaction based on* that HEAD; the new HEAD is
  printed by the transaction. Push/merge are separate actions.
- **Accepted decision:** TE MRJE3404 development pad Ø1.300 mm, nominal drill
  Ø0.762 mm; nominal annular ring 0.269 mm and minimum copper gap 0.264852 mm.
  Original P18 Ø1.420 mm footprint remains immutable. KiCad 10.0.7 isolated
  shadow clearance findings fell from 40 to zero; 432 unrouted connections
  remained. This is not fabrication qualification.
- **Electrical contract:** `generator/model/te_mrje3404_terminal_map.py`
  maps all 15 labelled terminals, with P3-1/P3-2/P3-4 explicitly NC.
  Local previous transaction reported 5 targeted tests PASS.
- **This transaction:** add a *staged, uninstantiated* native symbol library
  definition `ProjectShellac:TE_MRJE3404_3P4T_Physical` with all 15 named
  manufacturer terminals and corresponding schematic pin contracts. Writer
  handles named pin IDs rather than incorrectly generating numeric 1–15
  aliases. No claim that SW501 has been electrically migrated.
- **Critical open:** replace live 7-pin virtual `SW501` with this 15-contact
  representation, duplicate nets onto every applicable throw, preserve C3
  unused throws NC, and validate actual generated KiCad netlist plus ERC.
  Physical B.Cu/shaft flats angular registration and PCB/DRC/DFM remain open.
- **Other controls:** NR01 four rotaries and UB2 two pushbuttons still require
  manufacturer-labelled symbols, verified footprints, and physical population.
- **PCB:** native 220×148 mm `out/kicad/ProjectShellac.kicad_pcb` SHA-256
  `063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B`;
  256 existing footprints, no seven control footprints, 0 tracks/vias.
- **Regression:** prior reported full suite 785 passed / 4 known historical
  support/outline failures; this transaction runs targeted regression only.
  Do not rewrite frozen SR-040 four-hole authority to force passing tests.
- **Holds unchanged:** `final_routing=false`, `layout_freeze=false`,
  `bom_freeze=false`, `manufacturing_release=false`. NOT FOR FABRICATION.

**Next transaction:** migrate SW501 on SCH105 to real fifteen-terminal nets,
perform native ERC/netlist verification and board-side registration; then
integrate the four NR01 and two UB2 real controls without revisiting the
accepted hardware selections.

---

## S35B-R02 TE 1.30 MM DEVELOPMENT PAD ACCEPTANCE

Decision: Accept TE MRJE3404 circular pad diameter 1.300 mm with nominal
0.762 mm drill as the preferred DEVELOPMENT footprint. Keep the P18 1.420 mm
source immutable. Local KiCad 10.0.7 shadow DRC reported 40 TE copper-clearance
violations before, zero after; 396 to 356 total board DRC violations,
432 unconnected items unchanged. This is NOT a clean-board DRC result.

Separate R02 candidate: `generator/footprints/candidates/TE_MRJE3404_R02_130PAD_DEV_NONFAB.kicad_mod`
Candidate SHA-256: `999421F6605F8B228CFB8C81895402827692589C4461080780D023763A6CE1F0`
Original P18 SHA-256: `9F2CC841DE1A2692A9C461B72E5B1F9A55199A3C690BCD21078D5CCBED8913B3`
Original minimum nominal pad gap: 0.144852 mm.
Revised minimum nominal pad gap: 0.264852 mm.
Revised nominal annular ring: 0.269 mm (unqualified).

Open: manufacturer housing angular registration; verified terminal-to-net
contract; finished hole and annular ring tolerances; native seven-switch
population and full mechanical fit. Routing/layout/BOM/manufacturing holds remain.
The development candidate is NOT installed in the production PCB.

---

## S35B-R02 TE FOOTPRINT CANDIDATE CHECKPOINT

The TE MRJE3404 P18 fifteen-terminal candidate is now retained
as a tracked non-production footprint source asset.

Original candidate SHA-256:
9F2CC841DE1A2692A9C461B72E5B1F9A55199A3C690BCD21078D5CCBED8913B3

Three targeted provenance, terminal-population and
non-installation tests passed.

This candidate is NOT installed on the production PCB.
Housing angular registration, terminal-to-net mapping,
native KiCad DRC and manufacturing tolerances remain OPEN.

R02 regression baseline: 785 passed, 4 failed.
Those four failures concern the obsolete SR-040 four-hole
220 x 140 mm mounting authority.

Selected lower carrier and seven-control implementation
remain in progress.

Final routing, layout freeze, BOM freeze and manufacturing
release remain HELD.

---

## S35B-R02 REGRESSION MIGRATION CHECKPOINT — 2026-11-30

Status: IMPLEMENTATION IN PROGRESS; NOT FOR FABRICATION.

Git baseline before this checkpoint: dd42c07d735a70810195981b2c8c74e923f068d8
PCB SHA-256: 063cbaaadebe333cc04fdaaf3deb39f846bf52d8d0a4ed1187c77e08aa264f3b

Implemented:
- NKK UB2 Mute/Rumble selection in live control models and BOM.
- Selected lower aluminium carrier in control architecture.
- Main PCB native outline 220 x 148 mm.
- H802 relocated to (148.100001, 125.7291) mm.
- Seven panel-to-electrical reference bindings implemented and tested.
- Historical PCB provenance checks separated from current PCB bytes.
- Superseded C&K test assertions corrected.

Full regression (reported 30 November 2026):
785 passed; 4 failed; 789 total.
Targeted regression: 29 passed.

Four remaining failures:
- AE-071B native mounting-hole outline mismatch.
- AE-071B native mounting-hole pose mismatch.
- AE-075A native-board integrity mismatch.
- SR-043 native mounting-hole pose mismatch.

Cause: older SR-040 frozen 220 x 140 mm four-hole contract
does not describe the current 220 x 148 mm board and selected
six-support lower-carrier architecture.

Do not alter historical frozen evidence to manufacture passing tests.

Next implementation priority:
- Integrate physical switch footprints for SW3001, SW3501,
  SW3002, SW3502, SW501, SW1071 and SW801.
- Use verified production terminal mappings and manufacturer CAD.
- Implement the approved lower-carrier mounting arrangement.
- Qualify native KiCad geometry, schematic connectivity and DRC.

Final routing, layout freeze, BOM freeze and manufacturing release
remain HELD.

---

## S35B-R02 IMPLEMENTATION CHECKPOINT — 2026-11-30

Status: PARTIAL IMPLEMENTATION; NOT FABRICATION RELEASED.

Git baseline: 3956ed19d4dda209a4588f8267c865bff4dc4df6
Implementation branch: feature/s35b-r02-seven-control-implementation

Accepted implementation decisions:
- NKK UB226SKG03N-5C for Mute and Rumble.
- TE MRJE3404 channel matrix.
- Four NKK NR01105-series EQ rotaries.
- 220 x 148 mm main PCB and accepted seven-control layout.
- Lower sliding aluminium carrier, six PCB supports and independent TE spider.
- H802 target (148.100001, 125.7291) mm.
- Proceed with placement, routing and electrical verification.

Implemented in this checkpoint:
- NKK UB2 selection migrated in control sources and BOM.
- Lower aluminium carrier selected in control architecture.
- 220 x 148 mm layout-generator defaults.
- Native PCB outline extended to 220 x 148 mm.
- H802 relocated to (148.100001, 125.7291) mm.
- Existing native footprint population retained.

Native PCB SHA-256:
063CBAAADEBE333CC04FDAAF3DEB39F846BF52D8D0A4ED1187C77E08AA264F3B

Still outstanding:
- Seven actual switch footprints and verified pad/net assignments.
- Native mechanical implementation and clearance qualification.
- Full regression, ERC, DRC and electrical verification.
- Physical board routing and manufacturing preparation.

Final routing, layout freeze, BOM freeze and manufacturing release
remain HELD. Do not treat this checkpoint as qualification.

---

# Project Shellac — Persistent Working State

## CURRENT — S35B-R01 recovered P21 evidence, 26 November 2026

**Classification:** RECOVERY CHECKPOINT / DESIGN UNCHANGED /
NOT FOR FABRICATION.

**Source baseline:** develop
82ac3b2fbde031fe77f18610f0a5938bf3c0d95a

- Local develop was fast-forwarded to the above baseline.
- Working tree was confirmed clean after synchronisation.
- P19, P20 and P21 report files exist in Dropbox staging.
- Independently calculated SHA-256 values:
  - P19: A49815B8808DC946569D2D65E41A4FD272CABC9CBE93A5A4FCF56F464F3A3005
  - P20: DB737A18B912EE4C541C424DC6107D09CA563496CC305F8B0A9A640748331F59
  - P21: 7C394B3AE987F2ABFB521628698F81E31ACE05B1814C15382A6175326DBC6FA2
- P21 reports seven installed vendor control instances, zero
  control/control collisions, zero spider/other-control clashes,
  and three aligned support/load-path columns.
- Four cover-proxy intersections and nominal 0.752512 mm
  clearance remain recorded. No tolerance approval is inferred.
- P20/P21 external evidence is retained but not promoted
  into the implemented PCB, generator or BOM.
- The selected 220 x 148 mm PCB and seven-control footprint
  migration remain outstanding.
- Existing selected switch identities, matrix contact progression,
  bracket architecture and support decisions remain unchanged.
- No general switch-geometry reinvestigation is authorised.
- Holds remain: final_routing=false, layout_freeze=false,
  bom_freeze=false, manufacturing_release=false.

**Next engineering transaction:** implement the selected
seven-control PCB configuration in the native design and
its generating sources, with electrical netlist preservation.
Verify actual PCB state before applying changes.

This checkpoint records evidence and implementation status.
It does not qualify manufacturing or supersede design authority.

---


## HISTORICAL — S35B-P19 native TE STEP/KiCad relative registration checkpoint, 23 November 2026

**Classification:** NATIVE FREECAD / KICAD 15-TERMINAL RELATIVE ALIGNMENT PASS; FINAL B.Cu ANGLE AND ASSEMBLY OPEN / **NOT FOR FABRICATION**. **Pre-transaction `develop`:** `aee870b668144ea28df21399607fe6bc4ed95ed1`.

- TE MRJE3404 / 1825537-3 (3P4T) and P14 user-measured detents D1-D4 are unchanged. P16 nominal three-pillar bracket sites and P17/P18 15-pad drawing-derived candidate remain selected-next evidence. Do not repeat component selection, continuity, 2D polar registration or general bracket searches without contradictory evidence.
- **P19 native FreeCAD 1.1.4 PASS:** exact OEM TE STEP one valid fused solid; 15 terminal-tip centres, largest reported site error 0.000006 mm. Opposing nominal bushing flats at STEP local Y=±2.54 mm (5.08 mm across flats). These are relative source CAD data, not final physical angular registration.
- **P19 native KiCad 10.0.7 PASS:** isolated .kicad_mod imported with 15 unique named through-hole pads, scratch PCB save/reload roundtrip, native B.Cu Flip X parity. 47 incorrect mirror/rotation controls rejected for 15/15 perfect site match (best wrong alignment 14/15).
- **Open:** choose/prove the double-D flat-to-real-board B.Cu and panel/bracket assembly rotation/side, full seven-control registered MCAD, true TE holder/retainer fit, plated-hole/copper/mask DFM and 4-layer DRC. These cannot be inferred from a relative 15-site match.
- **Evidence:** Dropbox `reports/S35B_P19_TE_NATIVE_STEP_KICAD_REGISTRATION/P19_REPORT.json` SHA-256 `A49815B8808DC946569D2D65E41A4FD272CABC9CBE93A5A4FCF56F464F3A3005` and its manifest with native FreeCAD, KiCad and shadow-board hashes. OEM STEP SHA-256 `24E75B2DD8187E63EE200F278DD84016C8E705525980846CD78B37AA4FDEB3D9`; P17 `B6038C73605AEF594D437B1A865339CC555F9FFA91B056AE1091F01871A7884C`; P18 `ECBF48E3C6E52167505111A44C9167166C2BE6169EDEB68AE686D5D884FD4C0A`. Detail in `docs/design_pack/AE-076F7H_S35B_P19_TE_Native_Relative_Registration_Rev_A0.md`.
- No PCB, generator, electrical nets, BOM, fabrication footprints, panel apertures or current AE-076B upper-cover authority changed. Selected-next 220x148 mm PCB and lower carrier not implemented. P16 MHTE3 marginal nominal copper-void clearance remains open. Release permissions `final_routing=false`, `layout_freeze=false`, `bom_freeze=false`, `manufacturing_release=false` remain HELD.

**ONE next engineering transaction after the P19 checkpoint is merged and CI passed:** independently register the native TE bushing flat axis with the actual **board-side / bracket-panel double-D angular datum** in an isolated 3D shadow assembly; reject wrong mirror/180-degree rotation, do not repeat the qualified 15 contact positions. Then proceed to full seven-control native MCAD qualification.

**Checkpoint:** only two documentation paths may change; audit, regression, feature-branch push, PR/merge and post-merge CI are distinct gates. This file records the *pre-transaction* source, not its own merge SHA.

---
## HISTORICAL — S35B-P17/P18 TE 15-pad drawing/footprint candidate checkpoint, 23 November 2026

**Classification:** 15 UNIQUE TERMINAL SITES + SOURCE-NUMBERED NON-FABRICABLE KICAD CANDIDATE PASS / NATIVE PLACEMENT AND BOARD MIRROR OPEN. **Pre-transaction merged `develop`:** `3961f3f0b276c1c538c79592b00b672225ac292d`.

- Selected TE MRJE3404 / 1825537-3 **3P4T**, P14 measured detent-to-throw progression, P16 selected 1.5 mm TE three-pillar bracket sites and support architecture remain unchanged. Do not repeat switch procurement downselect, static continuity or general bracket searches absent contradictory evidence.
- **P17 accepted relative correspondence:** Rev A3 `3-4` shaft-end hole drawing and 15 anonymous OEM STEP terminal sites register 15/15, PCD 11.9888 mm; 180-degree wrong rotation and best mirrored orientation each match only 14/15. This is **not yet** absolute body-flat angular registration or installed board-side authority.
- **P18 candidate accepted in isolation only:** 15 uniquely named thru-hole KiCad pads, all 15 report-coordinate read-backs and 47 wrong mirror/rotation negative controls passed. Manufacturer shaft-end (X right,Y up) -> candidate KiCad F.Cu top (X right,Y down); a solder-side display reversal is not an additional board-coordinate mirror. Candidate origin `(130,118)` mm with 0-degree placement is NOT locked.
- Provisional pad Ø1.420 mm, drill Ø0.762 mm, minimum nominal adjacent copper gap **0.144852 mm**. These are **not** fabrication tolerances, installed footprints or verified mask/annulus. Actual KiCad native importer/3D TE STEP register, keyed bushing, PTH DFM, 4-layer DRC and final seven-control assembly remain OPEN.
- **Evidence:** P17 report `B6038C73605AEF594D437B1A865339CC555F9FFA91B056AE1091F01871A7884C`; P17 site table `BEA68B16B710EF8B15A3B2EAC4B417D02AFADEBDA0158EC802B2B7DDA11E11F2`; P18 report `ECBF48E3C6E52167505111A44C9167166C2BE6169EDEB68AE686D5D884FD4C0A`; P18 candidate KiCad footprint `9F2CC841DE1A2692A9C461B72E5B1F9A55199A3C690BCD21078D5CCBED8913B3` (all SHA-256, relative to `Shellac_Engineering_Staging/reports/` at P17/P18 paths recorded in `docs/design_pack/AE-076F7H_S35B_P17_P18_TE_15Pad_Candidate_Disposition_Rev_A0.md`). P16 support-site report `31E2878CDE5CE70C2AA6C65C6A693F7D8753785DB8AF2BDC84C5A5B83287DBE1` remains accepted with MHTE3 thin DFM margin.
- **NO native design-source changes:** the governed PCB, schematic, generator, BOM, wiring, manufactured sheet metal, AE-076B upper-cover support authority and all panel drilling remain untouched. The selected-next 220x148 mm lower-carrier board, TE bracket and NKK UB2 conversions are **not implemented**. All four holds remain `final_routing=false`, `layout_freeze=false`, `bom_freeze=false`, `manufacturing_release=false`.

**ONE next engineering transaction after this documentation checkpoint merges and CI is verified:** independent **native KiCad + TE STEP registration of P18 terminals**, with explicit shaft/flats datum and F.Cu/physical B.Cu mirror/rotation negative controls; retain only non-fabrication shadow geometry. Then proceed to the fully registered seven-control native mechanical assembly. Do not manufacture or migrate the footprint from this documentary checkpoint.

**Checkpoint proof:** validate only two documentation files changed, full tests/audit, feature branch commit/push, PR, CI and remote merged `develop` SHA. This section contains the pre-checkpoint baseline, not its own merge SHA.

---
## HISTORICAL — S35B-P16 nominal TE bracket-site checkpoint, 23 November 2026

**Classification:** SELECTED-NEXT NOMINAL GEOMETRY ACCEPTED / NO PHYSICAL PCB MIGRATION / NOT FOR FABRICATION. **Pre-transaction governed `develop`:** `33494f18b610571a2ed3cabea402a306c8781aeb`.

- The selected TE MRJE3404 / 1825537-3, physical P14 static contact results and 3P4T mode truth table are **unchanged**. Do not reopen component down-selection or repeat the continuity test absent contradictory evidence.
- The **three-pillar independent 1.5 mm aluminium spider is retained** for the selected-next lower-carrier architecture. Nominal shaft centre `(130,118)` mm. P16-selected candidate supports: MHTE1 `(145.343,149.458)`, MHTE2 `(91.085,125.059)`, MHTE3 `(149.572,88.984)` mm in KiCad XY. The MHTE2 move relative to the earlier F4Z site is `10.307764` mm. No PCB support-hole change is implemented.
- P16 user-executed read-only native FreeCAD 1.1.4 result `P16_NOMINAL_SITE_PASS_OTHER_QUALIFICATIONS_OPEN`. Native 1.5 mm bracket is a valid single solid; nominal bracket, pillars and 220×148×1.6 mm shadow PCB have zero volumetric intersection with the authenticated uncut Metcase model under the conditional historical registration. The TE shaft lies inside the three-pillar triangle (area `1692.190832 mm²`).
- **Pillar copper/courtyard results** against the pinned 256-footprint, 584-numbered-pad existing board (provisional Ø10 mm all-copper void and Ø8 mm passage): MHTE1 6.592881 / 7.369216 mm; revised MHTE2 2.549380 / 2.765000 mm; MHTE3 1.664993 / 2.371501 mm. The original MHTE2 failed at −1.930798 / −2.150000 mm. Revised MHTE2 nine-sample ±0.25 mm XY grid min copper gap is 2.263783 mm; this is NOT a complete tolerance analysis.
- **Important DFM margin:** MHTE3 is only `0.164993 mm` above the *provisional* minimum 1.5 mm pad-to-void criterion. This is nominal pass only; tolerance-inclusive finished copper clearance and fastener DFM remain CLOSE_BEFORE_FAB. Do not infer MHTE3 tolerance qualification from the MHTE2-only sensitivity screen.
- **TE/plate source-model limitation:** the genuine TE STEP fuses fastening hardware into one solid. Its 108.392536 mm³ overlap with the candidate plate cannot prove bare-switch interference or acceptable bearing/retainer engagement. The double-D bore, clamp, O-ring, screws, head lands, access, loading and deflection remain open.
- **Other selected-next, not implemented:** lower Metcase G1 1.5 mm aluminium carrier plus 2 mm reinforcement; 220×148 mm main PCB; six nominal 16 mm PCB supports (not frozen); four NKK NR01 controls; two direct-mounted UB226SKG03N-5C controls; H802 candidate B at `(148.100001,125.7291)`. Source/BOM still implement C&K mute/rumble and the current AE-076B upper-cover mechanical authority. No seven-control fully registered 3D qualification has passed.
- **Evidence:** Dropbox `Shellac_Engineering_Staging/reports/S35B_P15_TE_BRACKET_NATIVE/P15_REPORT.json` SHA-256 `305E72657D3663259AE8FF6FD67BA45D589C88A1022C0BDB549A68C4F45BB555`; `reports/S35B_P16_TE_BRACKET_SITE/P16_REPORT.json` SHA-256 `31E2878CDE5CE70C2AA6C65C6A693F7D8753785DB8AF2BDC84C5A5B83287DBE1`; P16 manifest SHA-256 `8230C1DE6CA3279ECA261FCAD6C47D50846159E526F64EC8EF0CF350E7883FA3`. The P16 design-pack disposition is `docs/design_pack/AE-076F7H_S35B_P16_TE_Bracket_Nominal_Site_Rev_A0.md`.
- **No changes** to native KiCad PCB, footprints, CAD, BOM, generator, current authority, released support datum or drilling instructions. `final_routing=false`, `layout_freeze=false`, `bom_freeze=false`, `manufacturing_release=false` remain explicitly HELD.

**ONE next engineering transaction after this checkpoint is merged and CI verified:** reconcile the actual TE Rev A3 manufacturer numbered 15-terminal layout and existing third-party 15-pad footprint into one explicitly transformed B.Cu shaft/terminal-view anti-mirroring contract. Then register all seven real controls in a single native mechanical assembly. Do **not** run further broad TE-bracket searches or rework already closed P14/P16 evidence.

**Checkpoint verification:** this document records the pre-transaction source and authenticated external evidence, not its own merge. Verify the allowed-path diff, full pytest, authority audit, feature commit, PR, CI and merged `develop` SHA before regarding it as installed.

---
## HISTORICAL — S35B-P14 user-reported TE static continuity checkpoint, 18 November 2026

**Classification:** PHYSICAL SAMPLE STATIC CONTACT EVIDENCE ACCEPTED / NOT FOR FABRICATION. **Source parent develop:** `a097987a8ebd1c360defb5e90bad2308e1bd9951`. This is a candidate checkpoint until governed merge; all earlier CURRENT headings below are historical snapshots.

- Purchased TE MRJE3404 three independent commons C1/C2/C3 reportedly select their respective numbered throw 1 at full CCW D1, then throw 2 at D2, 3 at D3 and 4 at D4 full CW. Non-selected throws and inter-pole commons were reported open-circuit. The reported 0.15 ohm closed reading is two-wire probe-limited and is NOT a 30 milliohm contact-resistance qualification.
- Static truth-table evidence: `docs/design_pack/AE-076F7H_S35B_P14_TE_Matrix_Physical_Continuity_Rev_A0.md`. Four identified JPEG image SHA-256 values are recorded there. The original measurement is user-reported; no calibrated instrument trace or dynamic timing trace exists.
- Manufacturer-qualified BBM designation is retained; physical transition timing is NOT bench-proven. Operational MUTE -> MATRIX -> RUN remains. RUN12 remains open.
- Functional contact-to-net table is proposed, not native 15-pad implementation. B.Cu shaft-view versus terminal-view mirroring, TE footprint geometry, solder/clearance and full seven-control MCAD remain OPEN. Unused Pole C throws 1/2/4 are NC, not 0VA.
- Source-controlled selected-next design and implemented hardware remain differentiated as in S14. NO PCB, BOM, generator or release control edits are authorised. `final_routing=false`, `layout_freeze=false`, `bom_freeze=false`, `manufacturing_release=false` remain closed.

**ONE next action:** reconcile the TE Rev A3 `3-4` shaft-view recommended hole layout against numbered physical terminals and the intended B.Cu footprint; then proceed to registered seven-control native 3D qualification. Do not repeat physical static continuity tests without contradictory evidence.

**Checkpoint proof after merge:** isolated candidate pytest, authority audit, allowed-path diff, source SHA, commit/PR/CI and merge SHA must be independently verified. Dropbox photographic evidence is retained outside Git; verify archive hashes before treating the archive as installed.

---

## HISTORICAL — S35B-S14 reconciled current-specification checkpoint, 18 November 2026

**Classification:** CURRENT SELECTED-NEXT DOCUMENTARY STATUS / NOT FOR FABRICATION. **Source parent develop:** `7f13ac9f71bf4b73ce387c30bef02c42ef433c83`. This checkpoint becomes installed only after its own PR is merged and the result independently verified. All earlier CURRENT headings below this point are historical snapshots, not current design authority.

### Design and authority reconciliation

- **Selected matrix part retained:** TE `MRJE3404` / `1825537-3`, true **3P4T BBM**. Governed electrical 3P4T design/4-mode truth table: `AE-041 A1`; later exact-part supersession: `AE-076F4C`. The historical 4P4T architecture and C&K matrix-part preference do not govern.
- **Implemented vs development separated:** Live generator/BOM still specify C&K `7201SYCBE` for Rumble/Mute and governed upper-cover PCB support; candidate next NKK `UB226SKG03N-5C` ×2 direct PCB/no raiser, lower G1 aluminium carrier, six nominal 16 mm pillars, 220×148×1.6 mm board. NONE of the new control footprints, lower support geometry or board depth has been migrated to the native PCB.
- **Selected development controls:** four unchanged NKK NR01105ANG13 switches with AT3009 knobs; TE independent 1.5 mm plate/three adjustable supports; local relief only for demonstrated clearance failures. Carrier retention Option B removable groove stops; Option A extended edge rails fallback. Exact stops, plate height, full tolerances, cover and H802 B mating/service remain held.
- **Physical TE evidence:** user provided switch photograph and approximate A=11 mm shoulder-to-tips, B=27 mm shoulder-to-shaft end, threaded bush 6.5–7 mm with opposing flats and O-ring shoulder. Actual 15-terminal continuity and detent-to-throw mapping not yet recorded. Do not confuse selected part configuration with verified physical terminal mapping.
- **New authoritative selected-next view:** `docs/specifications/SHELLAC_CURRENT_TECHNICAL_SPEC_Rev_A0.md` and `config/decisions/current_spec_manifest.yaml`. Decision index makes AE-076F4T historical selected-next and adds AE-076F7H-S14; historical design documents are preserved. `tools/SHELLAC_CHAT_HANDOVER.py` now reads actual status rather than retaining a stale October snapshot.
- **Evidence:** `AE-068 RUN05` documented steady-state matrix model pass, but RUN10/RUN12 and real hardware remain open. User-run P06 native face/topology survey passed within its limited scope; later P10–P13 non-governed screens are not a full installed-assembly acceptance.
- **No physical source changed by S14:** BOM, generator, KiCad PCB, release gate YAML, manufacturer CAD and enclosure geometry remain untouched. Governing PCB SHA256 `6824B2C311173046E0FD8EC782D8A61BA017CA2CC359CC7A17179252B28F81A2`.
- **All holds:** `final_routing=false`, `layout_freeze=false`, `bom_freeze=false`, `manufacturing_release=false`. No automatic release on merge.

### One next transaction after merge / living-handover promotion

**P14 physical TE continuity test:** determine all three commons, twelve throws, CCW/CW four-detent order and BBM transition behaviour using the purchased switch and manufacturer numbered drawing. Then resume fully registered native seven-control assembly qualification; do not repeat completed historical STEP imports.

**Checkpoint proof to append after local work:** isolated-branch full regression, configuration audit, diff and allowed-files-only gate; exact candidate commit, PR/CI and merge commit must be verified externally before calling this checkpoint current.

---
## HISTORICAL — F7H-P02E-S35A integrated mechanical qualification checkpoint, 11 November 2026

**Classification:** INFORMATIONAL / DEVELOPMENT_NOT_FOR_FAB.
**Purpose:** Reconcile S21–S34 handover evidence and establish the next integrated mechanical qualification transaction.

### Verified governed configuration

- Pre-transaction develop HEAD: `7dbbd972db0f49fe84c65afd552df3f07abc690a`.
- S34 user-executed read-only preflight: PASS; develop clean; local origin/develop tracking ref equal to HEAD.
- Governed native PCB SHA-256: `6824B2C311173046E0FD8EC782D8A61BA017CA2CC359CC7A17179252B28F81A2`.
- Installed external living handover SHA-256: `61A3026B55C5B1E70980039AD0AFF1EA163745ABE2D2A9275D22C1FDA567936E`.
- Current implemented mechanical support authority remains AE-076B. No support-architecture supersession or physical PCB migration has occurred.

### Selected development configuration — not implemented

- Symmetric seven-control layout: Bass L/R `(76,53)/(184,53)`; Treble L/R `(76,86)/(184,86)`; Rumble `(130,86)`; Matrix `(130,118)`; Mute `(130,153)` mm in KiCad XY.
- Proposed 220 x 148 x 1.6 mm single PCB; current governed board remains 220 x 140 mm.
- Proposed independent lower Metcase G1 carrier, separate TE spider/plate and independent PCB and UB2 switch support.
- TE MRJE3404 is the governed selected matrix part; NKK UB226SKG03N-5C x2 is a development substitution for the currently governed C&K toggles.
- H802 selected lead development placement is `(148.100001,125.7291)` mm, S33 B (+8,+8), unchanged orientation, with all three local F.Cu keep-outs translated.
- H802 A (+4,+4) and prior left/up alternatives remain fallbacks only against identified B failures.

### Evidence and scope limitations

- S27 archive SHA-256: `DE67D5A6107F453295800C783B50C8BF62F9666CF4409EC9ADA3C28664556639`.
- S33 isolated-candidate archive SHA-256: `37564EF66ACEAA24999196577DAAA228B0716A74F3679E4113279BBBCCB91687`.
- S33 candidate B native PCB SHA-256: `EA6204EA4904C618CD66F6231BD232EA776B40FA58FE11C7500B6DD825594D44`.
- S33 B reports 356 KiCad DRC violations, 432 unconnected and zero footprint errors. Baseline-differential violation identities remain unqualified.
- S32 projected Matrix/H802 separation 7.1906 mm is not a native installed 3D clearance.
- Available native STEP sources include Metcase G1, NKK rotary and UB2 controls, TE Matrix and historical F3X/F4A carrier/support models.
- Historical F3X/F4A geometry remains NONBINDING_NOT_FOR_FAB.
- Genuine installed connector mating/cable withdrawal, UB2 physical Z-stack, seven-control assembly, carrier load path, tolerances, copper, service access and cover-removal geometry remain OPEN.
- The historical 1.51 mm STEP substrate does not supersede the current 1.6 mm native PCB thickness.
- S27/S33 archive inspection is not a local FreeCAD 1.1 installed-assembly PASS.

### Retained release and assurance holds

- `final_routing=false`
- `layout_freeze=false`
- `bom_freeze=false`
- `manufacturing_release=false`
- RUN08–RUN14, independent design assurance and remaining electrical, DFM and service-access obligations remain active.

### One next engineering transaction

F7H-P02E-S35B: read-only integrated native mechanical qualification using authenticated existing evidence. Register H802 B, the genuine TE Matrix and both NKK UB2 models, all four NKK rotaries, the 220 x 148 development substrate, G1 carrier/spider candidates, neighbouring components, mating/service volumes, fasteners and cover. Produce explicit PASS/FAIL/OPEN findings. Compare fallback H802 locations only against proven B blockers. Preserve all governed design and release holds.

**Checkpoint status:** ISOLATED_DOCUMENTATION_CANDIDATE; review, regression, commit, remote integration and CI not yet completed.

---
## HISTORICAL — F7H-P02B authenticated geometry constraints, 9 November 2026

**Classification:** NON-AUTHORITATIVE / INFORMATIONAL_NOT_FOR_FAB. Physical mechanical qualification HELD.

### Governed configuration
- Pre-transaction `develop` HEAD: `8200169f8a1e24eb3eedf5263a7e6a086932a676`.
- F7H-P02A merged under PR #4; prior checkpoint and evidence retained below.
- Current mechanical authority: AE-076B, six PCB supports attached to removable upper cover.
- Selected-next, NOT IMPLEMENTED: independent lower G1 carrier, 220 x 148 x 1.6 mm PCB, six 17 mm M3 supports, separate three-pillar TE mounting plate.
- Governed native PCB remains 220 x 140 mm. No CAD, routing or PCB migration authorised.

### F7H-P02B native results
- FreeCAD 1.1.4 execution: `NOMINAL_CONSTRAINTS_REPRODUCED_NOT_QUALIFIED`.
- Authenticated Metcase STEP SHA-256: `9bf09314db1e8ffb596c27cceecb932141d3e43ba8d5ca4998fd4d16411b91fa`.
- True side extrusions recovered as solids 36/37. Cover solids 38/39 and end-panel solids 40/41 distinguished.
- G1 opening: 1.999996 mm. Opposing inner extrusion faces: 236.000010 mm. Internal longitudinal span: 229.000 mm.
- Historical F4R PCB placement reproduced: 36.5 and 44.5 mm nominal end margins; centre shifted -4.0 mm relative to internal midpoint.
- Front/rear physical identification and justification of the asymmetric offset remain UNVERIFIED.
- With an assumed 1.5 mm sheet and 17 mm pillar-to-F.Cu relationship, nominal PCB F.Cu cover depth spans 14.352518–14.852514 mm.
- An exact 13.9 mm historical depth would require calculated pillars of 17.452518–17.952514 mm under this conditional stack convention.
- The 13.9 mm datum has NOT been re-established as the governing switch installation requirement.
- Historical P02A bottom-anchored sheet placement leaves 0.045002 mm nominal lower-lip clearance. Top-anchored placement has -0.044998 mm lower-lip interference; midplane is effectively tangent.
- Five discriminator negative controls passed, including cover/rail identity, excessive sheet thickness, impossible longitudinal translations and historical depth mismatch.
- No real sheet-contact bearing, stack tolerances, switch installation, connector-defined front/rear orientation or positive clearance accepted.

### Durable Dropbox evidence
- Archive: `/000_Projects/000_Audio/Shellac_Engineering_Staging/reports/F7H_P02B_GEOMETRY_CONSTRAINTS/`.
- Report `SHELLAC_F7H_P02B_NATIVE_DATUM_CONSTRAINTS.json` SHA-256: `0154c660aa13a86b1f2e90f86a89ff148e33f610803255f9a56a0bf1aa48d658`.
- Worker `SHELLAC_F7H_P02B_NATIVE_WORKER.py` SHA-256: `997bfd51d0ecb6cb042fb1eb6b9dbadfa22292eaaf75d9c234bf2fa7e0f64e57`.
- Manifest `SHELLAC_F7H_P02B_EVIDENCE_MANIFEST.json` SHA-256: `a59bfc92c029c4398ea46013d11c8eca0e04ae6cd526331d7714ea951075f36a`.
- Source F3V evidence SHA-256: `ed2388e21272d1b0e9c3b19b5ebb9c5dc5e4edc6470f48cf2728f784c4357317`.
- Source F4R evidence SHA-256: `3228428017913390c31d520194bb7f66fc7e0dc1009ca0c41accd8dbcc905c95`.
- Source F7H-P02A report SHA-256: `30a084a6bb14d2ff458b8edb26578d264b00f40c2d41001197e4430b9184566c`.
- Local source and archive hashes validated by the PowerShell evidence transactions.

### Release holds and next engineering action
- `final_routing=false`; `layout_freeze=false`; `bom_freeze=false`; `manufacturing_release=false`.
- No manufacturing release, support geometry freeze, PCB modification or architecture supersession.
- **Next bounded engineering transaction:** F7H-P02C — establish the actual NKK/C&K switch installation Z-stack, including the controlling panel-to-PCB face datums, and compare with the G1/17 mm candidate using authenticated dimensions. The longitudinal connector registration remains a separate outstanding gate.
- Use source-controlled mechanical authority and manufacturer geometry. Do not assume that historical 13.9 mm F.Cu depth is mandatory or substitute 18 mm pillars without proof.

**Checkpoint verification:** This records the pre-transaction baseline and evidence identity, not the resulting commit or merge. Independently verify Git, PR and CI integration.

## HISTORICAL — F7H-P02A authenticated datum survey, 9 November 2026

**Classification:** NON-AUTHORITATIVE / INFORMATIONAL_NOT_FOR_FAB. Datum registration HELD.

### Governed configuration
- Pre-transaction `develop` HEAD: `b989272124002ade5ab9588fef29d485b772e046`.
- Prior F7H-P01 evidence checkpoint integrated through PR #3; report and historical context retained below.
- Current implemented mechanical support authority: AE-076B, six PCB-to-removable-upper-cover supports.
- Selected-next, NOT IMPLEMENTED: independent G1 lower carrier, 220 x 148 x 1.6 mm PCB, six 17 mm support pillars, independent three-pillar TE mounting plate.
- Current native PCB remains 220 x 140 mm, not the candidate 220 x 148 mm shadow substrate.

### F7H-P02A authenticated evidence
- Native FreeCAD 1.1.4 survey completed: `DATUM_SURVEY_COMPLETE`; registration NOT QUALIFIED.
- Authenticated Metcase source STEP: SHA-256 `9bf09314db1e8ffb596c27cceecb932141d3e43ba8d5ca4998fd4d16411b91fa`.
- Overall imported assembly bounding box: X 264.008066, Y 95.204806, Z 250.000000 mm.
- F4R versus bounding-box-centred offset residual: X -0.002585 mm, Z +4.000000 mm.
- Drawing-envelope mismatch is accounted for at nominal cover level by historical F3U solid inventory; overall STEP extents include additional hardware.
- Physical front/rear handedness and selected board longitudinal placement remain UNVERIFIED.
- Historical AE-076F3V genuine G1 lip geometry: upper Y -65.264195 mm, lower Y -67.264190 mm; slot opening 1.999995 mm; nominal groove-back width 241.000 mm. This geometry was not requalified by P02A.

### Conditional 17 mm mechanical sensitivity
- If the modelled PCB bottom is 17 mm above the upper face of a nominal 1.5 mm G1-engaging sheet, the P02A bottom-anchored placement leaves approximately 0.045 mm lower-lip clearance.
- Under the same unverified convention, top-anchored placement penetrates the lower lip approximately 0.045 mm; midplane placement is approximately tangent.
- These are DERIVED NOMINAL HYPOTHESES, not tested sheet positions or positive tolerance margins.
- No 17 mm support stack or sheet bearing datum accepted.

### Durable evidence location
- Dropbox root: `/000_Projects/000_Audio/Shellac_Engineering_Staging/reports/F7H_P02A_DATUM_SURVEY/`.
- Report `SHELLAC_F7H_P02A_DATUM_SURVEY.json`: SHA-256 `30a084a6bb14d2ff458b8edb26578d264b00f40c2d41001197e4430b9184566c`.
- Worker `SHELLAC_F7H_P02A_DATUM_WORKER.py`: SHA-256 `86e20adea38d13e07d6b2e45cb6330d0711acfc6b32cea5d0b2b7ded8957306a`.
- Manifest `SHELLAC_F7H_P02A_EVIDENCE_MANIFEST.json`: SHA-256 `36d603418222c2f491b23cbbefdb0a05012aabfe7e32198c372a42dac0439a22`.
- Source references: `SHELLAC_AE076F3U_NATIVE_METCASE_SECTION_INVENTORY.json` and `SHELLAC_AE076F3V_G1_FABRICATED_FRAME_DATUM_READONLY.json` in Dropbox reports.
- Source bytes verified locally during evidence archival and again before this checkpoint transaction.

### Outstanding qualifications and single next action
- Full native orientation, longitudinal placement, cover datum and genuine G1 sheet-contact face remain open.
- Nominal and worst-case vertical rail engagement, switch shaft/nut stacks, retention and service clearances remain open.
- No populated-board/carrier full-assembly qualification, manufacturing geometry or PCB migration.
- `final_routing=false`, `layout_freeze=false`, `bom_freeze=false`, `manufacturing_release=false`.
- **Next transaction:** F7H-P02B read-only, source-reconciled longitudinal placement and 17 mm carrier-stack geometric feasibility, with explicit G1 face/contact definitions and tolerance negatives. No source design changes.

**Checkpoint verification:** This entry records the pre-transaction baseline and evidence identity; independently verify commit, PR, CI and merge. No self-certification of integration.

## HISTORICAL — F7H-P01 native substrate evidence, 9 November 2026

**Classification:** NON-AUTHORITATIVE / INFORMATIONAL_NOT_FOR_FAB.

### Governed baseline
- Pre-transaction develop HEAD: `fc1d89f6beff8268ad9622a0aa6dd542286bcdfb`.
- PR #2 merged as `fc1d89f6beff8268ad9622a0aa6dd542286bcdfb`; continuity policy installed and post-merge CI passed.
- Current controlled mechanical authority: AE-076B, six supports to removable upper cover.
- Selected-next, NOT IMPLEMENTED: independent G1 lower carrier, 220 x 148 x 1.60 mm PCB, six 17 mm PCB supports, separate three-pillar TE plate.
- Current governed PCB remains 220 x 140 mm; SHA-256 `6824b2c311173046e0fd8ec782d8a61ba017ca2cc359cc7a17179252b28f81a2`.

### F7H-P01 native evidence
- Outcome: PASS_NOMINAL_SUBSTRATE_ONLY, on FreeCAD 1.1.4.
- Metcase native solid count: 42.
- Shadow substrate: 220 x 148 x 1.60 mm, six support openings and three provisional TE passages.
- Three historical vertical registration variants tested; each returned zero volumetric intersection with imported Metcase geometry.
- Historical F4R coordinate transform was reused, NOT independently validated.
- Evidence location (Dropbox):
  `/000_Projects/000_Audio/Shellac_Engineering_Staging/reports/F7H_P01_NATIVE_SUBSTRATE/`
- Report: `SHELLAC_F7H_P01_NATIVE_SUBSTRATE_READONLY.json`; SHA-256 `6349312a159d358bd6eed4ad408c1704d51d28e8f4cbe647a293ddb13f4b3661`.
- Worker: `SHELLAC_F7H_P01_NATIVE_SUBSTRATE_WORKER.py`; SHA-256 `167beec9053c1ab6272266aa3054369a2b40249e98d69443c9de5f092d426fce`.
- Manifest: `SHELLAC_F7H_P01_EVIDENCE_MANIFEST.json`; SHA-256 `a2c2d22c053b124dd217bdbd4867d1b49ccaf17c3d41f3aad9568d1aeae5c209`.
- Metcase STEP SHA-256: `9bf09314db1e8ffb596c27cceecb932141d3e43ba8d5ca4998fd4d16411b91fa`.
- Archived report, worker and manifest located in Dropbox and their contents reviewed; local PowerShell SHA-256 checks repeated during checkpoint preparation.

### Qualification boundary
- No independent world-coordinate registration or physical datum acceptance.
- No populated PCB, carrier, panel apertures, switch mounting, fasteners or mating harness.
- No demonstrated positive minimum clearance, tolerance stack, structural integrity, service access or four-layer DRC.
- Zero nominal intersection is not complete-assembly acceptance.
- Historical F4Z/F5A-F5E candidate evidence remains indexed in the preceding HISTORICAL checkpoint; do not rediscover it as a new investigation.

### Release and continuation
- final_routing=false; layout_freeze=false; bom_freeze=false; manufacturing_release=false.
- No CAD, PCB, schematic, generator, BOM or design-authority changes.
- **Next bounded engineering transaction:** F7H-P02, independently verify the Metcase-to-native-PCB coordinate transform and board vertical datum before qualifying populated-board or carrier interference. Preserve provisional geometry and negative controls.

**Checkpoint verification:** This section records the pre-transaction baseline and evidence identity. Verify the resulting Git commit, PR, merge and CI independently; this document does not certify its own integration.

## HISTORICAL — F7H engineering-continuity checkpoint, 8 November 2026

**Classification:** NON-AUTHORITATIVE execution index. No design, PCB, CAD or manufacturing promotion.

### Governed baseline and completed integration

- Verified local `C:\Engineering\Shellac` on clean `develop` at pre-checkpoint HEAD `502ea3e916d61dd6eb882895c2d20ab87a8117f8`; matched `origin/develop` at the last local synchronisation.
- GitHub PR #1 merged into `develop`; merge commit `502ea3e916d61dd6eb882895c2d20ab87a8117f8`. Merge CI run 42394459320 passed.
- F7G evidence regression installed: five changed files; historical U1–U5 reports remain NONBINDING. Historical source register `config/mechanical/ae076f7g_shunt_access_evidence.yaml`.
- Current governed KiCad PCB SHA-256 `6824b2c311173046e0fd8ec782d8a61ba017ca2cc359cc7a17179252b28f81a2`; implemented outline 220 x 140 mm, 256 footprint instances, seven switch footprints not yet implemented.

### F7H authenticated model sources

- Metcase `M5502119.stp`: SHA-256 `9bf09314db1e8ffb596c27cceecb932141d3e43ba8d5ca4998fd4d16411b91fa`; user verified exact local file under `mechanical/mcad/vendor/cache`.
- NKK `NR01105ANG13-2A.stp`: SHA-256 `ede38fcc6f51791ed8f7f5ed2f524df8f6ef7ce1a19778bad2c52d4b380f84cd`; user verified internal STEP in `source_evidence/NKKSWITCHES_NR01105ANG132A.zip`.
- NKK `NR01105ANG13-2C.stp`: SHA-256 `29fecfb6c2b523e49884b4cfcbcbd633b32d0f55a27d15718e3dadca09ceb678`; user verified internal STEP in `source_evidence/NKKSWITCHES_NR01105ANG132C.zip`.
- TE `c-1825537-3-a-3d.stp`: SHA-256 `24e75b2dd8187e63ee200f278dd84016c8e705525980846cd78b37aa4fdeb3d9`; user verified internal STEP in `source_evidence/ENG_CVM_CVM_1825537-3_A.3d_stp (1).zip`.
- Dropbox source root: `000_Projects/000_Audio/Shellac_Engineering_Staging/`. Manufacturer hashes verify source identity, not full assembly fit. FreeCAD 1.1 Python installation was reported present.
- Historical F6H carrier STEP not found in the searched locations; its old 228 x 156 mm PCB assumption is not current product geometry.

### Selected-next mechanical candidate and source chain

- Current controlled support authority remains AE-076B: six PCB-to-removable-upper-cover supports. No formal supersession.
- Selected-next: Metcase G1 independent lower carrier; 220 x 148 x 1.6 mm PCB; six 17 mm M3 PCB supports; separate 1.5 mm TE plate on three independent pillars; four NKK and two C&K toggles direct to the single PCB.
- F4Z verified historical candidate PCB SHA-256 `1199112d3238489c282fb0d078c2effb34e08cf36dda67969114a4a1ecd6fd5f`, under Dropbox `transactions/AE-076F4Z_FIX2_EQUILATERAL_LOCKED_CANDIDATE_NOT_FOR_FAB/`.
- F4Z equilateral TE pattern: centre (125,118), 35 mm radius; MHTE1 (140.343,149.458), MHTE2 (90.085,115.559), MHTE3 (144.572,88.984), coordinates in KiCad XY mm. Earlier F4T non-equilateral pillar coordinates remain historical, not the primary candidate.
- F5A preview SHA-256 `7dcc3911aebf47cd70a998738357ada1c1dfdd97e037f032246e89ba62077f85`: six paired L/R component movements, C7701/C7201, C75094/C70094, TP7504/TP7004. All six original footprint positions independently observed unchanged on current native PCB. Historical 1.638 mm minimum copper-void screen is nominal only.
- F5B preview SHA-256 `c7b4183c0700e3da0c74506eb2dcbfed066916b298288a6ed808b1462337d540`: provisional seven-switch body witnesses.
- F5C preview SHA-256 `a804526e5f8904d1d9f5e5927e249602d190122ee0ea9c95913d258fc3fdd92f`: 67 unnumbered physical-site witnesses. F5E historical report records 51 contact-site registrations without verified vendor numbering/net assignments.
- F5A/F5B/F5C/F5E records are under their named `AE-076F5*` Dropbox transaction folders. They predate current PCB changes and are NOT FOR FAB. None may be promoted without fresh reconciliation.
- U5 historical candidate broad shunt handwell `(145,12)-(211,60)` mm is NONBINDING; no complete-assembly, real finger-grip, structural or harness qualification.

### Outstanding qualification and next action

- Full native FreeCAD assembly on reconciled current-source 220 x 148 mm shadow PCB: authentic Metcase, true seven-switch orientations and manufacturer solids, TE retainer/plate/fasteners, C&K provisional bodies clearly identified, six PCB supports, connector mates and cable envelopes.
- Verify underside/cover registration, mechanical interference, positive worst-case NKK flange clearance, C&K threaded retention, carrier windows/stiffness, G1 capture, hardware access and actual shunt-service motion.
- Preserve true numbered B.Cu switch-contact mapping, electrical parasitic/RUN08–RUN14, four-layer DRC and independent assurance as separate gates.
- Governing holds in `config/release/ae071_prerouting_hold.yaml`: `final_routing=false`, `layout_freeze=false`, `bom_freeze=false`, `manufacturing_release=false`.
- **Next bounded engineering transaction:** current-board-based, read-only F7H native registration/assembly qualification. No older F4Z/F5A–F5E reconstruction or further manufacturer download is required merely to recover known history.

**Checkpoint verification:** This entry records the pre-transaction baseline. Verify subsequent commit, PR and CI status using Git and GitHub; this document does not certify its own integration.

## HISTORICAL — AE-076F7G evidence-regression checkpoint, 7 November 2026

**Authority:** NON-AUTHORITATIVE execution index only. Current governed design/configuration/release files take precedence. This entry records a reviewed feature branch, not a promoted design or manufacturing baseline.

### Verified Git and qualification

- GitHub PR **#1** (`AE-076F7G — Integrate nonbinding mechanical evidence regression`) is an **open draft** targeting `develop`; it has **not** been merged. The initially verified feature commit is `e12c1d4150d0bcb681b0b7f8b871604d35f3e757` on `feature/ae076f7g-mechanical-evidence-regression`.
- Governed `develop` and `origin/develop` were checked at `4274622e34578a9d9d36761b441ec183dc736c3a`, with the Windows governed checkout reported clean. Do not treat this recorded hash as a substitute for a fresh preflight at the next transaction.
- At commit `e12c1d4`, local isolated-worktree focused pytest **9 passed**, complete pytest **781 passed**; GitHub CI push run **#96** and pull-request run **#97** both passed. Five U1/U2/U3/U4R/U5 historical JSON reports were byte-verified against the staged evidence register on Windows. Ordinary CI does **not** fetch those external reports or rerun FreeCAD.
- PR #1 initially adds four qualification files only: the nonbinding evidence YAML, a fail-closed provenance validator, nine pytest cases and a design-pack qualification-boundary document. The present documentation-only update to this index requires its own CI verification before merger.

### Mechanical configuration and remaining gates

- Current implemented mechanical authority remains **AE-076B** (six PCB-to-removable-upper-cover supports). Current governed native board is **220 × 140 mm**. The independent Metcase G1 reinforced lower carrier, six **17 mm** PCB spacers, TE three-pillar bracket and **220 × 148 mm** PCB are **selected-next, not implemented or approved for fabrication**.
- U5 used historical F6H geometry associated with a **228 × 156 mm** study PCB. Its candidate **R3 66 × 48 mm** gain-shunt handwell `(145, 12)–(211, 60)` mm connected W8/W2 and passed the limited native planar/connected-metal/Metcase screen. It remains **NONBINDING**, without demonstrated real pinch-grip service, full-assembly registration, tolerance/structural acceptance or cable retention.
- Outstanding before a manufacturing baseline: complete correct-board/current-carrier registration; actual seven-switch, cover, support and TE plate stack; native FreeCAD integrated BREP; connector/harness envelopes and strain relief; cable-web/stiffness/fastener assessment; accessible shunt service; governed mechanical architecture supersession; routing/DRC, RUN08–RUN14, hardware evidence and independent design assurance.
- Governing release file remains `config/release/ae071_prerouting_hold.yaml` (AE-076D): `final_routing=false`, `layout_freeze=false`, `bom_freeze=false`, `manufacturing_release=false`. No native PCB, CAD, panel, mechanical manufacturing, routing or BOM promotion is implied by this record.
- **Next bounded transaction:** complete PR #1 review and checks, then deliberately merge the regression-only change if approved. After the updated `develop` baseline and this index are reconciled, undertake integrated 220 × 148 mm PCB/carrier/Metcase registration with durable Tier-1 pytest and separate authenticated native FreeCAD Tier-2 qualification.

### Historical interpretation

Sections below are retained for traceability. Earlier `CURRENT` claims, baseline hashes, PCB dimensions and directions become historical when they conflict with this checkpoint or live governed authority.

---

## HISTORICAL — F7G-D working-state reconciliation, 3 November 2026

**Authority:** NON-AUTHORITATIVE execution index. Current decision/configuration authority and live governed source take precedence. Historical sections below remain provenance, not current execution instructions.

### Governed source and evidence

- Active checkout: `C:\Engineering\Shellac`; previous Dropbox checkout is a procedurally read-only rollback reference.
- Governed `develop` HEAD and independently verified `origin/develop`: `fb273fff59b3e082163d2501ec5a10bebb544a34`.
- F7F correction committed and pushed, with clean working tree verified at F7F-E4.
- F7F-D complete regression: 771 passed, zero failed.
- F7F-E3 established decision/configuration authority audit: PASS.
- No PCB, schematic, physical harness, panel, enclosure, routing or fabrication release resulted from F7F.

### Electrical and harness interfaces

- Regulated rails: +17 V, 0VA, -17 V.
- Preserve R909 0R as the sole intended 0VA-to-CHASSIS bond.
- Five-pole Neutrik DC panel interface: pin 1 0VA; pin 2 +17 V; pin 3 -17 V; pin 4 CHASSIS; pin 5 reserved. Do not bond panel pin 1 to connector shell.
- Separate six-position Molex Mini-Fit Jr. PCB header H901: pin 1 0VA (black AWG18); pin 2 +17VA_IN (red AWG18); pin 3 -17VA_IN (blue AWG18); pin 4 CHASSIS (green/yellow AWG18); pins 5 and 6 unpopulated in mating loom.
- F7E FIX2 authentic native pad/net mapping and F7F governed generator/test correction establish this PCB-side contract. They do not establish completed cable continuity, polarisation, approved mating housing/crimps, strain relief or external PSU polarity.
- F6Z nominal populated-body H901/R909 clearance approximately 5.768 mm with zero solid intersection, not mated-harness qualification; leave R909 at its governed location.

### Mechanical authority and selected-next concept

- Current controlled primary PCB support architecture remains AE-076B: six PCB-to-removable-upper-cover supports. This has NOT been superseded.
- AE-076F4T selected-next concept: independent reinforced Metcase G1 rail carrier; six 17 mm M3 PCB supports; proposed 220 x 148 mm PCB; independent 1.5 mm TE three-arm plate supported by three pillars. Physical migration, frame retention, PCB holes, geometry tolerances and fabrication acceptance remain OPEN.
- Earlier F3L 20 mm PCB and 30 mm TE spacer studies and other preliminary pillar XY coordinates remain historical candidate evidence, not the current selected-next geometry.
- Four NKK NR01105ANG13 switches use AT3009 knobs; two C&K 7201SYCBE toggles use direct keyed-cover/two-nut retention; TE MRJE3404 / 1825537-3 is the selected channel-matrix part. Exact physical switch footprints, hole numbers, seating and complete assembly remain unqualified.
- The native production PCB has not been changed by the F7F harness correction.

### Release, risk and execution disposition

- Current routing hold: `config/release/ae071_prerouting_hold.yaml`, AE-076D; `final_routing: false`, `layout_freeze: false`, `bom_freeze: false`, `manufacturing_release: false`.
- Historical SR-039/SR-041/SR-042 release snapshots are explicitly quarantined; historical `ROUTING_RELEASED` does not grant current permission.
- Pre-fabrication holds include RUN08-RUN14 qualification as applicable, RIAA/input tolerance and noise, exact seven-switch footprint/contact mapping, real G1 carrier and mated connector fit, power harness/crimp/polarity, full four-layer DRC, reviewed routing rules and independent design assurance.
- One-off build recoverability rules remain governed by `docs/knowledge/ONE_OFF_BUILD_RECOVERABILITY_STANDARD.md`.
- **Next:** continue F7G root-and-branch requirements/technical-debt reconciliation. Review discrepancies against current decision index and executable source before changing authority. No new layout/routing or fabrication release.

### Historical interpretation rule

The older date-labelled notes, prior Git HEAD claims, early spacer geometries and former critical-path instructions below are preserved as evidence. They must not be used as current instructions without reconciling them against this status, the current decision index and live source.

---


**Purpose:** cross-chat continuity and execution index.
**Authority status:** NON-AUTHORITATIVE SUMMARY. If this file conflicts with controlled current authority, the controlled authority wins and this file must be corrected before further major work.
**Refresh rule:** update after every material engineering review, qualification pass, governed transaction, commit/push, or change to the critical path.

## Mandatory interaction mode - user instruction, 13 October 2026

Project Shellac must continue in a normal ChatGPT chat. Do not use Codex or ChatGPT Work for this project, create or delegate Shellac work to either, or switch the user into either environment.

This restriction remains in force unless the user explicitly revokes the Shellac-specific restriction. Requests such as "continue", "review", "resolve", "promote", or a request involving code, Git, Python, KiCad or other engineering tools do not revoke it.

If this project is opened in Codex or ChatGPT Work, stop project engineering activity, explain this standing instruction, and provide a normal-chat handoff. Do not run project commands or change project files. The only exception is a narrowly scoped administrative handoff or policy update explicitly requested by the user; that is not permission to resume engineering.

Normal ChatGPT may analyse evidence, use connected tools within the user's request, and prepare bounded, fail-closed scripts or patches for the user to run. Preserve controlled design authority and release holds. This interaction policy is a written instruction, not an app-enforced access control.

## AE-076F5Y - KiCad 10 toolchain migration (26 October 2026)

- **Qualified selected toolchain:** KiCad 10.0.7 with version-specific CLI fallback, generator footprint paths and 197 native PCB 3D-model paths; three project STEP references unchanged. Historical `kicad9.py` module name retained.
- **Scope:** five exactly reviewed implementation/regression files plus `docs/maintenance/AE-076F5Y_KiCad_10_Native_Configuration_Migration_Rev_A0.md` and this non-authoritative index. Isolated candidate 771 tests passed, authority audit PASS, KiCad10 ERC/DRC class and STEP topology unchanged.
- **Holds preserved:** 14 ERC findings, 336 DRC findings plus 432 unconnected items, all selected-next mechanical controls/PCB 220x148, routing/fab/BOM and PDR/CDR holds. KiCad9 stays installed until separate dependency review; FreeCAD–KiCad integration remains deferred.

## AE-076F5U - active local workspace (26 October 2026)

- **Administrative workspace cutover:** `C:\Engineering\Shellac` is the sole normal active checkout following the governed AE-076F5U commit/push. Use `C:\Engineering\Shellac\.venv\Scripts\python.exe`; GitHub `CGShepherd/Shellac` remains the promoted source authority.
- The previous Dropbox checkout `C:\Users\chris\Dropbox\000_Projects\000_Audio\Shellac` is retained unchanged as a **procedurally read-only rollback reference**, not a second active engineering location. No old-repository rename, deletion, reset or merger is authorised.
- F5P/F5Q/F5R-FIX1/F5S/F5T verified KiCad10 connectivity/3D, generator, local Git checkout, 771 tests and recovered assets. Refer to `docs/maintenance/AE-076F5U_Active_Engineering_Workspace_Cutover_Rev_A0.md` for scope, exact evidence and rollback.
- **Holds unchanged:** KiCad9 library/model variables remain in native source; retain KiCad9 installed pending governed migration. Existing ERC14, DRC336, 432 unconnected, physical-switch, 220 x 148 candidate, routing/fabrication and BOM release holds remain. New-location cloud backup/restoration required before retiring Dropbox rollback.

## Current selected-next mechanical mounting — AE-076F4T (15 October 2026)

- User approved the seven-switch *mounting-method* downselect; native implementation and physical acceptance remain OPEN. TE MRJE3404 / 1825537-3 returns to separate 1.5 mm aluminium plate on three independent pillars; no TE lid nut or custom top-hat. Four NKK NR01105ANG13 -2A/-2C retain standard AT3009 flanged knobs, fully seated PCB mounting. Both C&K 7201SYCBE toggles retain a directly profiled inward-keyed Metcase cover opening and individually adjusted lower/upper retaining nuts; no extra toggle bracket or custom top-hat. Do not reopen these alternatives without contradictory evidence and a new decision.
- AE-076F4R user-run native nominal check PASSED: candidate PCB 220 x 148 x 1.6 mm, six 17 mm M3 supports (existing four plus 110,90 and 110,157), TE plate posts (106,118), (142,92), (142,144), no nominal Metcase substrate or existing-component support hits. These XY, Z, holes and seven control footprints remain SELECTED-NEXT ONLY, NOT DRILLING AUTHORITY. Native PCB remains 220 x 140 with no added switch footprints.
- Controlled AE-076B legacy SIX PCB-TO-UPPER-COVER primary support authority is NOT superseded. AE-076F4B four-NKK flange positive worst-case clearance continues. Mandatory CLOSE_BEFORE_FAB: actual TE bearing/nut/plate assembly and fastening, C&K inner-key panel detail and upper/lower nut/short pin no-preload tolerance, all seven shaft/panel handedness and service lid motion, retained G1 carrier/end stops and connector harness, numbered/mirrored switch footprints and native four-layer DRC/fab acceptance. No routing/layout/BOM/fabrication/PDR/CDR release.
- AE-076F4T selected-next choice record: `docs/design_pack/AE-076F4T_Switch_Mounting_Selection_Rev_A0.md`, indexed as `CURRENT_SELECTED_PENDING_IMPLEMENTATION`. Source Git HEAD on entry: `450ed541d2ab58cd73671df245c8ff071116c236`; verify resulting promotion commit and push separately. Staged F4R evidence remains informational.

## Historical continuation note - 13 October 2026

- **AE-076F4C published selection (13 October 2026):** `develop` HEAD/origin `3ed361dbe90c7ca0c401a1ab8aa4f82ae3f0c3c8`; TE Connectivity/Alcoswitch MRJE3404 / 1825537-3 is the sole current Channel Matrix SW903 part, and C&K A30403RNCB is superseded historical evidence only (NO selected fallback). The 3P4T BBM truth table is unchanged. Exact indexed physical terminal-to-net mapping, separate three-pillar plate, shaft/knob, tolerance stack, PCB holes, RUN10/RUN12 and full MCAD remain CLOSE_BEFORE_FAB. Six upper-cover PCB supports remain the governed architecture until a separate deliberate supersession. ROUTING HELD; layout/BOM/manufacturing freeze and release FALSE. Parent `482c7bb37eb8ccaf3e23d80f6871885bc6273bad`.

- **AE-076F4D information-only drawing/STEP reconciliation (staged, 13 October 2026):** Rev A3 manufacturer PDF SHA-256 `f4319d2a91999bb09c6c9f036ab5e9585ed62f552cd2682d82f9af2bfd90ea6b`; 15 shaft-end drawing terminals match 15 F3O genuine STEP witness positions one-to-one in the existing unmirrored analysis reference (maximum stored-coordinate residual 0.000006 mm). Evidence `Shellac_Engineering_Staging/reports/SHELLAC_AE076F4D_TE_REV_A3_CONTACT_GEOMETRY_READONLY.md/.json`, living handover Rev A9. 30-degree detents and BBM are drawing-supported; CCW/CW stop-to-throw indexing, actual shaft-flat datum, B.Cu mirror, pin/DFM, plate/knob and full assembly remain OPEN. This is not a manufacturing pinout release.

- **AE-076F4B published geometric constraint:** corrected native coordinates reconcile 598 pad centres and preserve five support sites as *unreleased* 2D candidates. Genuine NKK models give 12.300 mm bearing-to-flange height; the unmodified lower-G1 direct 18 mm PCB / 28 mm TE support pair overlaps the lid nominally by 0.047488 mm and must not be frozen. All four NKK flanges require positive tolerance-qualified underside clearance. This requirement does not supersede the six-upper-cover-support architecture or authorise any spacer, hole, panel, PCB, PDR/CDR or release; the **later AE-076F4C matrix part supersession is separate and current**. Decision record: `docs/design_pack/AE-076F4B_NKK_Clearance_and_Corrected_Native_Screen_Rev_A0.md`.

This note records conversation continuity; it does not promote design authority or replace controlled evidence. The older engineering baseline below is retained as provenance and must be reconciled with later evidence before any governed transaction.

- User objective: keep resolving and promoting supported design decisions in bounded controlled updates, then present a frozen candidate to reviewers for PDR/CDR. Avoid repeated general analysis that does not close a decision. No reviewer has been contacted in this handoff.
- User-reported F4A staging succeeded: six information-only artefacts staged, Rev A7 archived, Rev A8 installed. Rev A8 SHA-256: ee78f9bb8408b56c45adf5480d2d1302717c048a8d13a9e809fd61cb2dace27f. The successful staging reported governed Git/PCB/STEP unchanged.
- Two successor studies were reviewed and accepted by the user, but are not staged or promoted: corrected native pad transform, and genuine NKK knob/lid stack interference. Their evidence is in SHELLAC_POST_F4A_SUCCESSOR_REVIEW_PACKAGE.zip and SHELLAC_POST_F4A_CORRECTION_AND_NKK_STACK.md. Carry these into the next normal chat; do not assume automatic cross-chat file access.
- Corrected native screening reconciles all 598 pad centres and retains the five candidate support coordinates. Positive analytical clearances are not full native layout or manufacturing qualification.
- NKK flange height is 12.300 mm above the PCB. The studied 18 mm PCB / 28 mm TE support pair yields 0.047488 mm nominal interference with the lid; genuine-model coupon intersection confirms the issue. Do not freeze these spacer lengths. Reconcile the TE and toggle seating stacks, tolerance allowance and service access before choosing the common datum and obtainable hardware.
- TE MRJE3404 / 1825537-3 is now the **governed sole matrix part** under AE-076F4C, but its independent reinforced G1 lower carrier, six independent PCB supports and three-pillar TE plate remain **selected development direction, not governed mounting authority**. The six-upper-cover-support architecture has not been superseded. Preserve the distinction between selected parts, investigated mechanical concepts and physically implemented hardware.
- Routing HELD; layout freeze, BOM freeze and manufacturing release FALSE. No PDR/CDR completion or release is claimed.
- Engineering stopped for the user's normal-chat handoff. This administrative update changed only PROJECT_GUIDANCE.md and PROJECT_SHELLAC_WORKING_STATE.md. An additional AGENTS.md stop instruction was prepared, but creating it in the repository was denied by the filesystem; it is not installed. No commit or push was performed. Review these intentional documentation changes during the next governed preflight; do not discard or absorb them as unrelated changes. Current Git cleanliness was not verified during this handoff.

## 1. Historical repository baseline (13 October 2026)

- Branch: `develop`
- Last independently verified governed HEAD/origin: `3ed361dbe90c7ca0c401a1ab8aa4f82ae3f0c3c8` (AE-076F4C), published 13 October 2026 after local compilation/770-test promotion reported PASS and a successful fast-forward push/postcheck. Earlier AE-076F3N and AE-076F1F commits are provenance only.
- Current governed subject: `AE-076F4C: select TE matrix and preserve implementation holds`; governed predecessor `482c7bb37eb8ccaf3e23d80f6871885bc6273bad` (AE-076F4B); earlier AE-076F0/AE-076F1F remain historical promoted baselines.
- Promotion parent (historical AE-076E-A): `258751f56f536cc28e836c2d013dbde46aaf4cb6`
- Historical AE-076E-B / AE-076F0 parent: `2a912eac1c63313443f99dc87f86e07232f1a40b`
- Current working phase: `AE-076F — after F4C TE part-selection promotion, F4D informational contact geometry; physical and lower-frame qualification HELD; mechanical authority NOT superseded`.
- Native MCAD/PCB provenance: AE-076F1A–F1E established actual Metcase and intermediate PCB geometry. Later AE-076F4B establishes corrected 598-pad native coordinate screening and the unresolved NKK positive flange-to-cover clearance; AE-076F4D stages authenticated 15-terminal TE drawing-derived geometry. Actual PCB retains 256 footprints, interim MH1–MH4, zero mounted-control footprints and no support-architecture supersession.
- Historical transaction state: AE076E_B_PROMOTED_AE076F_QUALIFICATION_AND_MCAD_HELD — AE-076E-B promotion and AE-076F startup; preserved as continuity provenance.
- Current transaction state: AE076F4C_TE_MATRIX_SELECTED_PHYSICAL_QUALIFICATION_HELD — sole TE MRJE3404 selection published; six-upper-cover-support mechanical authority unchanged; C&K matrix historical only. AE-076F4D drawing evidence is informational, not a numbered PCB footprint or verified CCW/CW detent map. Local AE-076F4C promotion reportedly passed compilation and 770 pytest tests; Git fast-forward publication and clean tree verified. All routing/layout/BOM/manufacturing holds remain.
- Routing: HELD
- Layout freeze: FALSE
- BOM freeze: FALSE
- Manufacturing release: FALSE

## 2. Design essentials and historical candidates (verify current authority)

- Regulated rails: `+17.0 V / 0VA / -17.0 V`.
- One main audio PCB carries all seven controls directly.
- PCB orientation: F.Cu down / B.Cu up toward removable upper cover.
- **Current controlled support authority:** six PCB-to-removable-upper-cover primary supports; exact XY/Z/hardware/tolerances open, native footprint migration unauthorised. **Selected-next engineering concept (AE-076F3L, not authority):** stiffened open rail-engaged lower frame, independently supported main PCB on 20 mm M3 spacers, and flat three-arm TE switch plate on three separate 30 mm M3 metal pillars passing freely through three provisional PCB clearance holes. Conceptual carrier fit, actual holes and all control CAD remain CLOSE_BEFORE_FAB; no formal support supersession authorised.
- Bass: NKK `NR01105ANG13-2C` x2.
- Treble: NKK `NR01105ANG13-2A` x2.
- Channel Matrix production part: TE/Alcoswitch `MRJE3404` / `1825537-3` selected under AE-076F4C; C&K `A30403RNCB` superseded historical only.
- Rumble/Mute: C&K `7201SYCBE`.
- SCH101 LT5400: `LT5400BIMS8E-7#PBF`; EP9 to quiet 0VA implemented.
- Gain programming: TSW-104-07-G-D / MNT-104-BK-G, approximately 14/18/22 dB; no LOW/HIGH shunt = fail-safe ~18 dB.
- Cartridge loading: live dual per-channel main-board sockets, separate service cards remain qualification-open; no card=BASE; matched +47 pF and +100 pF L/R service pairs; audio path does not pass through card.
- AE-076E-A exact primitive: Samtec `SLW-102-01-G-D`, controlled 2x2 PTH footprint, pins 1/4=POS and 2/3=NEG; no generic 3D model substituted.
- Live generator and native PCB now implement per-channel H120/H220; H121/H122/C103/C104/C203/C204 are absent from the PCB, while H120 retains pins 1/4=POS and 2/3=NEG.
- DR-039 current implementation: branch-local 1 uF / 330 kOhm only in DIRECT/BYPASS; FILTER uses intrinsic SCH107 high-pass DC blocking.
- Grounding population: R909=0 ohm fitted; C909/D901/D902 DNP.
- H801/H802 output harness is HOT/COLD only with no 0VA conductor.
- Five-pole regulated-DC interface: pin1=0VA, pin2=+17 V, pin3=-17 V, pin4=CHASSIS, pin5 NC_RESERVED; pin1-shell bond prohibited.

## 3. Current one-off build philosophy

Shellac is expected to be a one-off build, not an iterative prototype-to-production programme.

Before fabrication, unresolved items must be classified as:
- `CLOSE_BEFORE_FAB`;
- `ESCAPE_ROUTE_REQUIRED`;
- `BENCH_ONLY_ACCEPTABLE`.

Where a residual uncertainty could otherwise require board or mechanical respin, provide a controlled low-impact recovery mechanism when technically sensible. Do not add speculative flexibility, especially in the cartridge/SCH101 low-level region.

Controlled standard:
`docs/knowledge/ONE_OFF_BUILD_RECOVERABILITY_STANDARD.md`

## 4. Historical pre-layout critical path (superseded as execution order)

1. Verified current published AE-076F4C baseline is `3ed361dbe90c7ca0c401a1ab8aa4f82ae3f0c3c8` on `develop`; TE is the selected matrix part, and the six-upper-cover-support architecture remains current mechanical authority. AE-076F4D drawing review and F3O terminal-site correlation are informational; neither is a numbered pinout/detent qualification or a physical implementation. Historical F3-series analyses remain supporting evidence, not design authority.
2. Perform bounded preliminary RUN10 design-driving tolerance/parasitic assessment at current `+17.0 V / 0VA / -17.0 V`, especially LT5400/CMRR, gain shunts, Grado 78C cable/loading and H120/H220 service-card parasitics, and SCH103 timing-component source/value choices. This is not full RUN10 closure.
3. Qualify the F3L preferred-next stiffened/open rail-engaged lower subframe and independent TE plate/pillar concept against authenticated Metcase and populated PCB models: measure G1 groove throat, check ~2.257 mm nominal downstand from G1 sheet-top to proposed frame bearing face, all switches/fasteners, H802/H120/H220 service envelopes, underside access, chassis capture/stiffness, tolerances, cover installation and grounding. The earlier six-cover-support concept remains CURRENT CONTROLLED authority pending deliberate supersession; no carrier geometry is yet released.
4. Complete RUN08-RUN14 under the current AE-076D qualification delta; preserve the AE-070 vendor THAT1646 full-chain AC model composition limit and prohibit transferring AC surrogate validity to nonlinear/noise/fault gates.
5. Resolve RUN10-driven SCH103 timing-cap decomposition and SCH108 ferrite selection before layout as justified; retain bench correlation where defensible.
6. Qualify the **selected** TE MRJE3404 alongside the four NKK and two C&K 7201SYCBE controls: determine actual CCW/CW detent-to-throw order, keyed/shaft-flat datum, terminal-to-B.Cu pad mirroring/rotation, solderability, real seven-control Metcase assembly and lid apertures. AE-076F4D informational Rev A3 drawing supplies a provisional 15-terminal shaft-end polar map; independent F3O STEP-centre comparison yields 15/15 unique nominal positions (maximum stored-coordinate residual 0.000006 mm), but this does not certify physical indexing or release a footprint. Screen three TE plate-pillar holes (investigative Ø7.0 mm NPTH / Ø9.5 mm all-layer voids) and six-plus independent PCB supports. No native PCB/panel alteration, routing or support supersession before controlled qualification.
7. Qualify ±17 V physical PSU set-point/dropout/ripple/startup/thermal behaviour, system rail fault-energy response and deliberate CHASSIS/0VA interfaces before system sign-off.
8. Freeze bounded four-layer fabrication stack, quantitative DRC/netclasses and instantiate/audit In1 0VA plane.
9. Conduct block-by-block independent design assurance, with explicit one-off recoverability classifications and documented dissent.
10. Consider routing release only after every relevant design-driving HOLD is resolved and a controlled permission transition is authorised.

## 5. Formal block-review sequence

Review in this order:
1. cartridge / input XLR / harness;
2. SCH101 RF, loading, gain and precision front end;
3. SCH103 replay EQ;
4. SCH107 rumble/direct path/DC blocking;
5. SCH104 isolation and mono preparation;
6. SCH105 channel Matrix;
7. SCH108 mute, THAT1646, ferrites, clamps and output interface;
8. 0VA / CHASSIS / earthing;
9. +17 V / 0VA / -17 V distribution;
10. external PSU: mains inlet through transformer, rectification, regulation, protection and DC cable.

Each block must end as:
- `PASS_FOR_LAYOUT`;
- `PASS_WITH_CONTROLLED_RECOVERY`;
- `HOLD`.

For every block review: implementation, evidence, component authority, PCB/MCAD, interfaces, FMEA/fault behaviour, procurement, serviceability, recovery path and residual qualification must be explicit.

## 6. Known open design-driving items

- AE-076F preliminary RUN10, full RUN08-RUN14, and full Metcase/PCB/seven-switch dimensional implementation of selected-next lower-subframe/TE-spider concept; AE-076E-B promotion is complete;
- exact SLW/TSW mated mechanical envelope and RUN10 interface parasitics/matching;
- exact component-specific capacitor body/mechanical fit and full MCAD collision assessment after successful H901/C30060/C35060 solid STEP export;
- gain-shunt physical pairing/orientation;
- RUN08 overload/clipping/recovery;
- RUN09 full-system noise;
- RUN10 tolerance/sensitivity/value engineering/parasitics;
- RUN11 Monte Carlo;
- RUN12 switching transients;
- RUN13 rail variation/ripple/start-up;
- RUN14 phantom/fault energy;
- SCH103 timing-cap source/value decomposition;
- SCH108 ferrite selection;
- exact seven-control B.Cu pin/pad/orientation mapping;
- controlled six-upper-cover-support authority supersession pending full MCAD and independent assurance; F3L three-point flat plate / independent 20/30 mm spacer alternative downselected for development only; TE retention/15-pin map/knob, PCB holes/all-layer copper/DRC, G1 rail downstand, full-chassis assembly, fasteners and service clearances remain CLOSE_BEFORE_FAB;
- bounded fabrication stack, In1 plane and quantitative DRC/netclasses;
- Grado 20-50 kHz model-validity/measurement disposition;
- PSU powered set-point/dropout/ripple/startup/thermal qualification.

## 7. Explicitly deferred to build/commissioning where presently acceptable

These remain subject to the recoverability standard and may move back to pre-fabrication closure if review shows respin risk:

- physical harness/crimp continuity;
- actual cartridge body/return continuity measurement;
- measured noise/CMRR/distortion correlation where no PCB change is expected;
- final hum/grounding confirmation with controlled R909/C909/D901/D902 population options;
- thermal measurements with the final assembled enclosure;
- load/cable stability and high-level PRE90 confirmation where design margin/recovery remains adequate.

## 8. Validation

- AE-076C governed baseline full suite: 743 passed.
- AE-076D governed baseline commit: `4975fba11a12f25744e35ea61e11578c66f3d50f`; promotion validated with 754 tests.
- AE-076E-A governed baseline: `258751f56f536cc28e836c2d013dbde46aaf4cb6`; promotion verified with 761 tests.
- AE-076E-B source-phase focused validation: PASS — 64 tests; current-decision audit and generated-SCH101 discriminator PASS.
- AE-076E-B native board SHA-256 `a5b519a21a2bbe2c9f3ad751134d43292a5b32184487100512ab045b6258861c`; H901 model `40cd349dcd35a3aa04844d09e13f92a40d90f1a664e1ad8baec2cd010259e87a`; capacitor model `35659ae3b9a50ddeb0aa5add4edfaea1770d99f3a8c2db7320eb8fb13be8ee1b`; actual-board STEP `84fae4cfe2fa5edc3436a36792f3da41c8f71d29e9cd711f469631b37200fe61`; KiCad CLI rc0 and no missing models, DNP excluded.
- AE-076E-B intermediate regression history: 764 passed/1 failed at superseded pre-F8 board assertion; subsequent 766 passed/1 failed at obsolete DR-038 wording. Both test contracts were reconciled to the live implementation.
- Full AE-076E-B governance-candidate regression on 2026-10-08: 767 passed in 45.34 seconds; decision/configuration authority audit PASS. Promoted Git `develop` baseline `2a912eac1c63313443f99dc87f86e07232f1a40b` was subsequently verified by read-only AE-076F startup on 2026-10-09: 767 passed in 47.46 seconds, authority audit PASS, hashes matched, local HEAD=origin/develop, clean index/tree. No routing/layout/BOM/manufacturing authorisation conferred.
- Reproducibility: the governed native PCB remains CRLF and SHA-256-pinned; .gitattributes uses a single-file -text -eol whitespace=cr-at-eol exception so staged/checked-out bytes remain identical without weakening Git whitespace verification.

- AE-076F0 governed commit `24899753d05597aedd7a2ced6a482e6e1001c705` promoted after 767 tests/decision audit; later read-only AE-076F1E reverified GitHub `develop` and clean index/tree.
- AE-076F1D authenticated Metcase and populated-PCB STEP models (FreeCAD 1.0.2), corrected the cover underside Y to -33.911678 mm, reported nominal populated-board-to-G1-carrier clearance 7.657547 mm, and sampled unobstructed carrier-only insertion with relevant end panel removed. No complete installation qualification.
- AE-076F1E controlled native PCB SHA-256 `a5b519a21a2bbe2c9f3ad751134d43292a5b32184487100512ab045b6258861c`: 256 F.Cu footprints; MH1–MH4 at (25,28), (235,28), (235,152), (25,152) mm; no physical seven-control footprints and no dedicated control CAD discovered by filename. Informational disposition `docs/design_pack/AE-076F1F_Native_Control_and_Mechanical_Evidence_Rev_A0.md`. Release held.

## 9. AE-076F3J–F3L mechanical implementation status (INFORMATIONAL, 2026-10-12)

- **Native baseline reverified by user-run F3J FIX2:** 1.60 mm board, SHA-256 `a5b519a21a2bbe2c9f3ad751134d43292a5b32184487100512ab045b6258861c`; 256 F.Cu footprints; 598 pads, comprising 592 other pads, four Ø3.2 mm interim MH1–MH4 NPTH supports and two Ø3.0 mm H901 connector locator NPTH holes; 12 F.Cu route/pour keepouts, no routed tracks or vias. Report/JSON/SVG staged outside Git under `Shellac_Engineering_Staging`; this is not layout or manufacturing approval.
- **Three-point mechanical downselect, user delegated:** TE candidate centre `(165,126) mm`; independent metal-post candidate centres LEFT `(143,144)`, RIGHT `(189,124)`, FRONT `(165,104) mm`. F3J native 2D Ø8 mm hypothetical hardware-to-nearest-courtyard gaps: +3.390 / +1.4705 / +1.506 mm. These are NOT authorised drill coordinates or 3D fastener/copper clearance.
- **F3L concept (non-governed):** 1.5 mm flat aluminium three-arm spider; TE MRJE3404 preferred development candidate mounted to three independent 30 mm M3 female/female pillars through provisional Ø7 mm non-plated PCB openings, with provisional Ø9.5 mm all-layer copper keepouts. Main 220×140×1.60 mm PCB independently supported by 20 mm M3 hex spacers at separate board fixing positions (4 perimeter plus at least 2 independently screened additional supports is an investigative target, NOT installed). Actual Harwin drawings, threads, spacing tolerances and procurement unqualified.
- **Nominal stack at cover underside datum 0:** PCB B.Cu +12.30 mm, F.Cu +13.90 mm; frame face +33.90 mm; 30 mm matrix pillars put plate lower surface / TE shoulder at +3.90 mm and 1.5 mm plate top +2.40 mm; TE housing gap 2.40 mm, pin-root gap 0.78 mm, pin tip projection 1.176 mm beyond F.Cu. These are conceptual model arithmetic, not qualified manufacturer solder/fastener/tolerance limits. Nominal G1 frame face ~2.257 mm below earlier guide-sheet top: unresolved true chassis fit.
- **Selected concept only, NOT full physical closure:** earlier bent top-hat, stacked-nut and PCB-clamping/shared-stud constructions no longer lead development unless contradictory evidence arises. The 3J real native 2D screen and F3L synthetic CadQuery coupon/STEP checks do not amount to a complete Metcase + true TE + real hardware + all seven controls assembly or electrical footprint acceptance.
- **Already resolved handling procedure:** C&K `7201SYCBE` Rumble/Mute toggle levers temporarily held upright during cover fitting/removal; do not reopen the tilted-lever clearance concern without contradictory physical evidence. This handling decision does NOT certify every other cover collision/fastener clearance.
- **Required CLOSE_BEFORE_FAB:** true TE 15 numbered pin/clockwise mode map; TE MRJE3404 procurement/stock evidence (part selection already CLOSED under AE-076F4C); TE real retaining nut, shaft/knob and plate clearances; board holes/4-layer copper/mask/DFM with full DRC; full authentic chassis STEP plus populated PCB and all seven switch/mated harness 3D fit; G1 bearing/rail stiffness and retention; neutral assembly/shim design; measured fastener tolerances and safe 0VA/CHASSIS isolation. Release gates remain ROUTING HELD, LAYOUT/BOM FREEZE FALSE, MANUFACTURING RELEASE FALSE. Sole intended 0VA–CHASSIS link remains `R909=0Ω`.
- **Authority boundary (reconciled AE-076F4C):** the six removable-upper-cover PCB supports remain the current governed mechanical architecture; TE `MRJE3404` / `1825537-3` is the current governed matrix *part* and C&K `A30403RNCB` is superseded historical evidence, not a fallback. Controlled current-facing BOM/configuration records were reconciled by AE-076F4C; neither the G1 carrier nor the TE plate, numbered footprint, PCB holes or panel has been authorised for implementation. The earlier F3L package remains historical informational concept evidence.

## 10. Continuity rule

Do not begin a major new Shellac phase from conversation memory alone.

At the start of a new chat:
1. read this file in full;
2. read `PROJECT_GUIDANCE.md`;
3. verify Git branch/HEAD/origin/working-tree state;
4. inspect the current authority files referenced by this summary for the task at hand;
5. update this file again before the next major phase transition.

This file is an index, not a substitute for controlled design records.
