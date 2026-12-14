# Data manifest

All data was retrieved 2026-12-14 and lives in this repo (`captgouda24/gambling-voids`), branch `claude/sleepy-hamilton-v1f0sk`. No file exceeds 100 MB, so nothing is on Hugging Face yet. Per-file source URLs are in the matching notes in `research_notes/Sportsbook bet voiding and welfare/`.

| Location | Contents | Source | Size |
|---|---|---|---|
| `data/raw/industry/nc_sports_wagering_voids_monthly.csv` | NC monthly handle, cancelled/void wagers, resettlements, Mar 2024–Oct 2026 (32 months) | NC State Lottery Commission monthly sports betting reports (ncgaming.gov) | 7.8 KB |
| `data/raw/industry/nc/` | 4 NC revenue report PDFs | ncgaming.gov | ~1.3 MB |
| `data/raw/industry/va_sports_betting_voids_monthly.csv` | VA monthly void & cancelled wagers vs. total wagers, Nov 2023–Oct 2026 (34 months; Oct–Nov 2025 missing), source URL per row | Virginia Lottery reports via rga.lis.virginia.gov | 5.4 KB |
| `data/raw/industry/va/` | 35 VA report PDFs incl. FY2023 annual report | rga.lis.virginia.gov/Published/<year>/RD<n>/PDF | ~5.6 MB |
| `data/raw/us_regulators/` | MA 205 CMR 238/247, MA void-request form, MA Caesars house rules, MGC meeting packets (2023-12-14, 2025-02-06), NV Reg 22 (2026-01) and NGC adopted regs (2025-12-18), OH OAC 3775-16-04, OH sports revenue reports 2023–2026 (operator-level voided wagers), IL IGB 1170(j) order | massgaming.com, gaming.nv.gov, codes.ohio.gov, casinocontrol.ohio.gov, igb.illinois.gov | 20 MB, 14 files |
| `data/raw/disputes/` | 10 Illinois Gaming Board Rule 1170 orders on void disputes, 2021–2026 | igb.illinois.gov | 1.6 MB |
| `data/raw/international/ibas_adr_stats_2020-2023.csv` | IBAS dispute counts by type and outcome, 2020-21 to 2022-23 | IBAS annual stats reports (ibas-uk.com) | small |
| `data/raw/international/ukgc_ibas_dispute_type_shares_2017-2020.csv` | IBAS dispute-type shares 2017-18 to 2019-20 | UKGC consolidation report on complaints & disputes (Oct 2019) | small |
| `data/raw/international/anj_mediateur_stats_2023-2025.csv` | French ANJ betting mediator caseload/outcomes | ANJ mediator annual reports | small |
| `data/raw/international/` (other) | IBAS reports, UKGC guidance/LCCP pages, CMA case pages, 2001 Gambling Review, Green v Petfre [2021] EWHC 842, AGCO standards, MGA 2024 annual report, ANJ 2024/2025 reports, Spanish orders EHA/3080 & 3081/2011 | gamblingcommission.gov.uk, ibas-uk.com, gov.uk, bailii.org, agco.ca, mga.org.mt, anj.fr, boe.es | 29 MB, 20 files |
| `data/ohio_voids_operator_monthly.csv` | Ohio voided wagers by proprietor/operator, channel and month, Jan 2023–May 2026 (1,300 rows) | Parsed from OH revenue report PDFs in `data/raw/us_regulators/` by `scripts/ohio_voids_to_csv.py` | ~120 KB |
| `data/ma_void_requests.csv` | Every MA operator request to void wagers under 205 CMR 238.35, Mar 2023–Dec 2026 (7 requests + 2 related enforcement matters), with stake, liability, patrons, reason, vote | MGC meeting packets/minutes (massgaming.com), extracted by `scripts/ma_mgc_extract_voids.py` | small |
| `data/ma_mgc_meetings_searched.csv` | Coverage log of 397 MGC meetings indexed / searched | massgaming.com via `scripts/ma_mgc_crawl.py` | small |
| `data/raw/ma_mgc_packets/` | 16 MGC meeting packets containing void requests | massgaming.com | ~96 MB total, each <17 MB |

Parsing scripts: `scripts/parse_ohio_voids.py`, `scripts/parse_nc_voids.py`, `scripts/parse_va_voids.py`.

## File checksums (retrieved 2026-12-14)

