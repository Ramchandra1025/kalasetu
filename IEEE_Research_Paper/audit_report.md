# KalaSetu paper audit report

**Audit date:** 2026-11-22  
**Audit target:** the attached monolithic IEEEtran draft, title “KalaSetu: An AI-Powered Market Intelligence and Global Market Linkage Platform for Indian Artisans.”  
**Input SHA-256:** `CA99D19206DD68FDC8968FD64179F2E7E0358907CB139887BBC711EDD754DA27`  
**Repository:** `E:\kalasetu`, branch `upgrade/kalasetu-ai-suite`.

This report was produced before any paper edits. The attached draft exists outside the repository, and `IEEE_Research_Paper/main.tex` is a separate, already-present manuscript with different structure and wording. This audit does not treat that existing source or its PDF as the attached draft. No project source, dataset, model, configuration, database, or dependency was changed during this audit. Test execution was done in a temporary copy because repository tests can write model artifacts.

## A. Executive summary

| Area | Assessment |
|---|---|
| Overall factual accuracy | Mixed. The draft accurately identifies many technologies and several historical artifact values, but important statements do not describe the current saved artifacts or current source. |
| Scientific reliability | Low for performance claims. The datasets are tiny, synthetic or controlled; several “evaluations” are in-sample, rule demonstrations, or hard-coded examples. There is no real artisan, buyer, sales, transaction, or field study evidence. |
| ML result reliability | Diagnostics only. Current pricing validation uses four synthetic rows; demand metrics come from an older saved model and six synthetic rows; the other headline scores have serious evaluation limitations. |
| System evidence | Some historical QA evidence supports route, asset, error-handling and smoke-test checks. The present full test collection fails due to a stale inventory import. The prior 148-pass report is historical, not a current passing test result. |
| IEEE/layout status | Uses `IEEEtran` conference class, but the source forces page numbers and “Figure” captions, uses a custom author tabular and non-IEEE keyword/bibliography styling, and references a missing `flowchart.png`. No LaTeX compiler is installed in the current shell, so compilation could not be independently verified. |
| Submission readiness | **NOT READY FOR SUBMISSION.** Major scientific, experimental, current-state, and formatting corrections are needed. |

### Critical findings

1. The attached manuscript reports an old pricing result (MAE INR 113.16 on five rows) and old feature importances. The current November 14 pricing artifact is v2, with a 21/4/5 train/validation/reserved-test split; its validation MAE is INR 201.23 on four synthetic rows. No result is stored for the reserved test fold.
2. “Global Market Linkage” is unsupported by the available India-region fixtures and implementation evidence. “Fair pricing” also overstates a model trained against synthetic `fair_price` values; no real accepted-price labels or fairness analysis exist.
3. The draft says every AI response carries `research_valid` and `prototype` flags. The common success response does not set these fields, so this is false as an API-wide claim.
4. Twelve smoke-tested services are reported as if the whole 14-service registry had passed the same smoke test. The registry has 14 entries; the historical smoke artifact covers 12. Voice and DPP have different test coverage.
5. Several perfect metrics are not generalization results: inventory is evaluated on the same 30 rows with a target derived from input features; voice evaluates eight text strings rather than audio; craft verification metrics are computed from hard-coded similarity values rather than image pairs; DPP verification checks a self-stored hash; NLP category accuracy is from keyword rules.
6. The draft describes orders as clustered before routing, but KMeans is not used in the route optimizer or route output.
7. The referenced `flowchart.png` is absent. The existing `IEEE_Research_Paper/main.pdf` is for a separate manuscript and cannot validate or substitute for compiling the attachment.

## B. Repository and evidence inventory

The checked registry contains 14 services: cataloguing, pricing, demand, market, recommendation, waste, anomaly, NLP, OCR, voice, inventory, logistics, sustainability, and digital product passport. A separate experimental verification module exists but is not a registered service. The AI blueprint has five endpoints; the application registers six principal blueprints. Backend and frontend source were inspected for API architecture, and relevant training, inference, evaluation, dataset, artifact, test and QA files were inspected for the manuscript claims.

Relevant evidence includes:

- `backend/ai/registry.py`, `backend/ai/base_service.py`, `backend/routes/ai_routes.py`, and `backend/app.py` for registry, response envelope and API integration.
- `ai/*/config.py`, `dataset.py`, `features.py`, `model.py`, `train.py`, `evaluate.py` for individual modules.
- `ml/datasets/*`, `ml/models/*`, `research/experiments/*`, `research/evaluation/*`, and `research/results/*` for fixtures and artifacts.
- `tests/ai/*`, `report.md`, and the project QA/evaluation files for test evidence.
- `IEEE_Research_Paper/` for the pre-existing, separate sectioned paper and its figures.
- The attached source at the path recorded above for the actual audit target.

### Dataset inventory relevant to the paper

