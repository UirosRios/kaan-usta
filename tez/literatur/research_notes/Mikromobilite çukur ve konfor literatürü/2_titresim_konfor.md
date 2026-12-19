# Micromobility vibration and ride comfort vs. road surface quality (measurement, subjective ratings, speed dependence, ISO 2631-1 / 5349, crowdsourced indices, repeatability)

Notes on verification: "TAM METİN" = I read the page/article text through a fetch tool (the fetch tool returns a model-made summary of the page, so numbers were taken from that summary; the two MDPI Machines papers and the Sensors papers were cross-checked against their own tables as reported). "ÖZET" = abstract or search-result excerpt only. "İKİNCİL, doğrulanmadı" = seen only cited in another source or in a search snippet. Where I computed a number myself it is labelled "my calculation".

## 1. Which studies relate measured vibration to riders' subjective comfort ratings, and how strong are the relationships?

### Takeaway
Reported links between vibration and rated comfort are strong in the bicycle literature (Bíl et al. DCI r = −0.94 with 43 cyclists; SEE.SENSE r = 0.91, both on street/segment-mean level), but I found no peer-reviewed e-scooter study that correlates per-pass vibration with a 1-5 rider rating. The strongest numbers are mostly on aggregated street/section means with small samples, are second-hand, or have no coefficient in the abstract. Several papers argue IRI is a poor proxy for cyclist comfort.