| File | Bytes | SHA-256 |
|---|---|---|
| `data/raw/disputes/igb_1170c_awi_elgin_2025-02-20.pdf` | 171865 | `d88a50131e4da6925bfadade8b66e7457e78e81da2630be9b52335d9b9053275` |
| `data/raw/disputes/igb_1170j_fanatics_2026-03-27.pdf` | 162751 | `c96123f29e4cfa44b9ae07aee483b3cfa39f77ae639feba26347914bccae0bfe` |
| `data/raw/disputes/igb_20210315-rule1170d-order-pointsbetillinoisllc-hawthorneracecourseinc.pdf` | 170027 | `453271b2e5395736aed3df486fa2540210a00107bc7c5ce4d16e0820495946b4` |
| `data/raw/disputes/igb_20210611-rule1170d-order-pointsbetillinoisllc-hawthorneracecourseinc.pdf` | 167495 | `936988998946b7e92f0293655b6f8674195ae5986ec5d799adb80f0b5c517e69` |
| `data/raw/disputes/igb_20220112-rule1170j-order-llewellyn-draftkings.pdf` | 153975 | `ccb65c1e6c0727f8a3bc321fe0fa252ee4ed1a818fe4f3562b331753ee38fd40` |
| `data/raw/disputes/igb_20220218-rule1170j-order-hattab-draftkings.pdf` | 177396 | `642a0cbefdf4eebbc40f4eb4f6e9523cf8eb079b590f1fe4a6da8b176e97dc7e` |
| `data/raw/disputes/igb_20220424-rule1170d-order-professionalfightersleague-betmgm.pdf` | 176824 | `ed8cb5d1ab667f9e2c2d1ee27cd79e13125572d0dd9b5eed6f33b60bd244e927` |
| `data/raw/disputes/igb_20230424-rule1170j-order-patrons-pointsbetillinoisllc.pdf` | 155890 | `71a6fada9b2354e727b6d09dcc27d9e51d2add402a2edc3386d2db95d3ca28c1` |
| `data/raw/disputes/igb_20231127-rule1170j-order-patrons-draftkings.pdf` | 155142 | `614ba5d66a9421f6f2eea95950660e4489b1ea4a2d6d1fc858886c3928ba2c15` |
| `data/raw/disputes/igb_20250603-rule_1170j-order-betmgm-chicago-bulls-indiana-pacers-parlay.pdf` | 158461 | `c44c570c52b5924224a8e5f1f24a5fb7022fe4fade1c2caacf40c517eebb99c5` |
| `data/raw/industry/nc/NCSLC-Monthly-Revenue-Report-June-2026.pdf` | 426387 | `11a829468b32f45c01f9d47d65c47d907ebbd638067a1527944f7af0675b3ffc` |
| `data/raw/industry/nc/NCSLC-Sports-Betting-Revenue-Report-June-2024.pdf` | 295197 | `0d080692559f2f440c4a79a9390e436b887ca02545b3ce5bcb52d054065bc649` |
| `data/raw/industry/nc/NCSLC-Sports-Betting-Revenue-Report-June-2025.pdf` | 311720 | `a698d2ae69921a3328b8deeaff4d39e3cb2c438609f7b9bfabafcce04dbe681a` |
| `data/raw/industry/nc/NCSLC-Sports-Betting-Revenue-Report-October-2026.pdf` | 263194 | `be62d20e0e98825fac07426ebebaa655c3ca4818f2a630220441c9248ae97574` |
| `data/raw/industry/nc_sports_wagering_voids_monthly.csv` | 7805 | `4ed3ee6bf8d18d49ecbe4fa59ae16a49d49cc6bc5be0e91e2325f66f4fccb6e5` |
| `data/raw/industry/va/VA_2024_RD108.pdf` | 176727 | `d10645c0c6b247dd930839c7ff742f2d8f7ba33726d62e50cf7f7d1276824597` |
| `data/raw/industry/va/VA_2024_RD139.pdf` | 160460 | `13daaa228f7159381c137bd9357dc25ab2bb6491f4783d8cf799ec98d4c96633` |
| `data/raw/industry/va/VA_2024_RD178.pdf` | 160161 | `8864a71c7c4812d3898d972b15e14cc20f55f5206879143573efc82d5c606a18` |
| `data/raw/industry/va/VA_2024_RD226.pdf` | 160493 | `905dd37670b5b2d05b3336dfe9a8e3a250cd519f6c2c4204d3451d9571effb01` |
| `data/raw/industry/va/VA_2024_RD23.pdf` | 160205 | `5cb9f4a54c2d2354ec7ef622b79484290ed076951c306a58241b7c44a064d132` |
| `data/raw/industry/va/VA_2024_RD248.pdf` | 164262 | `a95c3b3c44dd612b5de51ab2c578fb275c0375b639e28182bfeb723137fb7279` |
| `data/raw/industry/va/VA_2024_RD283.pdf` | 166060 | `f6f86f34a68ccac0e7d77523575ccf85b26b3a1f124ab1bd132b3f7b43bff58b` |
| `data/raw/industry/va/VA_2024_RD340.pdf` | 166673 | `c3b4bd5779df6d7f0d2508f7acadecabb515b34f5a8e143e6ebf4f56fdb64271` |
| `data/raw/industry/va/VA_2024_RD417.pdf` | 165378 | `86168893af50fbec6956af18c0319705bfe381ebf4dd4e7987cfecacb6c7aa51` |
| `data/raw/industry/va/VA_2024_RD476.pdf` | 188708 | `a9034189cde85f02f8504a529e6206985858b152a382b7c252f754e0f5b3a348` |
| `data/raw/industry/va/VA_2024_RD607.pdf` | 188579 | `e97b9a681962e3b205b97eb379f175907199e464cea92088a92a0472021edcf3` |
| `data/raw/industry/va/VA_2024_RD754.pdf` | 186346 | `9bdb85c55a1e18ab37c8f52c9d2d477b8bc987f0a492e55e4be136a2719f9b79` |
| `data/raw/industry/va/VA_2024_RD888.pdf` | 187377 | `2e6a74abc080f405a35496e61c6226b954666d6adfe9911c1c0bd45280bbc49d` |
| `data/raw/industry/va/VA_2025_RD146.pdf` | 162201 | `e9707cc001d00e69f55ba53682676438a8e11a656074b32c9f138241f3f48de5` |
| `data/raw/industry/va/VA_2025_RD198.pdf` | 163365 | `218bc41a2e54d27a1f63f4226097a8205eb9156816a34210345bac02b9415b25` |
| `data/raw/industry/va/VA_2025_RD232.pdf` | 163453 | `422883995d14ffe4331a5bae79d23e790fab4ae711183720ce05b5755cd719a7` |
| `data/raw/industry/va/VA_2025_RD265.pdf` | 163099 | `8bde95ec54152b43dc9a0546a026c38da9f2425b393b1dfb1757081735bba419` |
| `data/raw/industry/va/VA_2025_RD283.pdf` | 161899 | `5e8fba82adaa25be437eb5bdb1f2bbe4a903c5e23136177c7edda782c92184c0` |
| `data/raw/industry/va/VA_2025_RD390.pdf` | 163373 | `3da0b15e0d191caec2e9862ab21b1c8318363afc341f899c7e809190fb24e47b` |
| `data/raw/industry/va/VA_2025_RD422.pdf` | 161728 | `283cc2bb09071771698dfd2634dd293a1634ec96bea36f2990a94c6e02cb4ef9` |
| `data/raw/industry/va/VA_2025_RD487.pdf` | 162215 | `f3d6ba672a5c117bd2487480902448af0c5f878fabef394c725c5f6fbc8eb010` |
| `data/raw/industry/va/VA_2025_RD5.pdf` | 164933 | `5a637e271fc1804b074e8ece532f99dac7f117ed7c848a2defe11ced34afd2aa` |
| `data/raw/industry/va/VA_2025_RD578.pdf` | 161950 | `a26f37ef049da161b6ea02e38c176d43ba2b45e716f0284da2f38e3ec3ca2ea4` |
| `data/raw/industry/va/VA_2025_RD752.pdf` | 162002 | `dca5009f8a3f14a12091d45d5682099732446967909212fe30b6f536d7995b08` |
| `data/raw/industry/va/VA_2026_RD220.pdf` | 190859 | `6e4d0b5f421bc2b6297d2de79f2ac85137c2561c0bff03d441999aafc81de3b3` |
| `data/raw/industry/va/VA_2026_RD267.pdf` | 232094 | `bcb58528ff59912ea307e8f30ab8e2de7a5d57566d7f4402d15d535dc0b1d0ba` |
| `data/raw/industry/va/VA_2026_RD289.pdf` | 190939 | `d4cadfde80ae81e609961b57172b3b45e59219c7b89fb9982b29aad5fa7d8fc0` |
| `data/raw/industry/va/VA_2026_RD325.pdf` | 191359 | `ba3b8cf089c209b1f3ac049ae178fcbbbe692bb0a8d9793ac8251acc6ff11ad7` |
| `data/raw/industry/va/VA_2026_RD353.pdf` | 115643 | `5ace8d55dce127813f64ba872351acdd92e9139f278fc59fb6288652f6480553` |
| `data/raw/industry/va/VA_2026_RD458.pdf` | 116693 | `3c756b37410dba328f8473c1c4482798bc872e56d130cbd241dfd0963a49b6ec` |
| `data/raw/industry/va/VA_2026_RD476.pdf` | 110682 | `7d84005cf6b2c8bfee87449964f1962b57adcde31901dc94cf06fa884fa96f4f` |
| `data/raw/industry/va/VA_2026_RD532.pdf` | 111163 | `cc8a3ae017fc93812badfc9b31c0aaec4c7838b6cf534b6f94f339b14d81092f` |
| `data/raw/industry/va/VA_2026_RD621.pdf` | 134729 | `1ba0571ffc0f2f9396e47b48c5a9acd79f8854678356b3e3ae322ff29b62cf36` |
| `data/raw/industry/va/VA_2026_RD768.pdf` | 153325 | `fea8c53969974d377dccf9280a5eb64168d4dd4577b05feda9cf3725ce9ba912` |
| `data/raw/industry/va/VA_2026_RD864.pdf` | 180933 | `ed97d619f577b591c8287767dbdb7ece4a0784897529ca28d4710e7d13aa1d7f` |
| `data/raw/industry/va_sports_betting_voids_monthly.csv` | 5442 | `07b7ba7d66b63f17a251bcfe47d3ba14ee290442c3f1ba4fb02a30f46d9e6380` |
| `data/raw/international/agco_registrar_standards_internet_gaming_full.html` | 156251 | `dfe662631e452bb59199de916a44ab16da5c667e3a09a235159e4bc9535be438` |
| `data/raw/international/agco_registrar_standards_internet_gaming_std4.html` | 381077 | `a736156c8daac6528d87c199fdc32e03c3d45fd6b43b8671e7de2d580f19fed9` |
| `data/raw/international/anj_mediateur_rapport_2024.pdf` | 1628585 | `1dd2b9786d7faf17ec2b4ecee1873781ad16c13a5a076bf84b657f30f9b8ba16` |
| `data/raw/international/anj_mediateur_rapport_2025.pdf` | 1343683 | `cecf9d21ee15681652b82c901d94a194ec62febd388c42325f7c31959409f2d3` |
| `data/raw/international/anj_mediateur_stats_2023-2025.csv` | 812 | `1f1fb90749739590bf8501d2bb3cdee5f0e2dc277a02e08d4cef5384c2d04520` |
| `data/raw/international/cma_launch_investigation_2016.html` | 79956 | `6c456986fdb11a29ec3390df7413afc8de91ceb5a378be6398f6c8ecd8e98e4b` |
| `data/raw/international/cma_online_gambling_case_page.html` | 108524 | `ad3d42fd3bbffe7e50756fe5a75100f535b59264289ed4750d4c905a5eade6a3` |
| `data/raw/international/green_v_petfre_2021_EWHC_842.html` | 197645 | `68e4427d0072026bb54a192a0e9686e7e8edefdcd7a906affd8602458dc5bbda` |
| `data/raw/international/ibas_2021-22-Annual-Stats-Report.pdf` | 198338 | `0d1ed7cf5d0ef0cc606f51a4dae6fdd3ccd36b2cb37088cd631180a248f728d4` |
| `data/raw/international/ibas_2021-23-Annual-Report-w-Comparisons.pdf` | 145915 | `97f11f002f00ba0de38ebf02c336ff403d5f61ddcc7a2e5900c80565e83128cb` |
| `data/raw/international/ibas_IBAS-Response-to-Gambling-Commissions-March-2017-ADR-Review.pdf` | 393420 | `64de7f322747a6edbb2f5abf8f439e7e0a4b91f1ccbed440d99a6e3924a23463` |
| `data/raw/international/ibas_adr_stats_2020-2023.csv` | 2007 | `48b5104f74285654f33a0eaab5420ff97c3e743ab237e056ac1b5c1fd15842d2` |
| `data/raw/international/mga_annual_report_2024.pdf` | 14461156 | `0fa5cf191d5b15c22b440ec782601de9fa3ed0bf3039212b5d8325ebb95ca836` |
| `data/raw/international/spain_orden_EHA_3080_2011_apuestas_contrapartida.pdf` | 274033 | `6325beef35dcf77a6d7fc7f9f528bd6e6cd46b561b315bed56c7505daff59f8c` |
| `data/raw/international/spain_orden_EHA_3081_2011_apuestas_mutuas.pdf` | 234026 | `c2cb5f7649f87c83a5730f3b7e0240dc13b2d1f52b1761a92042c90295d8cc31` |
| `data/raw/international/uk_gambling_review_report_2001_budd_hblb_copy.pdf` | 10563381 | `b4c5d4927e0367de339631556a0f11cc11f50dcaad7d85ede53dc3b59dd390f0` |
| `data/raw/international/ukgc_consolidation_complaints_disputes_oct2019.html` | 29386 | `74f29096b5c4aec5ff55f54f8fa7788e0a8f0be8ae71faf3e9a76b6a834dafad` |
| `data/raw/international/ukgc_fair_and_transparent_terms_guidance.html` | 47472 | `7370456057f08a613f4198256328f692aac5893b27f3ecb06cc63e53d01115b7` |
| `data/raw/international/ukgc_ibas_dispute_type_shares_2017-2020.csv` | 1136 | `933d980b372151dd1ec482e6eb47abf462573b64c57205a70c4ffb5abd7b1613` |
| `data/raw/international/ukgc_lccp_4-2-6_display_of_rules_betting.html` | 59558 | `94a903e5dc8cc5ae1f9785be050bbed57229709e89da4f69c9fd432f6b3cb565` |
| `data/raw/us_regulators/IL_IGB_1170j_Order_DraftKings_2023-11-27.pdf` | 155142 | `614ba5d66a9421f6f2eea95950660e4489b1ea4a2d6d1fc858886c3928ba2c15` |
| `data/raw/us_regulators/MA_205CMR238.pdf` | 221773 | `27d26e26166fa55ca02b747455d7a112bc0e132b38068f6de0f9d6ea41e83b9c` |
| `data/raw/us_regulators/MA_205CMR247.pdf` | 278612 | `8f442a2a0fc2a3125c0b0602fa126dc4880d768137c4e83a5ebb9e88f41c8cb1` |
| `data/raw/us_regulators/MA_Caesars_HouseRules_2026-02-12.pdf` | 1280498 | `1a78256e8e0c537eb750582d52afab232c697529fd3abfbf7c63b685260d2c6e` |
| `data/raw/us_regulators/MA_MGC_meeting_2023-12-14.pdf` | 11219888 | `9f808e27a45be2c549c28aae29bbf639ab47327c005e47acd079b5b29ebfc5bd` |
| `data/raw/us_regulators/MA_MGC_meeting_2025-02-06.pdf` | 4887740 | `d90b231850786f025227f7e58f2c5308c8b96c7c4b6ee53e3230d87418636b03` |
| `data/raw/us_regulators/MA_Void_Request_Form_2024-10-10.pdf` | 624499 | `76d540773e3521e64b24ed6c5804e5fc2266ae91d90cbf2027d35e41dca6ca46` |
| `data/raw/us_regulators/NV_NGC_adopted_2025-12-18.pdf` | 564979 | `86964c2acc3a0857331e14a9098b757c8636f9c970852875f37a52710b5c527b` |
| `data/raw/us_regulators/NV_Reg22_as_of_2026-01.pdf` | 287104 | `c4a5a836c8a13d347faa130d35f54ccb2cb7c5ddd3c2e560d93926eeb9af76b4` |
| `data/raw/us_regulators/OH_OAC_3775-16-04_2022.pdf` | 209283 | `5b00b545f55d4a5187dfa1e9c11521f1af332e9e0a1afae8d13e832bbf1489f8` |
| `data/raw/us_regulators/OH_Sports_Revenue_2023_Dec.pdf` | 329946 | `e86f8df868b82fa3294ab659748b1ebf286ff8e76153fa503e78bd4fd71516e0` |
| `data/raw/us_regulators/OH_Sports_Revenue_2024.pdf` | 335091 | `e28eb1f62437b112efbdcab2d4a62ef59474d06001f1952dcd527776c9f6db76` |
| `data/raw/us_regulators/OH_Sports_Revenue_2025_Report12.pdf` | 312005 | `398ca961b538e6593b39f3be658eb1c2b563bf8510626f8d2f25870b49f8d2e9` |
| `data/raw/us_regulators/OH_Sports_Revenue_2026_Report05.pdf` | 206082 | `f749332e17578485ddf3ee89b5daa3bd005cf16cef7fffa249dd697104f35cf9` |
| `data/ohio_voids_operator_monthly.csv` | 155112 | `c71dd5afc7131ef0705dfdd0630d3234ab19fd042614dfd2d86fdd97ec15d6a2` |
| `data/ma_void_requests.csv` | 9177 | `883e4d6d1b6f80547686f1855800f6714eae15bc0d87e2962bb445fcc740fbd6` |
| `data/ma_mgc_meetings_searched.csv` | 112898 | `eacf48d96a39c6c2223eb7bf9edf7d6b35ffcfad33446c2ca16e9e1c84b1364c` |
| `data/raw/ma_mgc_packets/Meeting-Materials-1.29.26-OPEN.pdf` | 2552711 | `0a68dbaad1e395998cf9fd0a8f330da1b1ba88f09c5dd36a2b14beeadb143586` |
| `data/raw/ma_mgc_packets/Meeting-Materials-10.10.24-OPEN.pdf` | 3007954 | `c6c2f8467ceda73f7f38eb1a5b61e9d273135043d326ee5ff889e4d64f6a4643` |
| `data/raw/ma_mgc_packets/Meeting-Materials-11.16.23-OPEN-1.pdf` | 13072337 | `ca8c2e25d8cf20971fd74e9272bd53a0b1ce9f93d4531062ca406fcc2c42fee7` |
| `data/raw/ma_mgc_packets/Meeting-Materials-11.30.23-OPEN.pdf` | 8120753 | `7ef7908e34863a6e092c1b6c17e946896112a76028bb1f5534aec466255962d9` |
| `data/raw/ma_mgc_packets/Meeting-Materials-11.7.24-OPEN.pdf` | 4655258 | `9902fa2ff9237d66e35461c93d8907aa906c32eb6b87216d46513b31e2605b33` |
| `data/raw/ma_mgc_packets/Meeting-Materials-12.18.25-OPEN.pdf` | 15271628 | `2fd6bf90f4b55998625c1c4e9cf0501d96e8366d5ab0c3ada8b0e599462791a4` |
| `data/raw/ma_mgc_packets/Meeting-Materials-12.3.26-OPEN.pdf` | 1877121 | `5ca337eaf2261f557024203203f295a2648d0475735e00caa5a2937ca6e1e9d1` |
| `data/raw/ma_mgc_packets/Meeting-Materials-12.4.25-OPEN.pdf` | 2792727 | `b36a84df477990f102b073bb74ba72909ffe8913b925dc7f7474843a09a1fa37` |
| `data/raw/ma_mgc_packets/Meeting-Materials-12.5.24-OPEN.pdf` | 16913954 | `e9e2b168a8941c69b3262247e50045d692a643660e8b8e2e95e36e936e78de92` |
| `data/raw/ma_mgc_packets/Meeting-Materials-2.6.25-OPEN.pdf` | 4887740 | `d90b231850786f025227f7e58f2c5308c8b96c7c4b6ee53e3230d87418636b03` |
| `data/raw/ma_mgc_packets/Meeting-Materials-4.10.25-OPEN.pdf` | 4962496 | `4ccc477f3cdcc2d87f9714eb610e2cae4823322e0645bcbcc2eae3ee5a4b1c6d` |
| `data/raw/ma_mgc_packets/Meeting-Materials-5.5.25-OPEN.pdf` | 823609 | `4724d6416430d8873857a0d2e30aa8e1f1a43e65058d5c73c1294b3d277a44ef` |
| `data/raw/ma_mgc_packets/Meeting-Materials-8.1.24-OPEN.pdf` | 9195059 | `cdcf15e84f7b70d06501f3260a94c86ccdfd7932420837e52596addb04ca40c2` |
| `data/raw/ma_mgc_packets/Meeting-Materials-9.21.23-OPEN-Revised.pdf` | 1833973 | `ee9de79c8f9f2264870bdfbf42cf28b414429380190e891a799415447c412c68` |
| `data/raw/ma_mgc_packets/Meeting-Materials-9.25.25-OPEN.pdf` | 4692884 | `c79f25c5af3c63ae89ce9469cedc79e7016cc8feca3138ab8e06112b88c6d6ff` |
| `data/raw/ma_mgc_packets/Meeting-Materials-9.26.24-OPEN.pdf` | 5598964 | `1900893f75ff50d5a29a119ffd29363a9ffe1f279a12051a778153c998dbd8c7` |