| Module | Stored evidence | Size / structure | Research limitation |
|---|---|---|---|
| Pricing | `ml/datasets/pricing/pricing.csv` | 30 rows; synthetic price target; 6 numeric plus categorical raw inputs, with derived features and one-hot expansion | `fair_price` is generated/synthetic, not observed accepted or fair market price. |
| Demand | `ml/datasets/demand/demand.csv` | 40 rows; 8 raw predictors plus `future_demand`; no date/time field | Cannot establish out-of-time forecast skill. |
| Cataloguing | `ml/datasets/cataloguing/` | 12 controlled images; 3 each across four categories | Tiny, narrow image corpus. |
| Anomaly | `ml/datasets/anomaly/anomaly.csv` | 30 synthetic rows; 14 labeled anomalies | Labels are constructed fixtures; no confirmed fraud outcomes. |
| Inventory | `ml/datasets/inventory/inventory.csv` | 30 rows, 15 columns including `stockout_count`; no valid `future_stockout` target | Current training code expects a missing target; older evaluation is leakage-prone. |
| Logistics | `ml/datasets/logistics/logistics.csv` | 20 synthetic coordinate records | No road network, live traffic, or measured delivery outcomes. |
| OCR | `ml/datasets/ocr/ocr.csv` plus controlled images | 8 generated text images | Tests clean, synthetic rendered text only. |
| NLP | `ml/datasets/nlp/product_text.csv` | 24 product descriptions | Synthetic texts; no independent annotator or held-out category set. |
| Recommendation | `ml/datasets/recommendation/` | 24 synthetic buyer-product pairs, 6 buyers | No observed clicks, purchases, or buyer feedback. |
| Market | `ml/datasets/market/` | 24 synthetic records | Weighted rule scores, not measured market outcomes. |
| Waste | `ml/datasets/waste/` | 24 synthetic records | Heuristic estimates, no measured reuse or sale outcomes. |
| Sustainability | `ml/datasets/sustainability/` | 30 synthetic records | Heuristic factors, no certified life-cycle assessment. |
| DPP | `ml/datasets/dpp/` | 30 generated records | Completeness and self-hash checks do not establish factual provenance. |
| Craft verification | No image-pair corpus | `ml/datasets/verification/pairs.csv` is absent | Current pair evaluator cannot run on real labeled pairs. |
| Voice | No audio corpus | Eight manually written text examples | Does not evaluate speech recognition or audio conditions. |

The draft’s blanket statement that every module dataset has 8–40 records is therefore not accurate: some modules have no task-appropriate evaluation corpus, while other available fixtures are not independent datasets.

## C. Paper claim verification matrix

Statuses use the requested vocabulary. A single row may cover multiple adjacent statements that make the same verifiable claim.