### Cited Findings
- Bíl, Andrášik, Janoška (2015) DCI: computed from accelerometer+GPS bicycle data, applied to the whole road network of Olomouc; DCI per track compared with subjective feelings of 43 cyclists by questionnaire; reported correlation −0.94 (negative: higher DCI-vibration, lower comfort). I saw this only in a search summary (ÖZET/İKİNCİL, doğrulanmadı; exact DCI formula and exact author list not verified). Paper: Transportation Research Part C, DOI 10.1016/j.trc.2015.05.007 — [CDV record](https://cdv.gov.cz/aktuality/odborne-clanky/how-comfortable-are-your-cycling-tracks-a-new-method-for-objective-bicycle-vibration-measurement) (page later returned 404; the info came via search result text).
- Gao J., Sha A., Huang Y., Hu L., Tong Z., Jiang W. (2018) "Evaluating the cycling comfort on urban roads based on cyclists' perception of vibration", Journal of Cleaner Production 192, 531-541, DOI 10.1016/j.jclepro.2018.04.275 (ÖZET only): 46 road sections (~11,500 m asphalt) in Xi'an; accelerometer + GPS logger + smartphone on a shared bicycle; vibration processed "following ISO 2631"; questionnaire from 17 volunteers; defined "acceptable rate", comfort level and vibration perceptible level; "cycling vibration increases with the increase of cycling speed"; heavier shared bike with solid tyres vibrated more than lighter bike with pneumatic tyres. No correlation coefficient in the abstract — [White Rose](https://eprints.whiterose.ac.uk/130455/)
- Ahmed T., Pirdavani A., Wets G., Janssens D. (2024) "Evaluating Bicycle Path Roughness: A Comparative Study Using Smartphone and Smart Bicycle Light Sensors", Sensors 24(22), 7210, DOI 10.3390/s24227210 (TAM METİN): 14 Hasselt streets (asphalt, concrete, cobblestone, paving tile, mixed); phone on handlebar (Physics Toolbox, 100 Hz), two SEE.SENSE ACE lights (0-100 score); 10 m segments; DCI, RMS (ISO 2631-1 classes) and SEE.SENSE each binned to 1-5. Mean DCI: asphalt AS1 0.92, concrete C1 0.93, cobble CS1 0.41, CS2 0.39. Mean RMS: CS2 2.24, CS1 1.96, CS3 1.70, AS1 0.25. Methods not significantly different (Wilcoxon p = 0.083 SEE.SENSE vs DCI; p = 1.0 SEE.SENSE vs RMS; p = 0.180 DCI vs RMS; Friedman χ² = 3.60, p = 0.165 in Results but 0.0724 in Discussion = internal inconsistency). r = 0.91 between SEE.SENSE and subjective comfort is quoted from the authors' earlier study, not new data; no new subjective study here; no rider/run counts stated — [PMC11598498](https://pmc.ncbi.nlm.nih.gov/articles/PMC11598498/), [MDPI](https://www.mdpi.com/1424-8220/24/22/7210)
- Niska A. et al. (2024; full author list not verified) "Determination of riding comfort on cycleways using a smartphone application", Journal of Traffic and Transportation Engineering (English ed.) 11(4), 747-760 (ÖZET only; volume/pages from a search summary, DOI not verified): smartphone app converts 3-axis accelerometer to one comfort indicator; two field studies (Sweden, Norway); cyclists also rated perceived comfort in a survey; concluded smartphone data can describe cycleway unevenness/comfort and that IRI (laser) "is not a relevant measurement" for cyclist comfort. Correlation figures not seen (full text open in DiVA, which blocked my fetch) — [DOAJ record](https://doaj.org/article/a209bc0599914a06b66070712bc19505) (403 for me; content via search excerpt), [Cat. record](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsdoj,edsdoj.209bc0599914a06b66070712bc19505)
- Sousa N. N., ..., Bisconsini D. R. et al., "Smartphone-based evaluation of urban cycling pavement types and rider comfort", Revista Transportes 22(69), DOI 10.3895/rts.v22n69.21280 (ÖZET; PDF fetch failed; the year stated by the search tool was 2026 — not verified): handlebar and seat accelerations on asphalt, concrete, pavers; keywords include ISO 2631-1; concludes smartphones are reliable for pavement assessment. Earlier same-group paper Mahecha Nuñez, Bisconsini, da Silva (2020), Transportation Research Part A 137, 447-458 (İKİNCİL, doğrulanmadı): lowest acceleration on concrete, highest on interlocking concrete pavers — [journal page](https://periodicos.utfpr.edu.br/rts/article/view/21280), [EconPapers](https://econpapers.repec.org/RePEc:eee:transa:v:137:y:2020:i:c:p:447-458)
- Cano-Moreno et al. (2022, 2023, 2024; e-scooter papers below) use only ISO-based comfort classes and "health" zones; none reports rider ratings.
- Virin A., Khongsomchit L., Kaewunruen S. (2025) "Deep learning application to roughness classification of road surface conditions through an e-scooter's ride quality", Frontiers in Built Environment 11, DOI 10.3389/fbuil.2025.1497331 (TAM METİN): iPhone (Phyphox, 100 Hz) on a Beryl e-scooter; 480 samples (120 per surface x 4 surfaces); classification accuracy 98-99.2% (RF 99.17%, XGBoost 99.17%, SVM+K-means up to 100%), but only ~45-46% with an 80/20 split with median filter; no comfort ratings at all; despite title, the models are RF/XGBoost/SVM, not deep learning; internal number inconsistencies (XGBoost 98.96% in text vs 99.86% in table). Mean RMS by surface: concrete 1.57, asphalt 2.20, grass 4.92, cobblestone 7.14 (units not stated; decimal formatting in source ambiguous) — [Frontiers](https://www.frontiersin.org/articles/10.3389/fbuil.2025.1497331/full)
- Cafiso et al. (2022), Case Studies in Construction Materials (İKİNCİL, doğrulanmadı; authors/title/DOI not verified): search summary says RMS of vertical acceleration correlated with medium-severity cracking and that the IRI model has limits for low-speed urban roads and lightly damped vehicles such as bikes/e-scooters — [DOAJ listing](https://doaj.org/article/288374accdd54e97b62c6f06be3aaa03)

### Inferences
- No found study gives a Likert-per-pass vs RMS correlation for e-scooters; the thesis's per-pass (31 passes) design is therefore at the edge of the published literature. Bíl's −0.94 and SEE.SENSE 0.91 are aggregated at track/segment level with 43 riders / unknown n, so they cannot be compared with a single-rider per-pass rank correlation.
- High aggregated correlations are compatible with weak per-pass agreement because between-street variance dominates; this is my reading, not a finding of these papers.

### Gaps
- Exact correlation coefficients/R² for Niska 2024, Gao 2018 and Sousa not retrieved (paywall/blocked fetch).
- Original Bíl 2015 and the SEE.SENSE earlier study (r = 0.91; its citation was not identified) not read.
- No e-scooter study with rider ratings found.

## 2. What speed dependence of vibration is reported, and how do studies normalise for speed?

### Takeaway
Nearly all studies report that vibration rises with speed, but almost none fits a power-law exponent. The only quantitative speed correction found (Lee et al. 2025) implies RMS ∝ speed^~1 by my calculation, and two e-scooter speed pairs (Cano-Moreno 2022) imply exponents of about 0.4-1.1. Most studies control speed instead (13-15 km/h, ~15 km/h, 20-30 km/h) or exclude low speeds.

### Cited Findings
- Cano-Moreno et al. (2022): ECO (~20 km/h) vs MAX (~28 km/h) raised weighted RMS (2 s window) by 21.6% / 13.6% (driver 1 / driver 2) on pavers and 30.0% / 42.9% on asphalt; 3 trips per driver/mode/pavement — [MDPI Machines 10(8) 688](https://mdpi.com/2075-1702/10/8/688)
- Lee D., Yoo H., Lee J., Jeong G. (2025) "Development of a Bicycle Road Surface Roughness and Risk Assessment Method Using Smartphone Sensor Technology", Sensors 25(11), 3520, DOI 10.3390/s25113520 (TAM METİN): BRI = mean absolute vertical acceleration change per 100 m section times a speed correction factor, derived at 25 km/h; segments <6 or >42 km/h excluded; linear model BRI(dv) = 1.194·v̄ − 0.1733; lookup factors from 4.25 (6 km/h) to 0.59 (42 km/h); BRI not validated against IRI or ratings (stated as future work); abstract's 0.2-0.8 scale conflicts with Results (~2.2-22.6 m/s²) — [PMC12158356](https://pmc.ncbi.nlm.nih.gov/articles/PMC12158356/)
- Ahmed et al. (2024): riders asked to hold 13-15 km/h; no normalisation, speed variation listed as limitation — [PMC11598498](https://pmc.ncbi.nlm.nih.gov/articles/PMC11598498/)
- Zang K. et al. (2018) "Assessing and Mapping of Road Surface Roughness based on GPS and Accelerometer Sensors on Bicycle-Mounted Smartphones", Sensors 18(3), 914, DOI 10.3390/s18030914 (TAM METİN): assumes ~15.5 km/h typical speed, asks riders to keep speed stable, speed effect not quantified — [PMC5876687](https://pmc.ncbi.nlm.nih.gov/articles/PMC5876687)
- Karakaya A.-S., Thomas L., Koljada D., Bermbach D. (2023) "A Crowdsensing Approach for Deriving Surface Quality of Cycling Infrastructure", arXiv:2305.01712 (preprint, TAM METİN; no DOI): keeps only segments ≥ 5 km/h and ≥ 1 min; no speed normalisation — [ar5iv](https://ar5iv.labs.arxiv.org/html/2305.01712)
- Virin et al. (2025): single speed ~6 mph (10 mph judged unsafe on some surfaces); no normalisation; variable speed left as future work — [Frontiers](https://www.frontiersin.org/articles/10.3389/fbuil.2025.1497331/full)
- Cano-Moreno et al. (2024) Sensors 24(2), 399, DOI 10.3390/s24020399 (TAM METİN): simulation at 10/15/20/25 km/h on ISO 8608 A-B random profile; speed ranked as the most influential parameter on comfort (ahead of frame mass); simulated a_w at 25 km/h = 3.26 m/s² — [MDPI](https://www.mdpi.com/1424-8220/24/2/399/htm)
- Ventura R., Ghirardi A., Vetturi D., Maternini G., Barabino B. (2024) "Comparing the vibrational behaviour of e-kick scooters and e-bikes: Evidence from Italy", Int. J. Transportation Science and Technology 16, 68-86, DOI 10.1016/j.ijtst.2023.10.010 (ÖZET): pavement surface, sensor position, user gender, user height and speed are key factors for both vehicles; no exponent in abstract — [UNIBS record](https://iris.unibs.it/handle/11379/589067)
- Turner M. M. (2024) "Cycling on rough roads: A model for resistance and vibration", Vehicle System Dynamics (arXiv 2405.00019; DOI of journal version given by the fetch tool as 10.1080/00423114.2024.2304031 — not verified) (ÖZET): roughness resistance and VDV expressed analytically from IRI and bike vertical stiffness; "almost any cycling activity breaches public health guidelines on VDV"; speed dependence not seen in the abstract — [arXiv](https://arxiv.org/abs/2405.00019)
- A TU Delft thesis (title/author not identified; ÖZET from search) reports vibration power losses with a clear quadratic speed trend and up to 350 W — [TU Delft repository](https://repository.tudelft.nl/file/File_6370f4ae-f097-44a3-95c7-293223c4badd) (an energy-loss result, not an RMS exponent).

### Inferences
- My calculation from Cano-Moreno 2022: assuming speeds exactly 20 and 28 km/h, exponent = ln(RMS ratio)/ln(1.4): pavers 0.38 (driver 2, +13.6%) and 0.58 (driver 1, +21.6%); asphalt 0.78 (driver 1, +30.0%) and 1.06 (driver 2, +42.9%). Speeds are only "~", effects of mode-specific acceleration are not separated, so these are rough and not stated by the authors.
- My calculation from Lee 2025 correction factors: ln(4.25/0.59)/ln(42/6) = 1.01, so the factor ∝ v^−1.01, i.e. the implied speed dependence of their roughness reading is ≈ v^1.0, compatible with a thesis exponent near 1.0. Only two endpoint values were used and the paper's factors are empirical, derived on one data set (units and scale issues noted above).
- A near-linear dependence (k ≈ 1) is physically plausible for sinusoidal-type roughness; this is my interpretation, not sourced.

### Gaps
- No peer-reviewed paper found that reports an explicit speed exponent (RMS ∝ v^k) for handlebar acceleration of bicycles or e-scooters; Giubilato & Petrone (racing wheels, speed-dependent comfort, a search hit) and the Malaysian mountain-bike paper (utm.my) were not read.
- Full text of Ventura 2024 and Vetturi 2022 (Transportation Research Procedia 62, 743-751; "First experimental comparison between e-kick scooters and e-bike's vibrational dynamics", İKİNCİL) not read, so their speed effect sizes are unknown.

## 3. What vibration levels are reported for e-scooters and bicycles on different surfaces, and how do they compare with ISO 2631-1 comfort ranges and health limits?

### Takeaway
Every e-scooter study with ISO-weighted values reports levels well above 2 m/s² (the "extremely uncomfortable" class) on both asphalt and pavers, and Cano-Moreno et al. explicitly classify paver riding as "non-healthy" (>3.6 m/s²). Caveat: their sensors sit on the frame (not on the rider), at 200 Hz, and the authors' own comfort bands are an overlapping, adapted version of the ISO scale.

### Cited Findings
- Cano-Moreno et al. (2022) "Analysis of E-Scooter Vibrations Risks for Riding Comfort Based on Real Measurements", Machines 10(8), 688, DOI 10.3390/machines10080688 (TAM METİN): EasyWay CityCross (8.5-inch pneumatic tyres, no suspension); sensor (ADXL335 on Arduino Nano, 200 Hz) box on frame base; pavers (~225 m) and asphalt (~380 m); 2 drivers (90, 115 kg). Mean weighted RMS (2 s window), m/s²: pavers ECO 3.7 / 3.6, MAX 4.5 / 4.1; asphalt ECO 2.0 / 2.1, MAX 2.6 / 3.0 (driver 1 / driver 2); maxima up to 9.2. Pavers ≈ 1.8× asphalt on average; raised crosswalks gave the largest peaks. All means fall in the ">2 extremely uncomfortable" band; the authors recommend ≥ 80 Hz sampling (energy up to 30-40 Hz). Their comfort scale (<0.315; 0.315-0.63; 0.5-1; 0.8-1.6; 1.25-2.5; >2) has overlapping bands, as in ISO 2631-1 Annex C — [MDPI](https://mdpi.com/2075-1702/10/8/688)
- Cano-Moreno et al. (2023) "Analysis of E-Scooter Vibrations from Health Perspective: A Case Study", Machines 11(7), 761, DOI 10.3390/machines11070761 (TAM METİN): same scooter family, 2 drivers x 2 surfaces x 2 modes x 3 repetitions; uses UNE-ISO 2631-1 (Spanish adoption) and 5349 with an assumed 30 min/day exposure: WBV zones 0.9-3.6 "potentially non-healthy", >3.6 "non-healthy" (authors' zones). Share of data above 3.6 m/s²: pavers 61.85% (ECO 56.11%, MAX 67.59%), asphalt 12.96% (ECO 5.49%, MAX 20.43%). Hand-arm (HAV) means: pavers ECO 4.25, MAX 4.98; asphalt ECO 2.34, MAX 3.15 m/s² — below the EU directive caution zone of 10-20 m/s²; conclusion: WBV "potentially harmful" on both surfaces and invariably harmful on pavers, HAV not a significant health problem. Vertical axis ≈ 88% of WBV, 86% of HAV contribution. Assumed ~20% handlebar damping; 200 Hz below ISO 5349 recommendation. Text/abstract give 85.52% for asphalt "potentially non-healthy" but Table 3 gives 82.52% (table consistent with totals) — [MDPI](https://mdpi.com/2075-1702/11/7/761)
- Cano-Moreno et al. (2024) summary of other e-scooter values: Ventura et al. 2.62-3.37 m/s² at 10-15 km/h; Antoniazzi and Davoli 1.95-4.76 at 25 km/h (full citations of both not verified); prior study 2.6-4.5 at 20-28 km/h; simulated 3.26 at 25 km/h — [MDPI Sensors 24(2) 399](https://www.mdpi.com/1424-8220/24/2/399/htm)
- Ahmed et al. (2024), bicycle handlebar RMS (ISO 2631-1 classed): asphalt 0.25 m/s², cobblestones 1.70-2.24 m/s² (see Q1) — [PMC11598498](https://pmc.ncbi.nlm.nih.gov/articles/PMC11598498/)
- Pérez-Zuriaga A. M., Llopis-Castelló D., Just-Martínez V., Fonseca-Cabrera A. S., Alonso-Troyano C., García A. (2022) "Implementation of a Low-Cost Data Acquisition System on an E-Scooter for Micromobility Research", Sensors 22(21), 8215, DOI 10.3390/s22218215 (TAM METİN): IMU at 10 Hz (low), ~20 km/h; vertical acceleration range ≈ ±0.5 g asphalt, ±1.0 g concrete, ±1.5 g cobbles; no ISO 2631 use — [PMC9656887](https://pmc.ncbi.nlm.nih.gov/articles/PMC9656887)
- Virin et al. (2025) mean RMS (units unspecified): concrete 1.57, asphalt 2.20, cobblestone 7.14 (with an inconsistent "Pavement" vs "cobblestone" label) — [Frontiers](https://www.frontiersin.org/articles/10.3389/fbuil.2025.1497331/full)
- Ventura et al. (2024): e-kick scooter globally more solicited than e-bike (ISO 2631-1, five pavement types, Brescia); the authors argue the regulation equating the two vehicles should be reconsidered (ÖZET) — [UNIBS](https://iris.unibs.it/handle/11379/589067)

### Inferences
- The thesis's Wk-weighted 2.5-5.2 m/s² on every street is the same magnitude as Cano-Moreno's e-scooter values (2.0-4.5 m/s² means), so "all streets in the top band" is a known behaviour of the ISO 2631 comfort scale applied to scooters, not an anomaly; the scale cannot discriminate between streets here. Also, the thesis has a handlebar phone (hand/arm path) while Cano-Moreno mount at the frame/foot; neither is the ISO 2631 seat-surface situation, so the bands are applied outside their design domain (this is my interpretation; Cano-Moreno et al. 2022 themselves note footwear damping and treat the numbers as a worst case).
- Weighted/raw RMS ratio of 0.43-0.54 in the thesis cannot be compared with these papers, which do not report it.

### Gaps
- Antoniazzi & Davoli and Ventura et al. 2.62-3.37 m/s² values seen only as cited in Cano-Moreno 2024 (İKİNCİL, doğrulanmadı).
- Exact Ventura 2024 and Vetturi 2022 tables not read.
- No study found that applies ISO 5349 (Wh) to a bicycle handlebar beyond the e-scooter papers above; a cycling review that computed A(8) and VDV was mentioned in a search summary (not identified or read).

## 4. Which crowdsourced / smartphone-based cycling surface or comfort indices exist and how were they validated?

### Takeaway
Existing indices include DCI (Bíl 2015), SEE.SENSE (proprietary light-based 0-100 score), BikeVibes (app), SimRa-based quintile bumpiness grids (Karakaya), BRI (Lee 2025) and an IRI-from-bike method (Zang 2018). Validation is mostly against IRI, rider questionnaires, or surface-type labels; only DCI/SEE.SENSE are reported with high correlations to subjective ratings (second-hand), and none are validated per pass with a 1-5 rating.

### Cited Findings
- DCI: see Q1 (r = −0.94, 43 cyclists, İKİNCİL). Ahmed 2024 describes DCI as scaled 0-1 — [PMC11598498](https://pmc.ncbi.nlm.nih.gov/articles/PMC11598498/)
- Zang 2018: smartphone on handlebar centre, 100 Hz accelerometer + 1 Hz GPS, vertical acceleration via gravity-projection and 0.5 Hz high-pass; IRI computed from a rigid-bicycle model; vs car-mounted laser profiler on 10 sections (20 m units): Pearson r = 0.893 (n = 9, p = 0.001), R² not reported — [PMC5876687](https://pmc.ncbi.nlm.nih.gov/articles/PMC5876687)
- Karakaya et al. 2023 (SimRa): ~90,000 rides, >650,000 km; accelerometer axes merged by mean of moving variances (window 10), quintile-binned 1-5 into 10 m² grid cells; validated only qualitatively on eight Berlin sections against OSM surface labels (4 consistent, 4 mixed/contradictory; cyclists using sidewalks suspected); example section means: asphalt 1.03, paving stones 1.25, fine gravel 1.32, cobblestones 4.15; no coefficient, no IRI validation — [ar5iv](https://ar5iv.labs.arxiv.org/html/2305.01712)
- BikeVibes: Luedemann K., Nascimento M. A. (2022), IWCTS 2022 workshop paper (DOI 10.1145/3557991.3567779, given by a search summary; the paper itself was not read; ÖZET/İKİNCİL): crowdsourced smartphone roughness app; authors note IRI does not correlate with cyclist-experienced vibration — [ORNL proceedings PDF](https://cusg.ornl.gov/workshops/IWCTS2022/proceeding/papers/paper2.pdf)
- Lee 2025 BRI: validated only by matching expected service grades A-E at five sites (mean BRI ≈ 3.04, 2.28, 6.77, 14.45, 22.58); a user-satisfaction survey is mentioned but no results — [PMC12158356](https://pmc.ncbi.nlm.nih.gov/articles/PMC12158356/)
- Niska 2024: app comfort indicator compared with cyclist survey and laser IRI; IRI judged not relevant (ÖZET) — [DOAJ](https://doaj.org/article/a209bc0599914a06b66070712bc19505)
- A 2024 review of cycling-surface vibration analysis (UHasselt, listing DCI, RMS, IRI, Cycling Comfort Index) exists (DOI and authors not obtained; 503 on fetch; ÖZET from search only) — [UHasselt PDF](https://documentserver.uhasselt.be/bitstream/1942/46226/1/1-s2.0-S2352146525001607-main.pdf)

### Inferences
- The thesis algorithm (RMS of gravity-projected vertical acceleration, 1-s blocks, handlebar phone, speed normalised, mapped to 1-5) belongs to the Zang 2018 / Ahmed 2024 / Karakaya 2023 family; Zang uses the same gravity projection and a 0.5 Hz high-pass (thesis uses 0.4 Hz); speed normalisation is rare in these works.

### Gaps
- Original validation data for SEE.SENSE (r = 0.91) and DCI not read.
- No crowdsourced index found that has been validated on rider ratings at pass level.

## 5. What is known about repeatability (test-retest) of vibration-based comfort indices across passes?

### Takeaway
Almost no published work quantifies pass-to-pass repeatability of an index; what exists is a descriptive difference of IRI estimates across rides (Zang 2018). Papers instead rely on aggregation or note the problem as a limitation.

### Cited Findings
- Zang et al. 2018 (experiment 2, 8 sections, 6 rides per section, 3 riders, 2 bike/phone setups): mean difference between setups 1.80 m/km; within-setup mean differences 0.76 m/km (mountain bike with holder) and 0.66 m/km (city bike, phone taped); differences grew on rougher roads; no formal repeatability statistic — [PMC5876687](https://pmc.ncbi.nlm.nih.gov/articles/PMC5876687)
- Karakaya et al. 2023: repeatability not quantified; relies on the large sample; acknowledges that phone model, bike type, weather and surface change over time may matter without measuring them — [ar5iv](https://ar5iv.labs.arxiv.org/html/2305.01712)
- Cano-Moreno et al. 2022: three repetitions per driver/mode/pavement; mean RMS across drivers differs by up to ~0.9 m/s² (asphalt MAX 2.6 vs 3.0 is 0.4; pavers ECO 3.7 vs 3.6) but no variance statistics reported in the summary I saw — [MDPI](https://mdpi.com/2075-1702/10/8/688)
- Ahmed 2024: repeatability not reported; number of runs not stated — [PMC11598498](https://pmc.ncbi.nlm.nih.gov/articles/PMC11598498/)

### Inferences
- The thesis's ICC(1,1) of ln(index) (0.73 with 14 streets, 0.23 without K17) therefore has no published benchmark that I could find.

### Gaps
- No ICC / test-retest study found for e-scooter or bicycle comfort indices.

## 6. Source register (verification status, for the report writer)

### Takeaway
About 14 sources are fully or partly verified; others are cited second-hand and flagged. DOIs listed come from the pages fetched unless marked.

### Cited Findings
- Cano-Moreno J. D., Cabanellas Becerra J. M., Arenas Reina J. M., Islán Marcos M. E. (2022). Analysis of E-Scooter Vibrations Risks for Riding Comfort Based on Real Measurements. Machines 10(8), 688. DOI 10.3390/machines10080688. TAM METİN — [link](https://mdpi.com/2075-1702/10/8/688)
- Same authors (2023). Analysis of E-Scooter Vibrations from Health Perspective: A Case Study. Machines 11(7), 761. DOI 10.3390/machines11070761. TAM METİN — [link](https://mdpi.com/2075-1702/11/7/761)
- Cano-Moreno J. D., Arenas Reina J. M., Parra Lanillos V. C., Islán Marcos M. E. (2024). Sensitivity of Mass Geometry Parameters on E-Scooter Comfort: Design Guide. Sensors 24(2), 399. DOI 10.3390/s24020399. TAM METİN — [link](https://www.mdpi.com/1424-8220/24/2/399/htm)
- Ahmed T., Pirdavani A., Wets G., Janssens D. (2024). Sensors 24(22), 7210. DOI 10.3390/s24227210. TAM METİN — [link](https://www.mdpi.com/1424-8220/24/22/7210)
- Lee D., Yoo H., Lee J., Jeong G. (2025). Sensors 25(11), 3520. DOI 10.3390/s25113520. TAM METİN — [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12158356/)
- Zang K., Shen J., Huang H., Wan M., Shi J. (2018). Sensors 18(3), 914. DOI 10.3390/s18030914. TAM METİN — [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5876687)
- Pérez-Zuriaga A. M. et al. (2022). Sensors 22(21), 8215. DOI 10.3390/s22218215. TAM METİN — [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9656887)
- Virin A., Khongsomchit L., Kaewunruen S. (2025). Frontiers in Built Environment 11. DOI 10.3389/fbuil.2025.1497331. TAM METİN (article number not recorded) — [link](https://www.frontiersin.org/articles/10.3389/fbuil.2025.1497331/full)
- Karakaya A.-S., Thomas L., Koljada D., Bermbach D. (2023). arXiv:2305.01712. TAM METİN (preprint; peer-reviewed venue not identified) — [link](https://ar5iv.labs.arxiv.org/html/2305.01712)
- Gao J., Sha A., Huang Y., Hu L., Tong Z., Jiang W. (2018). J. Cleaner Production 192, 531-541. DOI 10.1016/j.jclepro.2018.04.275. ÖZET — [link](https://eprints.whiterose.ac.uk/130455/)
- Ventura R., Ghirardi A., Vetturi D., Maternini G., Barabino B. (2024; online 2023). Int. J. Transportation Science and Technology 16, 68-86. DOI 10.1016/j.ijtst.2023.10.010. ÖZET (journal/volume/pages from a search summary) — [link](https://iris.unibs.it/handle/11379/589067)
- Turner M. M. (2024). Cycling on rough roads: A model for resistance and vibration. Vehicle System Dynamics (DOI not verified); arXiv:2405.00019. ÖZET — [link](https://arxiv.org/abs/2405.00019)
- Niska A. et al. (2024). J. Traffic Transp. Eng. (English ed.) 11(4), 747-760. ÖZET, İKİNCİL for volume/pages — [link](https://doaj.org/article/a209bc0599914a06b66070712bc19505)
- Sousa N. N. et al., Revista Transportes 22(69), DOI 10.3895/rts.v22n69.21280. ÖZET (year and full authors not verified) — [link](https://periodicos.utfpr.edu.br/rts/article/view/21280)
- İKİNCİL, doğrulanmadı: Bíl et al. 2015 (Transp. Res. Part C, DOI 10.1016/j.trc.2015.05.007); Luedemann & Nascimento 2022 BikeVibes (DOI 10.1145/3557991.3567779); Vetturi et al. 2022 (Transp. Res. Procedia 62, 743-751); Mahecha Nuñez et al. 2020 (Transp. Res. A 137, 447-458); Cafiso et al. 2022 (Case Stud. Constr. Mater.); Antoniazzi & Davoli (e-scooter, 1.95-4.76 m/s² at 25 km/h).

### Inferences
- ISO 2631-1/5349 standards themselves were not read; descriptions of the bands come from the Cano-Moreno papers and from search summaries (frequency range ~0.5-80 Hz, Wh for ISO 5349, Wk for vertical seated/standing axis). Resmî standard text and TS karşılığı doğrulanmadı.

### Gaps
- Papers blocked/paywalled: Bíl 2015, Niska 2024 full text, Sousa, Ventura full text, UHasselt review, Cafiso 2022.
- Coverage of Turkish-language literature and of e-scooter rider-rating studies was not attempted; I stopped around 20 tool calls, slightly over the suggested budget, with no independent search for VDV-specific scooter studies beyond those above.