| ID | Paper claim | Evidence checked | Status | Required correction |
|---|---|---|---|---|
| C01 | KalaSetu is a market-intelligence and “Global Market Linkage” platform for Indian artisans. | App routes, registry, India-region synthetic datasets and UI/API source | PARTIALLY VERIFIED / MISLEADING | Describe it as an Indian artisan marketplace prototype with market-intelligence decision support. No global buyer, export, or cross-border flow is evidenced. |
| C02 | Web client, Flask API and Supabase store records/images. | Frontend source, Flask app/config and storage calls | VERIFIED, with qualification | State that the app integrates a browser client, Flask API and Supabase configuration/storage. Do not imply that live production connectivity or end-to-end transactions were tested. |
| C03 | Registry contains 14 AI services. | `backend/ai/registry.py` | VERIFIED | Keep count; name the actual registry modules. Distinguish the experimental verification module from registered services. |
| C04 | The 14 services include fair pricing and demand prediction. | Pricing/demand source and synthetic targets | PARTIALLY VERIFIED / MISLEADING | Call them prototype price estimation and demand scoring/regression. `fair_price` is synthetic and demand rows are undated. |
| C05 | Learned models include XGBoost, EfficientNet-B0, Isolation Forest and TF-IDF. | Module source | MISLEADING | XGBoost, EfficientNet-B0 and Isolation Forest are estimators; TF-IDF is a text representation. Many modules use heuristics or external tools. List methods by module and state which are learned. |
| C06 | Explainable scoring engines return factor contributions. | Market/recommendation APIs and factor rules | PARTIALLY VERIFIED | True for selected weighted engines; do not generalize to every service/response. Note that contributions are rounded and displayed scores may be clipped. |
| C07 | All 12 smoke-tested AI services passed. | `research/results/ai_service_smoke_test.json`; historical `report.md` | VERIFIED AS HISTORICAL | Attribute to the recorded smoke artifact and date/context. Do not say current full system validation or equate it to all 14 services. |
| C08 | Automated suite of 148 tests passed. | Historical QA report says 148; fresh full pytest collection | OUTDATED | State the historical report separately. Current full collection fails because `tests/ai/inventory/test_inventory.py` imports removed `create_inventory_label`; excluding that file yielded 135 passes in the temporary safe copy. |
| C09 | 11/11 pages and 64/64 page assets served; 33/33 navigation links checked. | Historical QA report, local HTTP checks | VERIFIED AS HISTORICAL | Label as historical QA results, not current acceptance or browser interaction. |
| C10 | Module datasets are 8–40 records and pipeline validation only. | Dataset inventory and artifact flags | PARTIALLY VERIFIED | Most available fixtures are small and marked synthetic; no dataset exists for some claimed tasks. Say “available fixtures are small or absent and synthetic/controlled.” |
| C11 | Pricing MAE INR 113.16 on five held-out synthetic quotes. | Old five prediction/error artifact recomputes to MAE 113.156; current v2 artifact is Nov 14 | OUTDATED | Replace with current v2 validation MAE INR 201.23, n=4, and reserve 5-row test without reporting test performance; clearly diagnostic only. |
| C12 | Paper separates pipeline validation from research-valid evaluation. | Draft text and artifact flags | PARTIALLY VERIFIED | The stated principle is sound, but the draft violates it by presenting invalid/old metrics as held-out model results. Apply qualification consistently. |
| C13 | KalaHeart is a prototype artisan marketplace with listed features. | Cited RRRAI 2026 paper and proceedings record | VERIFIED, subject to precise attribution | Keep citation and avoid claiming KalaSetu evaluation or effect from KalaHeart evidence. Bibliographic entry should include DOI. |
| C14 | EU ESPR makes DPP a market requirement for exporters. | Regulation (EU) 2024/1781 | MISLEADING | Applicability depends on product groups and delegated requirements; do not claim a universal current exporter mandate. Cite the regulation carefully. |
| C15 | XGBoost is used for price and demand; EfficientNet multitask heads for image labels. | Current pricing/demand configs and cataloguing model | PARTIALLY VERIFIED | True in source, but model artifacts and datasets differ in currency/validity. Explain tiny data and do not imply demonstrated task performance. |
| C16 | TF-IDF, cosine similarity and Jaccard are standard methods. | NLP/OCR source and cited IR/Scikit-learn references | VERIFIED | Describe them as representation/similarity metrics, not a learned prediction model. |
| C17 | Source/artefacts in repo; all values read from research and QA files. | Repository inspection; some values are from current source and some artifacts are stale | PARTIALLY VERIFIED | Cite exact artifacts and dates in the corrected paper. Clearly distinguish source configuration from the artifact that was actually evaluated. |
| C18 | Pricing split 21/4/5, 30 quotes, 21 features, seed 42. | Current pricing comparison v2 and preprocessing | PARTIALLY VERIFIED / OUTDATED | 21/4/5 and seed 42 are current; 21 features is stale. Current fitted one-hot pipeline has 32 columns; 5 are reserved test rows, not reported test results. |
| C19 | Demand split 28/6/6, 40 rows, 15 features, XGB 300/depth6/lr .05. | Current demand source/config; saved model from Oct 8 | PARTIALLY VERIFIED / OUTDATED | Source settings and split are verifiable, but stored v1 model predates the newer preprocessing implementation. No temporal field exists. Label metric as old synthetic artifact, not current retrained result. |
| C20 | Cataloguing uses pretrained EfficientNet-B0, dropout .30, AdamW 1e-4, batch 4, 224px, 10 CPU epochs. | Cataloguing config, training source and artifact | VERIFIED | Retain with 12 images and small split caveat. |
| C21 | Cataloguing data are 12 images, 3/category; 8 train and 2 validation. | Dataset and training history | VERIFIED | Clarify remaining 2 images are test split if describing the split; no saved held-out test performance. |
| C22 | Isolation Forest has 300 trees and contamination .10; Tesseract PSM 6 English. | Configs | VERIFIED | Current source config is verified; saved anomaly model/evaluation predate normal-only training changes. OCR metrics are synthetic controlled-image metrics. |
| C23 | Roadmap code changes have not been retrained, so results are stored artifact outputs. | File dates, source changes and artifact metadata | PARTIALLY VERIFIED / OUTDATED | Pricing v2 was actually trained/stored Nov 14. Demand, anomaly and inventory artifacts remain older than later source revisions. Describe per module rather than globally. |
| C24 | QA: 148 tests, 9 JS syntax checks, pages/assets/links, 12 AI smoke tests. | `report.md` historical QA | VERIFIED AS HISTORICAL | Do not present as a fresh run. Current full pytest fails collection. |
| C25 | Protected routes return 401; invalid input 400; traversal 404; generic 500 hides errors; CORS fix. | Historical QA report and route/source review | VERIFIED AS HISTORICAL / PARTIAL | Attribute these checks to the QA report. AI blueprint itself has no auth guard; avoid suggesting every API is protected. Live account and Supabase flows were untested. |
| C26 | One call per AI service latency under .35s for 9, logistics 5.137s, cataloguing 4.238s, pricing 3.268s, fastest .005s. | Historical smoke-test result | VERIFIED AS SINGLE-RUN OBSERVATION | Label as one-call smoke-test wall times, not benchmarked latency; no repetitions, load profile, hardware or latency distribution. |
| C27 | Cataloguing training/validation loss and accuracies as stated; smoke confidence .350/.364/.167. | `research/results/cataloguing/training_history.json`, smoke result and saved model | VERIFIED AS STORED DIAGNOSTIC | Preserve only as training/validation diagnostics; not a test-set result. Softmax confidence is not calibrated confidence. |
| C28 | Pricing table reports five held-out errors/metrics and old importances. | Current and historical pricing artifacts | OUTDATED | Replace with v2 validation values and current importances, or omit an over-detailed performance table. Explicitly state n=4 synthetic validation and no reserved-test score. |
| C29 | Demand feature importances previous-demand .494 and historical-demand .389. | Old demand training result | OUTDATED | Do not present as current model explanation; if retained, attribute to old v1 stored artifact and synthetic data. |
| C30 | Market and recommendation weighted scoring results explain buyer/market rankings. | Module source and `research/results/market/market_evaluation.json`, recommendation result | PARTIALLY VERIFIED | Formula/weight computation is reproducible; scores are heuristic synthetic rankings, not measured market opportunity or preferences. Market “competition” term has positive direction despite wording suggesting pressure. Recommendation double-counts demand via fit and demand relevance. |
| C31 | Anomaly: 30 activities, 14 labels, risk range/mean and confusion matrix. | `research/evaluation/anomaly/evaluation_results.csv` and summary | VERIFIED AS IN-SAMPLE DIAGNOSTIC | TN=15, FP=1, FN=12, TP=2; precision .667, recall .143, accuracy .567 recompute correctly. This old evaluation used all rows for fitting; current source now specifies normal-only train fit but its new artifact is absent. |
| C32 | OCR 95.26 confidence, 97.22 Jaccard, 7/8 categories correct. | OCR evaluation summary/results and controlled image generator | VERIFIED AS SYNTHETIC PIPELINE CHECK | Retain only as controlled synthetic-image check. “Confidence” is Tesseract word confidence, not classifier probability. |
| C33 | NLP quality 75.38, 15 HIGH/9 MEDIUM, 100% category accuracy. | NLP source, 24-row product text set and saved summary | PARTIALLY VERIFIED | Category detection is keyword rules; quality is a hand-coded heuristic; no held-out annotation. TF-IDF vectorizer does not produce these classifications. |
| C34 | Voice eight sentences at 100% language and intent accuracy. | `ai/voice/evaluate.py`, saved result and no audio corpus | MISLEADING if called voice recognition accuracy | The evaluator feeds text strings to language/intent functions; it does not run audio recognition. State as eight controlled text-rule examples only. ASR calls external Google recognition service. |
| C35 | Craft verification eight pairs at accuracy/precision/recall/F1=1 at .75. | `ai/verification/evaluate.py`, `research/results/verification/evaluation_test.json`; missing pairs dataset; zero-byte `predict.py` | INCORRECT as model evaluation | Scores are a hard-coded 8-value similarity example. No image-pair inference or labeled pair evaluation occurred. Remove from performance results and identify as unvalidated experimental code. |
| C36 | Inventory 30 rows at accuracy 1.0. | Old inventory evaluation and current inventory dataset/trainer | MISLEADING | Same 30 rows are evaluated; label is derived from stock/coverage inputs, causing target leakage. Current trainer expects absent `future_stockout`; old evaluator references a removed function. Do not report as predictive accuracy. |
| C37 | DPP: 30 completeness scores 100 and 30 verified hashes. | `research/evaluation/dpp/evaluation_summary.json`, DPP source | PARTIALLY VERIFIED / MISLEADING | Stored summary is correct, but records are self-generated; hash comparison detects changes relative to embedded digest and is not signer authentication, factual provenance or blockchain verification. |
| C38 | Logistics: four routes cover 19 stops from depot 0; 111.973 km total / 27.993 average; validity passes. | `research/evaluation/logistics/evaluation_summary.json`, route source and 20-row fixture | VERIFIED AS SYNTHETIC GEOMETRIC ROUTE DIAGNOSTIC | Keep with caveat: Haversine straight-line distances, synthetic coordinates; no road routing or delivery outcome. Capacity is an optimizer constraint; validation mainly checks route shape/coverage. |
| C39 | Sustainability mean 77.98, range 51.83–91.69, carbon 7.781 kg, counts 16/11/3 and component values. | Saved sustainability evaluation and source | VERIFIED AS HEURISTIC OUTPUT | Report as outputs on synthetic fixture, not environmental measurement; material/carbon factors are prototype values and not certified LCA factors. |
| C40 | Weighted sum engines are explainable and contribution terms sum to displayed score. | Market/recommendation source | PARTIALLY VERIFIED | Raw contributions sum before clipping/rounding. API rounds contributions, and score clipping/input bounds may prevent exact displayed equality. Limit claim to implemented factor attribution, not explanations of causal validity. |
| C41 | Every response has `research_valid` and `prototype` flags. | `backend/ai/base_service.py` and service wrappers | INCORRECT | Common success envelope does not add these flags. Some artifacts/configs contain a research-valid marker; this does not mean every runtime response carries it. |
| C42 | Fourteen adapters use lazy model imports and safe failures. | AI service imports and `backend/ai` modules | PARTIALLY VERIFIED / INCORRECT | DPP imports service code at module load; not all imports are request-lazy. Historical forced failures returned generic 500, but the response envelope and source paths should be described accurately. |
| C43 | Orders are clustered then routed with KMeans/OR-Tools. | `ai/logistics/model.py`, `optimizer.py`, evaluation source | INCORRECT | KMeans is fit/available separately; route evaluation and API optimizer do not apply cluster predictions. Describe the OR-Tools routing path alone. |
| C44 | “All” outcomes are pipeline validated and platform safe/functional. | Historical QA plus uneven module coverage/current test collection | MISLEADING | State only the specific historical checks. Some modules are unintegrated or tested only by examples; the current suite has a collection error. Avoid platform-wide “validated,” “safe,” or “production-ready.” |
| C45 | All module datasets are small/synthetic and no real-world accuracy is claimed. | Dataset inventory, artifact metadata, project sources | PARTIALLY VERIFIED | Correct intent. Refine to “available fixtures are synthetic/controlled and very small; some claimed tasks have no appropriate dataset.” |
| C46 | Stored artifacts predate roadmap/source changes. | Artifact timestamps and current pricing v2 | INCORRECT as blanket statement | Pricing v2 is Nov 14. Other stored artifacts are old; give artifact dates/module context. |
| C47 | QA excluded browser interactions, live Supabase/EmailJS, OTP/account/checkout/order tracking; schema empty; CSRF/rate-limit gaps. | Historical QA report, `database/schema.sql`, app/auth source | PARTIALLY VERIFIED | Keep only as limitations documented in historical QA/current source. Do not imply current live service state was newly checked. |
| C48 | Conclusion: 14-service integrated platform; per-recommendation inspectability; software reliability and safe failure proven by 148 tests etc. | Registry, selected scoring endpoints, historical QA, fresh test collection | PARTIALLY VERIFIED / MISLEADING | Narrow to prototype integration and historical checks. Not every recommendation/API response provides contributions or flags; 148-pass is stale. |
| C49 | Future work: real data, temporal splits, baselines, model comparisons, language/OCR/speech benchmarks, schema/security/user study. | Current gaps in sources/datasets | VERIFIED AS PROPOSALS | Retain as planned work; phrase as not yet performed. |
| C50 | References support the cited methods and examples. | Bibliographic records and publisher/official pages | MOSTLY VERIFIED | Entries broadly exist; add DOIs/URLs where appropriate, correct precision, and ensure claims are no stronger than cited source. Hyndman & Koehler discuss limitations of forecast metrics including MAPE; cite as caution rather than endorsement. |

## D. ML module verification

### Pricing

Current candidate comparison (`research/experiments/pricing/model_comparison.json`, Nov. 14, 2026) records 30 synthetic rows, seed 42, 21 train / 4 validation / 5 reserved test. The active XGBoost validation metrics are MAE 201.2261 INR, RMSE 233.0458 INR, MAPE 5.8604%, and R² 0.9381. Random Forest has validation MAE 214.3515, RMSE 228.0496, MAPE 5.7578%, R² 0.9407; CatBoost MAE 370.6892, RMSE 438.0876, MAPE 9.1908%, R² 0.7811. The source retains XGBoost during pipeline upgrade, noting that four validation rows are too few for reliable selection. The reserved 5-row test fold has no reported score and was not evaluated in this audit.

The older five-pair pricing artifact reproduces MAE 113.156, RMSE 153.326, MAPE 4.086%, R² 0.980831, but does not describe the current v2 pipeline. Its old importance ranking (labour cost .468, production hours .253, complexity .149) is superseded by current artifact importances (production hours .3757, material cost .2090, complexity .1424, labour cost .1172). Read-only inference of the current stored model on the four validation rows exactly reproduced the current saved comparison values; no model was trained or written by this audit. Predictions were approximately 2511.58, 2836.08, 3767.01 and 4980.42 against targets 2700, 3200, 3800 and 5200. These are diagnostics on synthetic target values, not real fair-price performance.

### Demand

The dataset has 40 rows and no timestamp. Current source uses 300-tree XGBoost with depth 6, learning rate .05 and a 28/6/6 random split (seed 42); one-hot encoded input dimensionality is 15. Stored v1 model/evaluation dates from October, before the latest training/preprocessing source changes. The saved six-row result is MAE 1.59345, RMSE 2.30947, R² .961389, MAPE 1.64123%. Read-only inference of the stored artifact on the reconstructed six-row partition reproduced the stored values. Because the data are synthetic and undated, neither future forecasting nor out-of-time performance is established.

### Cataloguing

The repository uses ImageNet-pretrained EfficientNet-B0 with a 1280-dimensional backbone and three output heads (category, material, colour), 224-pixel inputs, dropout .30, AdamW 1e-4, batch size 4 and 10 epochs. The fixture has 12 images (four categories, three per category); the split is 8/2/2. The stored training history shows train loss 4.975 at start, minimum 3.825 at epoch 8, final 4.373; final train accuracies category .375, material .75, colour .625. Validation loss reached 4.557 at epoch 1 and ended 4.910; validation category accuracy fell from 1.0 to 0, colour was 0. The smoke example misclassified a pottery image as metal craft with output scores .350 category, .364 clay material and .167 brown colour. There is no saved held-out test metric and no calibration analysis.

### Anomaly detection

The stored Oct. 9 evaluation labels 14 of 30 activities as anomalies and yields risk-score range 41.96–62.66, mean 47.2492, three “suspicious” flags, and no high-risk scores. Recomputed confusion is TN=15, FP=1, FN=12, TP=2; accuracy .5667, precision .6667, recall .1429. This evaluation is in-sample and based on constructed synthetic labels. Current Nov. source now specifies a stratified 75/25 split and fitting only normal training rows, but no corresponding new saved evaluation artifact is present. The paper must not conflate this current code with the older stored result.

### OCR and NLP

OCR is Tesseract OCR with English, OEM 3 and PSM 6, followed by source-controlled cleanup and keyword rules. Its eight images are generated from the expected strings. Stored outputs are 87.5% category match, mean Tesseract confidence 95.26 and mean token Jaccard 97.22%; the category error is the brass-lamp/carving text assigned to wood craft. These values are controlled fixture checks, not real OCR accuracy.

NLP uses a TF-IDF vectorizer (up to 5,000 terms, unigram/bigram) for text representation and separate keyword/heuristic functions for category and description quality. The 24-row synthetic set yields mean quality 75.38, with 15 high and 9 medium; the reported 100% category match is a rule match on the same examples, not a held-out learned classifier. Average pairwise TF-IDF cosine similarity is descriptive only.

### Voice and craft verification

The voice evaluator tests eight manually supplied text examples and returns 100% language/intent matches. It does not evaluate audio. The inference service calls `recognize_google`, a remote speech recognition dependency, before language/intent rules. There is no audio corpus.

The verification evaluator has eight fixed similarity values and four positive/four negative labels; the stored 1.0 precision/recall/F1 at threshold .75 is arithmetic on those values, not EfficientNet image-pair inference. The expected pairs CSV is absent, the pair evaluation script cannot run on a real dataset, and `ai/verification/predict.py` is empty. The module is not in the 14-service registry.

### Inventory

The saved Oct. evaluation reports 30/30 accuracy for four stock-status labels. It evaluates the same rows used to derive the labels, and `current_stock`/coverage features are available to the predictor, so the metric is leakage-prone and in-sample. Current training expects `future_stockout`, which is missing from the dataset; the legacy evaluator imports a removed `create_inventory_label` function. Do not report 1.0 as predictive performance.

### Logistics

The OR-Tools VRP uses four vehicles, capacity 10, Path Cheapest Arc initialization, Guided Local Search, a five-second solver limit and Haversine distance with Earth radius 6371 km. The saved route result uses synthetic coordinates and depot node 0, covering the 19 non-depot nodes once across routes of 6, 6, 5 and 2 stops. Saved route total is 111.973 km and mean 27.993 km. The validator checks depot endpoints and customer coverage; the solver imposes capacity. These are straight-line geometry diagnostics, not road distances or delivery-efficiency measurements. KMeans is not applied in this optimization path.

### Sustainability, waste, market, recommendation and passport

- **Sustainability:** 30 synthetic products; mean heuristic score 77.98, range 51.83–91.69; 16 high, 11 medium, 3 low; mean estimated footprint 7.781 kg CO2e. Material factors are prototype values, not certified life-cycle inventory data.
- **Waste:** score/value rules use configured weights and material multipliers. The same `reuse_compatibility` input supplies both material-reuse and compatibility terms, double-counting that signal for 0.45 of the nominal weight. Recovered value is an estimate from a heuristic score, not observed resale value.
- **Market:** 24 synthetic rows; saved mean opportunity score 80.05208, 19 high and 5 medium. “Competition” is added with positive weight .10, so more competition raises the score in code despite prose that interprets the term as pressure.
- **Recommendation:** 24 synthetic buyer/product pairs, six buyers; saved average score 62.8779, 10 high and 14 low. Demand affects both product-fit and demand relevance, so it is counted twice. Contributions are rule attributions, not evidence of preference or purchase propensity.
- **DPP:** six weighted completeness groups; SHA-256 over canonical JSON, with the integrity field excluded on validation. Saved 30/30 records have completeness 100 and pass their self-hash check. There is no trusted issuer signature, registry, external provenance check, or blockchain.

## E. Numerical comparison

| Paper value | Verified repository value | Evidence / status |
|---|---|---|
| 14 services | 14 registry entries; separate experimental verification code is not registered | `backend/ai/registry.py`; VERIFIED count |
| 12/12 AI smoke tests | Historical artifact has 12 successful checks, not 14 | `research/results/ai_service_smoke_test.json`; historical |
| 148 tests passed | Historical QA says 148; current collection fails on inventory import; 135 pass when that file is excluded | `report.md`; fresh test in temporary copy |
| 11 pages / 64 assets / 33 links | Historical QA values | `report.md`; not repeated as current results |
| Pricing MAE INR 113.16, n=5 | Old saved rows reproduce it, but current v2 validation MAE is INR 201.226, n=4; 5-row test reserved | `research/results/pricing/*`, `research/experiments/pricing/model_comparison.json`; OUTDATED |
| Pricing RMSE/MAPE/R² | Current validation: INR 233.046 / 5.8604% / .938064 | Current v2 artifact; synthetic validation only |
| Pricing importance labour .468, hours .253, complexity .149 | Current: hours .375712, materials .208990, complexity .142421, labour .117188 | Current v2 `model_comparison.json`; old values outdated |
| Demand metrics | MAE 1.59345, RMSE 2.30947, R² .961389, MAPE 1.64123 on 6 synthetic rows | Stored older artifact; reproduced by read-only model inference |
| Cataloguing best train/final/validation losses | 3.825 / 4.373 / 4.557 best and 4.910 final validation | Training history; diagnostic only |
| Cataloguing smoke output .350/.364/.167 | Same stored output values; pottery category wrong | Smoke artifact; not calibrated probabilities |
| Anomaly confusion / metrics | TN15, FP1, FN12, TP2; precision .667, recall .143, accuracy .567 | Recomputed from 30-row CSV; in-sample |
| OCR 95.26 / 97.22% / 7 of 8 | Matches stored controlled-image result | Synthetic pipeline check |
| NLP 75.38 / 15 high / 9 medium / 100% category | Matches stored summary, 24 examples; category is keyword rule | Not generalization evidence |
| Voice 100% / 8 | Matches text-only stored examples; no audio | Misleading if called voice accuracy |
| Verification metrics all 1.0 / 8 pairs | Stored metrics are arithmetic over fixed scores, not image pairs | Invalid as model performance |
| Inventory accuracy 1.0 / 30 | Stored summary says this; evaluation is in-sample/leakage-prone and current trainer lacks target | Invalid as predictive performance |
| DPP 30/30 at 100% | Stored summary matches; self-generated completeness and self-hash | No factual verification |
| Logistics 111.973 km / 27.993 km | Matches saved route result | Synthetic straight-line routing only |
| Sustainability 77.98 / 7.781 kg / 16-11-3 | Matches stored output | Heuristic synthetic outputs |
| One-call latency figures | Historical one-call values: 9 below .35s; slowest logistics 5.137s, cataloguing 4.238s, pricing 3.268s; fastest .005s | Single smoke calls, not benchmark |

## F. Figures and flowcharts

| Figure/source | Finding | Required action |
|---|---|---|
| `flowchart.png` included by attached source | File is absent from repository and paper folder | Replace with a paper-specific figure grounded in current request/API/service paths or remove the figure and text reference. |
| Layered architecture TikZ in attached source | Broad browser → Flask → Supabase / AI registry structure is plausible; “14 AI” count is correct. It does not justify implying every route is authenticated or every response has flags. | Keep only after correcting response/auth labels and showing optional/external dependencies accurately. |
| Existing `IEEE_Research_Paper/figures/fig1_system_architecture.pdf`, `fig2_ai_request_workflow.pdf`, `fig3_evaluation_framework.pdf` | Belong to the separate existing manuscript; not source evidence for the attached draft as supplied. | Do not silently substitute or overwrite. If reused, inspect and cite their source after matching to the corrected text. |

## G. Equation and algorithm verification

| Equation/algorithm in draft | Verification | Correction |
|---|---|---|
| Weighted score `S=clip(sum w_j r_j, 0, 100)` | Matches selected scoring modules at a high level. | State module-specific weights and input ranges; clipping means displayed sum may differ from raw terms. |
| Per-factor contribution `c_j=w_j r_j` | Matches implemented contribution logic for selected scoring endpoints. | Explain API rounding and avoid implying causal explanation or universal support in every module. |
| Sustainability weighted score and estimated CO2e | Implementation follows configured weighted score and heuristic factors. | Identify all values as prototype heuristics; no certified LCA or measured emissions. |
| Waste recovered value | Matches quantity × material multiplier × score fraction at high level. | Disclose duplicated compatibility signal and say estimated recoverable value. |
| XGBoost prediction as sum of trees | Standard model expression; appropriate. | No change except tie it to actual saved model/config and synthetic diagnostic scope. |
| MAE, RMSE, MAPE and R² definitions | Standard, but MAPE has known limitations and must be interpreted carefully. | Include zero-target handling and do not present small-sample MAPE as robust. The cited Hyndman & Koehler paper should be used as a caution. |
| Isolation Forest risk mapping and thresholds | Current source maps decision function to clipped risk score and uses 50/75 thresholds. | Distinguish current config from older evaluation artifact; do not infer calibrated risk probability. |
| KMeans followed by route optimization | Does not match executed routing path. | Remove the clustering stage from method/flowchart unless code applies it. |

## H. IEEE formatting and bibliography

The source selects `\documentclass[conference]{IEEEtran}`, but several customizations conflict with or bypass typical IEEEtran conference styling:

- `\renewcommand{\figurename}{Figure}` changes the conventional IEEE “Fig.” caption label.
- `\pagestyle{plain}` and `\thispagestyle{plain}` force page numbers.
- The authors are composed using nested custom `tabular` environments instead of IEEEtran author/affiliation blocks.
- Keywords use a manually styled paragraph instead of the `IEEEkeywords` environment.
- The references use a hard-coded `thebibliography` with `\scriptsize`; algorithm packages and commands appear unused.
- Custom float spacing and text sizing may cause layout/page-limit issues.
- `flowchart.png` is missing, so the supplied source cannot compile as-is.

The bibliography entries largely correspond to real works: KalaHeart/RRRAI 2026, EU Regulation 2024/1781, XGBoost, Isolation Forest, EfficientNet, Caruana multitask learning, Tesseract, Manning et al., scikit-learn, Triantaphyllou, Dantzig–Ramser, Lloyd, Sinnott, Hyndman–Koehler, and ESL. Improvements supported by publisher records include adding DOI/URL details (e.g. KalaHeart DOI `10.2991/978-94-6239-723-1_22`, XGBoost DOI `10.1145/2939672.2939785`, Tesseract DOI `10.1109/ICDAR.2007.4376991`). Verify final venue requirements and avoid treating a reference as evidence for claims outside its scope. The Regulation applies through product-group requirements rather than a blanket exporter requirement. The Hyndman–Koehler paper critiques common forecast error measures including MAPE; it does not simply validate the paper’s use of MAPE.

## I. Scientific integrity and reproducibility

### Scientific terminology

- **Pipeline validation**: limited evidence that a code path executes on its fixtures. Supported for some checks.
- **Software testing**: historical QA checks and current partial test run; current full collection is broken.
- **Model testing / validation**: the current pricing four-row validation is only a synthetic diagnostic; several other metrics are in-sample or constructed examples.
- **Generalization**: not established for any module.
- **Real-world evaluation**: no artisan/buyer/user study, real sales, accepted prices, confirmed fraud, or real audio/image benchmark was found.
- **Fairness**: no fairness criteria, protected-group measurements, or trade-off analysis was found; remove “fair” as a demonstrated property.
- **Security**: historical route/error checks are not a security certification; AI routes do not carry an auth guard. QA notes CSRF and login-rate limiting gaps.
- **Sustainability**: the output is a heuristic score and emissions estimate, not an LCA result.
- **Provenance**: hashing detects modification relative to an embedded digest, but does not authenticate who issued the passport or whether claims are true.
- **Global linkage**: no global marketplace, export channel, country-level dataset or cross-border order flow was identified.

### Reproducibility checklist

| Item | Status / gap |
|---|---|
| Datasets | Available fixtures can be located; all are small synthetic/controlled. Verification pair and audio datasets are absent. |
| Training scripts | Present for several ML modules. Current inventory script cannot run on present data due missing `future_stockout`. |
| Evaluation scripts | Present but some are stale or produce example-only metrics; inventory test import is broken; verification pair evaluator expects absent CSV. |
| Model artifacts | Pricing v2, demand v1, cataloguing, anomaly and other saved files exist, but dates and source versions differ. No valid held-out pricing test result. |
| Random seeds / splits | Some seeds/splits documented; demand has no temporal split because no date column. Not every rule-only module has a stochastic evaluation protocol. |
| Preprocessing | Current pricing fits preprocessing within a pipeline; old demand artifact predates latest fit-scope metadata. Historical saved artifact process is not fully auditable. |
| Dependencies | `backend/requirements.txt` lists Flask, dotenv, Supabase, requests, Argon2, Flask-CORS, NumPy, pandas, scikit-learn, XGBoost and CatBoost, but not all research/runtime requirements (e.g. PyTorch/torchvision, Pillow, OpenCV, pytesseract/Tesseract binary, SpeechRecognition/langdetect, OR-Tools). No complete lockfile was identified. |
| Environment | Tesseract executable path and Google speech recognition network dependency are external. Python package versions and hardware details are incomplete. |
| Metric calculation | Stored prediction rows permit recomputing old pricing/anomaly summaries; some “evaluation” values are hard-coded or in-sample. |
| Outputs | Research output paths exist, but rerunning scripts may overwrite model/result files; audit therefore did not execute training/evaluation scripts in the original checkout. |
| Documentation | No one-command reproducibility procedure for all claims; figures and the attached paper are not integrated with a single runnable paper build. |

### Test evidence

The full existing test suite was run from a temporary copy, with secrets set to dummy values and bytecode/cache writes disabled. Collection failed because `tests/ai/inventory/test_inventory.py` imports missing `create_inventory_label` from `ai.inventory.train`. Rerunning while excluding that stale test file gave **135 passed, 7,216 warnings**. This is not a replacement for the historical report’s 148 passed, and it does not establish a current clean full-suite run. The temporary copy was left in place; no repository test was run against model-writing paths.

## J. Correction plan

### CRITICAL

- Replace or remove the stale pricing table/abstract number; report current validation only with n=4 and synthetic-data warning; do not report reserved test performance.
- Remove/qualify verification, voice, inventory and passport perfect metrics; correct the voice and KMeans descriptions.
- Correct API claims about universal response flags, lazy imports, 14-service smoke coverage and route authentication.
- Narrow “global,” “fair,” “validated,” “safe,” and “accuracy” wording to what the code and evidence support.
- Replace missing flowchart asset or remove its inclusion.

### MAJOR

- Correct demand artifact currency; document no timestamped forecasting evidence.
- Separate source settings, saved artifact versions and historical QA values.
- State all model/rule results as synthetic fixture diagnostics and clearly distinguish heuristic modules from learned estimators.
- Correct inventory, DPP, sustainability, route and market/recommendation limitations.
- Add complete reproducibility/environment caveats and report the current test collection failure.

### MINOR

- Use IEEEtran author blocks, `IEEEkeywords`, default Fig. styling and page handling; remove unused packages/custom spacing unless required by venue.
- Add DOI metadata and review reference/citation wording; check caption/table sizing and bibliography format after compilation.
- Align model names, metric precision, units, split names and warning labels throughout.

### OPTIONAL

- Add a repository commit identifier and artifact hashes in a reproducibility appendix if the authors want an immutable snapshot.
- Publish a versioned, non-sensitive environment specification and one-command paper build after the experiment pipeline is repaired.

## Final verdict

**NOT READY FOR SUBMISSION.** The attached draft contains a useful transparent limitations section and several reproducible historical diagnostics, but the core results table and several headline claims no longer match the current repository or exceed what the fixtures establish. A corrected paper should present KalaSetu as a prototype, keep only clearly attributed software/pipeline checks, replace unsupported model-performance claims, and disclose missing evaluation data and the current test issue. The source could not be compiled in this environment because no `pdflatex`, `xelatex`, `lualatex`, or `tectonic` executable was available and `flowchart.png` is missing.

## Source citations for external claims checked

- [EU Regulation (EU) 2024/1781, EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1781/oj)
- [KalaHeart proceedings record](https://download.atlantis-press.com/proceedings/rrrai-26/126026132)
- [XGBoost paper DOI](https://doi.org/10.1145/2939672.2939785)
- [EfficientNet paper, PMLR](https://proceedings.mlr.press/v97/tan19a.html)
- [Scikit-learn paper, JMLR](https://jmlr.org/papers/v12/pedregosa11a.html)
- [Hyndman and Koehler, “Another look at measures of forecast accuracy”](https://doi.org/10.1016/j.ijforecast.2006.03.001)

## K. Post-audit paper changes and verification

The initial audit above was saved before editing the manuscript. The attached draft was copied byte-for-byte to `provided_draft_original.tex` (SHA-256 matches the attachment). A corrected derivative was created as `provided_draft_corrected.tex`; the existing `main.tex`, its sections, figures, and PDF were left untouched.

The corrected derivative changes the unsupported global-market title, narrows price and demand terminology, replaces the stale pricing metric with the current four-row validation result, separates historical QA from the current test run, qualifies the synthetic/heuristic metrics, removes verification scores as model results, corrects the voice and routing descriptions, documents market/recommendation implementation issues, and replaces the missing flowchart file reference with an inline TikZ diagram. The title and contribution claims are now scoped to the implementation evidence.

Static checks on the corrected source found balanced `\begin`/`\end` environments, no missing citation keys, no missing cross-reference labels, and no external figure-file dependencies. The backup hash matches the input attachment. No `pdflatex`, `xelatex`, `lualatex`, `tectonic`, or `latexmk` executable is available, so PDF compilation, rendered layout, and venue-specific page-limit verification remain unverified.

Files created for this paper task:

- `IEEE_Research_Paper/audit_report.md`
- `IEEE_Research_Paper/provided_draft_original.tex`
- `IEEE_Research_Paper/provided_draft_corrected.tex`

The only tracked changes visible after this task remain the pre-existing user changes to `ml/models/pricing/model_metadata.json` and `research/results/pricing/training_result.json`; the repository also contained pre-existing untracked artifacts and audit documents. No project source, model, dataset, configuration, database, dependency, deployment, or Git history was changed by this audit. The test run occurred in a temporary copy.
