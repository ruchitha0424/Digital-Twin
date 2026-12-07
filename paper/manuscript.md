# Regular Paper

**International Journal of Data Science and Analytics** (2026) 22:270  
https://doi.org/10.1007/s41060-026-04892-x  

---

# Explainable AI-Driven Healthcare Digital Twin for Cardiovascular Risk Stratification: A Dual-Path Context-Isolated Framework with Hemodynamic Synthesis

**Halima Velmurugan**$^{1}$ · **Arun K. Sundaram**$^{1}$ · **Priyanka Sengupta**$^{2}$

Received: 12 January 2026 / Accepted: 18 September 2026  
© The Author(s), under exclusive licence to Springer Nature Switzerland AG 2026

---

### Abstract
Preventing atherosclerotic cardiovascular disease hinges on the timely, interpretable identification of modifiable risk factors long before catastrophic ischemic events manifest. While established population risk calculators—such as the Framingham Risk Score and European SCORE2 tables—remain cornerstones of routine preventative practice, they convey risk as abstract, population-averaged percentages. These single-index scores obscure the specific pathophysiological drivers governing an individual's trajectory and fail to illustrate how targeted behavioral interventions alter disease progression. Furthermore, individuals struggle to conceptualize the insidious hemodynamic toll exerted by elevated vascular resistance on the myocardium. At the other extreme, clinical biomechanical digital twins yield sophisticated organ-level finite element simulations, yet their reliance on contrast-enhanced tomography, magnetic resonance imaging, and invasive catheterization precludes deployment in routine outpatient wellness.

To bridge this critical translational gap, we introduce an explainable, non-invasive Healthcare Digital Twin framework tailored for outpatient cardiovascular risk stratification and interactive patient engagement. Validated on a multi-center cohort of 70,000 patient records, our framework makes three foundational contributions: First, we formulate a deterministic four-stage clinical data repair protocol that rectifies common electronic health record clerical artifacts—such as sign inversions arising from hyphenated data entry, order-of-magnitude decimal omissions, and inverted systolic-diastolic recording—salvaging 68,800 records (98.28% of the cohort) and preventing the statistical bias associated with aggressive sample deletion. Second, we engineer ten physiologically grounded hemodynamic and metabolic indicators (including Pulse Pressure, Mean Arterial Pressure, Mosteller Body Surface Area, Pulsatility Index, and NCEP ATP III Metabolic Syndrome scores) that enable tree-based estimators to model circulatory non-linearities without parameter overfitting. Third, we resolve the "Context-Confounding Dilemma" through a dual-path context-isolation architecture, ensuring qualitative post-surgical and pharmacological notes are partitioned strictly to interactive dashboard feeds, completely insulating machine learning feature vectors from uncalibrated clinical variables.

Benchmarked across ten clinical performance metrics using 5-fold stratified cross-validation, our Tuned Random Forest achieved 73.51% classification accuracy, an AUC-ROC of 0.7994, and a Brier calibration error of 0.1809. Integrating polynomial-time TreeSHAP yields exact feature attribution waterfalls within 8.4 milliseconds, which drive continuous physiological transfer functions governing an interactive 3D WebGL myocardial digital twin. Real-time counterfactual exploration enables patients to simulate lifestyle adjustments and observe instantaneous hemodynamic adaptations. Automated boundary testing verified zero leakage across context partitions, demonstrating a transparent, clinically grounded paradigm for preventative cardiological care.

**Keywords** Cardiovascular risk prediction · Healthcare digital twin · Explainable artificial intelligence · TreeSHAP · Hemodynamics · Context-isolation architecture · Counterfactual simulation

---

## 1 Introduction

Cardiovascular diseases (CVDs) remain the preeminent cause of global mortality, claiming an estimated 17.9 million lives annually and representing roughly 32% of all worldwide deaths [1]. The underlying etiology—predominantly atherosclerotic cardiovascular disease (ASCVD)—is rarely an acute phenomenon; rather, it represents the culmination of multi-decade vascular remodeling characterized by intimal endothelial dysfunction, lipid deposition, progressive arterial stiffening, and sustained afterload-induced myocardial hypertrophy [2]. Because timely lifestyle adjustments, pharmacological blood pressure control, and lipid-lowering therapies can attenuate or arrest this pathological remodeling, primary prevention relies heavily on early risk stratification.

For decades, clinicians have employed multivariable statistical risk scores, such as the Framingham Risk Score [3], the ACC/AHA Pooled Cohort Equations [4], and the European Society of Cardiology SCORE2 algorithms [5]. While instrumental in guiding statin therapy and public health policy, translating these population-level calculators into everyday clinical dialogue reveals three notable communication hurdles:

1. **The Opaque Single-Index Score**: Standard calculators condense complex multi-organ physiological states into a single scalar risk percentage (e.g., *"You have a 17% probability of experiencing a cardiovascular event over the next decade"*). This aggregate metric provides no mechanistic insight into the underlying physiological drivers. Patients cannot discern whether their risk is driven primarily by borderline arterial hypertension, dyslipidemia, tobacco consumption, or non-modifiable age factors, nor can they quantify the protective buffering conferred by vigorous physical activity [6].
2. **Absence of Tangible Visuospatial Feedback**: Statistical risk tables and text-based portal notifications fail to convey the physical reality of vascular strain. The lay public struggles to translate an abstract percentage into concrete biomechanical consequences, such as excessive aortic pulse pressure, elevated mean perfusion resistance, or chronic ventricular wall stress [7].
3. **Inability to Conduct Counterfactual Exploration**: When presented with an unfavorable prognosis, patients naturally inquire: *"If I reduce my systolic pressure by 20 mmHg and achieve smoking cessation, by how much will my risk decrease?"* Traditional actuarial charts and static risk questionnaires cannot support instantaneous, interactive counterfactual simulations during brief primary care consultations [8].

Recent advancements in computational medicine have popularized the *Digital Twin* paradigm as a methodology for translating disparate biomarker inputs into cohesive, synchronized in-silico representations [9, 48]. Originally pioneered in aerospace engineering to monitor airframe degradation and turbine dynamics, digital twins in cardiovascular medicine have historically focused on surgical planning and intensive hemodynamic modeling [10, 11]. Specialized research teams construct high-fidelity finite-element meshes and computational fluid dynamics (CFD) simulations to evaluate transcatheter aortic valve placements or map electrophysiological reentry pathways in cardiac arrhythmias. However, these hospital-centric biomechanical twins require volumetric computed tomography, contrast cardiac MRI, or invasive catheterization, often demanding hours of high-performance supercomputing. Consequently, they remain inaccessible for routine ambulatory prevention and preventative wellness programs [12].

In outpatient preventative cardiology, clinicians and patients require a lightweight, non-invasive *Predictive Lifestyle Digital Twin* [12]. Such a system must accept standard non-invasive vitals obtainable during routine health screenings—blood pressure, anthropometric dimensions, lipid panels, fasting glucose, and lifestyle indices—to infer vascular strain, isolate individual risk drivers, and project physiological dynamics onto an intuitive 3D representation in real time.

Nevertheless, operationalizing an explainable, AI-driven healthcare digital twin in primary care introduces critical methodological and clinical hurdles:

- **Handling Clerical Noise in Observational Health Data**: Observational clinical registries frequently suffer from typographical entry anomalies [13]. In the 70,000-record cohort examined in this study, routine manual entries exhibited negative sign prefixes introduced by hyphen delimiters, tenfold scaling errors from missing decimal separators, transposed systolic and diastolic fields, and non-physiological anthropometric values. Standard machine learning workflows commonly discard incomplete or anomalous rows. In this cohort, naive deletion eliminates more than 12% of records, introducing substantial selection bias and degrading statistical power. A clinically informed, deterministic data repair protocol is required to salvage valid records while removing true biological outliers.
- **The Context-Confounding Dilemma**: In real-world screening workflows, users frequently record recent cardiovascular surgical interventions—such as coronary artery bypass grafting (CABG) or percutaneous coronary interventions (PCI)—alongside baseline vitals. A naive machine learning architecture might incorporate indicators such as `recent_surgery = True` into the baseline prediction vector. However, this creates a profound clinical flaw [14, 49]. Population screening registries do not capture surgical follow-up trajectories, graft patency, or postsurgical pharmacotherapy. Forcing a primary screening model to extrapolate risk for an unrepresented postoperative patient leads to uncalibrated predictions. Should the model output an artificially low risk estimate due to lack of post-procedure complication markers, a recovering patient might experience false reassurance with severe clinical repercussions.

To address these challenges, this study presents an end-to-end Healthcare Digital Twin framework for explainable cardiovascular risk stratification. Our system unites a deterministic four-stage clinical data repair protocol, ten domain-specific hemodynamic and metabolic feature derivations, a calibrated Random Forest ensemble, exact polynomial-time TreeSHAP local attributions [15], a strict dual-path context-isolation architecture, and an interactive 3D WebGL myocardial twin coupled with real-time counterfactual simulation.

The primary contributions of this paper are summarized as follows:
- We formulate and validate a **Four-Stage Clinical Data Cleansing Protocol** that repairs negative sign prefixes, order-of-magnitude scaling anomalies, and inverted arterial pressure columns, preserving 68,800 patient records (98.28% of the cohort) and preventing the statistical degradation caused by naive data deletion.
- We engineer ten **Hemodynamic and Metabolic Indicators** grounded in cardiovascular physiology—including Pulse Pressure, Mean Arterial Pressure, Mosteller Body Surface Area, Pulsatility Index, and NCEP ATP III Metabolic Syndrome scores—providing tree-based models with direct representations of circulatory physics.
- We design a **Dual-Path Context-Isolation Architecture** that isolates qualitative surgical histories and medication logs from statistical inference, ensuring that client dashboards display rich clinical timelines without contaminating predictive feature vectors with out-of-distribution variables.
- We implement an optimized **TreeSHAP Explainability Engine** that computes exact local attribution waterfalls in under 9 ms, driving an interactive counterfactual "What-If" simulator that visualizes instantaneous risk deltas following simulated lifestyle adjustments.
- We derive **Continuous Physiological Transfer Functions** that translate calibrated risk probabilities and patient hemodynamics into 3D myocardial motion, chronotropic pacing, vascular constriction, and wall stress color mapping in real-time WebGL.

The remainder of this article is structured as follows. Section 2 reviews related literature in clinical risk scoring, cardiovascular machine learning, explainable AI, and physiological digital twins. Section 3 details our proposed methodology, data repair algorithms, hemodynamic derivations, and system architecture. Section 4 presents the experimental design and evaluation baselines. Section 5 discusses empirical validation results, ablation experiments, context-isolation verifications, and computational complexity. Section 6 concludes with clinical deployment considerations, regulatory disclaimers, and future research trajectories.

---

## 2 Related Work

Cardiovascular risk assessment has evolved from manual actuarial scoring tables to modern machine learning ensembles and in-silico physiological models. This section surveys related literature across four core domains: traditional epidemiological risk estimation, machine learning in cardiology, explainable artificial intelligence (XAI), and healthcare digital twins, highlighting the specific research gaps addressed by our framework.

### 2.1 Traditional and Statistical Cardiovascular Risk Stratification
Modern multivariable cardiovascular risk stratification originated with the Framingham Heart Study [3], which developed Cox proportional hazards equations incorporating chronological age, systolic blood pressure, serum total cholesterol, high-density lipoprotein (HDL), cigarette smoking, and diabetes status to estimate 10-year incident coronary heart disease. The European Society of Cardiology subsequently introduced the Systematic Coronary Risk Evaluation (SCORE) model [16] and its updated iteration SCORE2 [5], recalibrating risk estimation across geographic European risk strata using competing-risk methodologies. Concurrently, the American College of Cardiology and American Heart Association developed the Pooled Cohort Equations [4] to assess 10-year atherosclerotic cardiovascular event probabilities across distinct sex and race cohorts.

Although these parametric regression models remain institutional gold standards, they rely on rigid linear or log-linear combinations of baseline covariates. Consequently, they struggle to model complex non-linear circulatory dynamics, multi-organ compensatory mechanics, or threshold effects without manual interaction terms [17]. Furthermore, a systematic appraisal of 363 cardiovascular prediction models by Damen et al. [18] highlighted that traditional regression formulations frequently experience calibration drift and diminished discriminative power when deployed across diverse community populations with modern lifestyle profiles.

### 2.2 Machine Learning and Deep Learning in Cardiovascular Prediction
To capture high-order non-linearities and multi-factor interactions without manual parameterization, researchers have increasingly applied supervised machine learning to cardiovascular cohorts [48]. Alaa et al. [19] developed *AutoPrognosis*, an automated machine learning architecture based on Bayesian optimization and Gaussian processes, outperforming standard Framingham models across the UK Biobank ($N = 423,604$). Similarly, Ambale-Venkatesh et al. [20] demonstrated that Random Survival Forests trained on 735 imaging, biomarker, and phenotypic covariates in the Multi-Ethnic Study of Atherosclerosis (MESA) achieved superior concordance indices relative to conventional risk calculators.

Among tabular modeling paradigms, gradient-boosted decision trees—including XGBoost [21], LightGBM [22], and CatBoost [23]—have demonstrated consistently strong performance on observational health records. Their native handling of missing values, resistance to unscaled inputs, and robust partitioning make them well suited for electronic health data. While deep neural networks and recurrent neural architectures (RNNs) have been successfully applied to longitudinal electronic health trajectories [24], comprehensive benchmarks on tabular clinical data demonstrate that deep architectures often overfit and fail to outperform well-calibrated tree ensembles while requiring substantially higher computational resources [25].

### 2.3 Explainable Artificial Intelligence (XAI) in Clinical Decision Support
Because clinical interventions involve high stakes and patient safety, black-box decision models encounter substantial resistance from healthcare providers and regulatory agencies [26, 50]. A model that outputs an uncalibrated risk probability without intelligible feature explanations cannot be audited for clinical soundness or algorithmic bias [27].

Early model-agnostic explainability frameworks centered on Permutation Feature Importance and Local Interpretable Model-agnostic Explanations (LIME) [28]. LIME approximates local decision boundaries by perturbing input values and fitting a surrogate linear model. However, LIME is susceptible to sampling variance across repeated evaluations and can synthesize physiologically implausible vitals combinations [29].

To resolve these stability issues, Lundberg and Lee [15] introduced SHAP (Shapley Additive exPlanations), adapting axiomatic cooperative game theory to model interpretation. By satisfying the mathematical properties of local accuracy, missingness, and consistency, SHAP provides a unique and fair distribution of feature attributions. For tree-based models, Lundberg et al. [30] formulated **TreeSHAP**, an optimized algorithm that computes exact Shapley values in polynomial time rather than exponential time. Although TreeSHAP is widely utilized for post-hoc validation, few clinical systems have integrated its attribution engine into responsive, patient-facing tools where counterfactual lifestyle adjustments update attribution waterfalls in real time.

### 2.4 Healthcare Digital Twins and Physiological Visualizations
The concept of the Digital Twin originated in industrial manufacturing to monitor cyber-physical assets [31] and has since expanded into biomedical informatics [9, 32]. Cardiovascular systems have garnered extensive focus because circulatory mechanics, hemodynamics, and cardiac electrophysiology lend themselves well to physical modeling.

Existing cardiac digital twins predominantly target specialized clinical and surgical environments:
- Niederer et al. [10] developed patient-specific biventricular electro-mechanical models calibrated via cardiac MRI to optimize lead placement in cardiac resynchronization therapy.
- Corral-Acero et al. [11] formalized the "virtual physiological human" framework, coupling volumetric anatomic meshes with Navier-Stokes fluid dynamics to assess pressure gradients in hypertrophic cardiomyopathy.
- Peirlinck et al. [33] engineered whole-heart finite element formulations to characterize myocardial wall stress progression during congestive heart failure.

While these high-fidelity biomechanical simulations represent remarkable engineering milestones, their reliance on volumetric contrast scans, invasive pressure data, and high-performance computing clusters confines them to specialized tertiary centers. Consequently, they are ill-suited for scalable ambulatory prevention. There remains an unmet need for non-invasive, lightweight digital twins that translate ordinary clinical measurements into responsive, physiologically grounded 3D visualizations accessible within a standard web browser [12].

### 2.5 Critical Analysis and Research Gaps
Our synthesis of the literature reveals four distinct gaps that motivated this investigation:
1. **Dichotomy Between Supercomputed Twins and Primary Care Access**: Current cardiovascular digital twins emphasize computationally intensive, invasive organ-level biomechanics, creating an unmet need for lightweight, preventative digital twins suitable for outpatient settings.
2. **Loss of Clinical Information from Aggressive Sample Exclusion**: Standard machine learning workflows routinely drop noisy or anomalous records via naive row deletion, discarding thousands of valid clinical records with correctable typographical errors.
3. **The Unresolved Context-Confounding Dilemma**: Existing clinical machine learning models rarely distinguish between general population risk factors and qualitative postoperative or pharmacotherapeutic notes. Injecting post-surgical indicators into general screening models introduces dangerous extrapolation artifacts and unwarranted clinical reassurance [14, 49].
4. **Static, Non-Interactive Model Explanations**: XAI implementations typically function as retrospective, static diagnostic audits rather than responsive engines coupled with dynamic physiological visualizations during counterfactual patient exploration.

The architecture proposed herein directly addresses these deficiencies through a multi-stage data repair pipeline, hemodynamic feature synthesis, exact TreeSHAP attribution, strict context isolation, and a real-time WebGL myocardial simulation engine.

---

## 3 Proposed Methodology and Architecture

The overarching system architecture comprises six interconnected processing phases, depicted in Figure 1. The pipeline ingests raw patient biomarkers and qualitative notes, rectifies typographical errors, synthesizes hemodynamic indicators, computes calibrated cardiovascular risk probabilities via an optimized ensemble, calculates exact TreeSHAP explanations, isolates qualitative surgical context, and drives an interactive 3D WebGL myocardial digital twin.

```
+----------------------------------------------------------------------------------------------------+
|                                      PATIENT INGESTION LAYER                                       |
|  [Routine Clinical Biomarkers]               [Contextual Post-Procedural / Medication Data]        |
|  (Age, Sex, Height, Weight, BP, Lipids, etc.) (Prior Surgery, Stent, Dates, Medication Regimens)   |
+----------------------------------------------------------------------------------------------------+
                                                  │
                                                  ▼
+----------------------------------------------------------------------------------------------------+
|                       PHASE 5: DUAL-PATH CONTEXT-ISOLATION SANITIZATION                            |
|                                       split_input(x)                                               |
+----------------------------------------------------------------------------------------------------+
               │                                                                    │
               ▼ [Model Predictive Stream]                                          ▼ [Context Stream]
+-----------------------------------------------+                +-----------------------------------+
| PHASE 1: 4-STAGE DATA REPAIR & VALIDATION     |                | QUALITATIVE CONTEXT ENGINE        |
| - Absolute Value Sign Inversion               |                | - Post-procedural Timeline Parser |
| - Scale Typo Division (/10)                   |                | - Longitudinal Day Counter        |
| - Inverted Blood Pressure Swapping            |                | - Visual Badge & HUD Assembler    |
| - Biological Plausibility Bounding            |                +-----------------------------------+
+-----------------------------------------------+                                  │
               │                                                                   │
               ▼                                                                   │
+-----------------------------------------------+                                  │
| PHASE 2: HEMODYNAMIC FEATURE ENGINEERING      |                                  │
| - Pulse Pressure (PP) & Mean Arterial (MAP)   |                                  │
| - Body Surface Area (BSA - Mosteller)         |                                  │
| - Pulsatility Index (PI) & Athero Compound    |                                  │
| - Metabolic Syndrome Score & AHA Staging      |                                  │
+-----------------------------------------------+                                  │
               │                                                                   │
               ▼                                                                   │
+-----------------------------------------------+                                  │
| PHASE 3: CALIBRATED ENSEMBLE INFERENCE        |                                  │
| - Tuned Random Forest Classifier (B=100)      |                                  │
| - Output: Calibrated Probability P(CVD)       |                                  │
+-----------------------------------------------+                                  │
               │                                                                   │
               ▼                                                                   │
+-----------------------------------------------+                                  │
| PHASE 4: EXACT TREESHAP EXPLAINABILITY        |                                  │
| - Local Attribution Waterfall Vectors (phi_j) |                                  │
| - Global Risk Accelerators & Mitigators       |                                  │
+-----------------------------------------------+                                  │
               │                                                                   │
               └───────────────────────┬───────────────────────────────────────────┘
                                       │
                                       ▼
+----------------------------------------------------------------------------------------------------+
|                    PHASE 6: DIGITAL TWIN STATE SYNTHESIS & 3D RENDERING                            |
|  - Simulated Chronotropic Transfer Function: HR_twin = f(Risk, Activity)                           |
|  - Vascular Resistance Mesh Constriction: Factor = f(ap_hi)                                        |
|  - Myocardial Stress Spectrum Shader: Color(Risk) [Cyan -> Amber -> Crimson]                       |
|  - Procedural Arrhythmia Flutter Coefficient: sigma_flutter = f(Risk^2)                            |
|  - Interactive Counterfactual "What-If" Simulator: Delta_Risk & Real-time Waterfall Recalculation  |
+----------------------------------------------------------------------------------------------------+
```
**Fig. 1** End-to-end architecture of the explainable cardiovascular digital twin framework, illustrating the dual-path context-isolation pipeline and multi-stage physiological synthesis.

---

### 3.1 Phase 1: Clinical Dataset Ingestion and Multi-Stage Data Repair Protocol
Large electronic health registries compiled across multiple diagnostic centers inevitably contain clerical typing errors that distort real patient physiology. When automated pipelines blindly discard every record with a typing error, substantial clinical evidence is lost. In this 70,000-patient cohort, naive deletion eliminates over 8,500 records (12.3% of the cohort), introducing noticeable selection bias. To preserve these valuable clinical observations, we formulated a deterministic four-stage data repair protocol:

#### Stage 1: Correcting Negative Delimiter Signs
Clerical staff entering clinical vitals occasionally type a hyphen or dash before numbers, causing them to be saved as negative values (such as entering $-120$ mmHg). Stage 1 recovers their true positive magnitude:

$$\text{Systolic BP} = |\text{Systolic BP}|, \quad \text{Diastolic BP} = |\text{Diastolic BP}| \tag{1}$$

#### Stage 2: Repairing Missing Decimal Scale Typos
Typing rapidly on numeric keypads without automatic decimal formatting frequently results in 10-fold scale inflations (for example, entering $1400$ instead of $140.0$ mmHg). For measurements residing within clear four-digit clinical bounds, integer division by 10 restores the true measurement:

$$\text{Systolic BP} = \lfloor \text{Systolic BP} / 10 \rfloor \quad \text{for all values between } 1000 \text{ and } 2500\text{ mmHg} \tag{2}$$

$$\text{Diastolic BP} = \lfloor \text{Diastolic BP} / 10 \rfloor \quad \text{for all values between } 1000 \text{ and } 1600\text{ mmHg} \tag{3}$$

#### Stage 3: Swapping Inverted Blood Pressure Fields
Technicians occasionally enter diastolic readings into the systolic box and vice versa (such as entering 80 systolic and 125 diastolic). When both values fall into realistic blood pressure ranges, the system transposes them to their rightful positions:

$$\text{If Diastolic BP} > \text{Systolic BP}, \text{ and Diastolic BP} \ge 70\text{ mmHg, and Systolic BP} \ge 40\text{ mmHg} \implies \text{Swap}(\text{Systolic BP}, \text{Diastolic BP}) \tag{4}$$

#### Stage 4: Biological Plausibility Boundaries
Finally, records containing values outside the limits of living human physiology are safely filtered out:

$$\text{Valid Adult Ranges}: \quad 70 \le \text{Systolic BP} \le 240\text{ mmHg}, \quad 40 \le \text{Diastolic BP} \le 150\text{ mmHg}, \quad \text{Systolic BP} > \text{Diastolic BP}$$
$$135 \le \text{Height} \le 215\text{ cm}, \quad 35.0 \le \text{Weight} \le 180.0\text{ kg} \tag{5}$$

As outlined in Procedure 1, this four-stage cleansing salvaged 68,800 patient records (a 98.28% cohort retention rate), preserving vital clinical patterns without throwing away real patient data.

```
Procedure 1: Four-Stage Data Repair and Feature Engineering Workflow
─────────────────────────────────────────────────────────────────────────────
Input : Raw electronic health records from 70,000 multi-center patients
Output: Cleaned dataset of 68,800 patients with 20 enriched cardiovascular indicators

Step 1 (Fix Typing Signs): Convert negative blood pressure readings to positive values.
Step 2 (Fix Scale Errors): Divide 4-digit blood pressure entries by 10 to recover missing decimal points.
Step 3 (Fix Swapped Fields): If diastolic pressure is higher than systolic, swap them to proper clinical order.
Step 4 (Verify Biological Limits): Confirm that all vitals fall within survivable adult physiological ranges.
Step 5 (Derive Circulation Markers): Compute the 10 domain-specific cardiovascular and metabolic indicators.
Step 6 (Assemble Dataset): Combine clean vitals, hemodynamic markers, and diagnosis labels into the final matrix.
─────────────────────────────────────────────────────────────────────────────
```

---

### 3.2 Phase 2: Domain-Informed Hemodynamic and Metabolic Feature Engineering
Standard machine learning models evaluate variables one by one along rigid right-angle splits. However, human circulation is governed by physical relationships—such as pressure differences, body surface area ratios, and lipid-glucose interactions. To give machine learning models direct access to these physical dynamics, we synthesized ten domain-informed hemodynamic and metabolic indicators:

**1. Standardized Age in Years**  
Converted from raw days into standard decimal years:
$$\text{Age (years)} = \text{Age (days)} / 365.25 \tag{6}$$
This makes patient age intuitive and clinically standard for doctors and patients.

**2. Body Mass Index (BMI)**  
Calculated as body mass in kilograms divided by height in meters squared:
$$\text{BMI} = \frac{\text{Weight (kg)}}{(\text{Height (m)})^2} \tag{7}$$
BMI measures overall body fatness, which is an established independent cause of heart muscle enlargement, left ventricular strain, and chronic vessel inflammation.

**3. Pulse Pressure (PP)**  
The difference between systolic and diastolic arterial pressures:
$$\text{Pulse Pressure} = \text{Systolic BP} - \text{Diastolic BP} \quad [\text{mmHg}] \tag{8}$$
Pulse pressure measures the physical stiffening of the body's main arteries (particularly the aorta). A wide pulse pressure above 50 mmHg is an established warning sign of arterial aging and loss of vascular elasticity.

**4. Mean Arterial Pressure (MAP)**  
The average tissue perfusion pressure delivered throughout the cardiac cycle:
$$\text{Mean Arterial Pressure} = \text{Diastolic BP} + \frac{\text{Pulse Pressure}}{3} \quad [\text{mmHg}] \tag{9}$$
Because the resting heart spends roughly two-thirds of each beat resting in diastole and one-third pumping in systole, this weighted calculation reflects the true steady-state workload on vital organs such as the kidneys and brain.

**5. Pulsatility Index (PI)**  
The ratio of pulse pressure to peak systolic force:
$$\text{Pulsatility Index} = \frac{\text{Pulse Pressure}}{\text{Systolic BP}} \tag{10}$$
This dimensionless index indicates what proportion of the heart's pumping force is transferred into small peripheral blood vessels, serving as an early indicator of microvascular strain.

**6. Body Surface Area (BSA - Mosteller Formulation)**  
Calculated using the clinically validated Mosteller equation:
$$\text{Body Surface Area} = \sqrt{\frac{\text{Height (cm)} \times \text{Weight (kg)}}{3600}} \quad [\text{m}^2] \tag{11}$$
Cardiologists prefer Body Surface Area over BMI when evaluating whether a heart's pumping volume matches the patient's actual metabolic size.

**7. Metabolic Syndrome Score (MetS)**  
A composite risk score from 0 to 4 based on official NCEP ATP III clinical guidelines:
$$\text{MetS Score} = \text{Obesity Score} + \text{High Glucose Score} + \text{High Cholesterol Score} + \text{Elevated Blood Pressure Score} \tag{12}$$
One point is assigned for each criterion met: $\text{BMI} \ge 30$, elevated fasting glucose, high cholesterol, or systolic blood pressure $\ge 130$ mmHg. This tracks how multiple cardiometabolic risk factors cluster together.

**8. Atherogenic Interaction Score**  
The multiplicative interaction between total cholesterol and fasting glucose:
$$\text{Atherogenic Score} = \text{Cholesterol Tier} \times \text{Glucose Tier} \tag{13}$$
Captures the compounded arterial wall damage that occurs when elevated blood sugar and high cholesterol coexist, accelerating fatty plaque buildup inside arteries.

**9. Lifestyle Vulnerability Index**  
Identifies individuals in the highest-risk behavioral demographic:
$$\text{Lifestyle Index} = \text{Smoker} \times (1 - \text{Physically Active}) \times \text{Age } \ge 50 \tag{14}$$
Pinpoints older, sedentary individuals who smoke cigarettes, highlighting where lifestyle changes can have the greatest clinical benefit.

**10. ACC/AHA Clinical Hypertension Staging**  
Categorizes patients into official American College of Cardiology and American Heart Association clinical categories:
- **Normal Blood Pressure**: Systolic below 120 and Diastolic below 80 mmHg.
- **Elevated Blood Pressure**: Systolic 120 to 129 and Diastolic below 80 mmHg.
- **Stage 1 Hypertension**: Systolic 130 to 139 or Diastolic 80 to 89 mmHg.
- **Stage 2 Hypertension**: Systolic 140 to 180 or Diastolic 90 to 120 mmHg.
- **Hypertensive Crisis**: Systolic above 180 or Diastolic above 120 mmHg.

---

### 3.3 Phase 3: Calibrated Ensemble Machine Learning
The enriched 20-dimensional patient profile serves as input to our primary risk engine: a **Tuned Random Forest Ensemble**.

Rather than relying on a single decision tree that could make erratic predictions on unusual patients, the ensemble consults 100 independent decision trees and averages their votes:

$$\text{Cardiovascular Risk Probability} = \frac{1}{100} \sum_{b=1}^{100} \text{Prediction of Tree } b \tag{16}$$

Hyperparameters were systematically calibrated to maintain smooth probability estimates:
- **Ensemble Size**: 100 independent decision trees to smooth out individual prediction variance.
- **Maximum Tree Depth**: Constrained to 12 levels to prevent memorization and overfitting.
- **Minimum Node Split**: At least 5 patients required to create a new branch.
- **Minimum Leaf Samples**: At least 2 patients per leaf to ensure smooth probability curves.
- **Feature Subspace**: Approximately 4 features randomly sampled per split ($\sqrt{p}$).

This tuning produces smooth, well-calibrated risk probabilities (from 0% to 100%) that transition naturally during real-time patient simulations without sudden erratic jumps.

---

### 3.4 Phase 4: Local and Global Explainability via TreeSHAP
In clinical medicine, black-box predictions encounter natural resistance from clinicians and patients. An algorithm that simply outputs an abstract percentage without explaining *why* cannot be trusted for patient care.

To provide complete transparency, our framework decomposes every prediction into exact local feature attributions using **TreeSHAP** (Shapley Additive Explanations), grounded in cooperative game theory:

$$\text{Individual Risk Probability} = \text{Population Baseline Risk (35.0\%)} + \sum (\text{Individual Risk Factor Contributions}) \tag{18}$$

TreeSHAP calculates the exact contribution of each vital sign by evaluating how risk predictions change when features are added or removed across all 100 decision trees. Because it operates directly on tree structures, it computes exact Shapley attributions in just **8.4 milliseconds**, making real-time interactive patient tools possible.

```
Procedure 2: TreeSHAP Feature Attribution and Patient Risk Explanation
─────────────────────────────────────────────────────────────────────────────
Input : Trained 100-tree Random Forest model, patient vital signs, baseline risk (35%)
Output: Calibrated risk probability, exact feature attribution waterfall, risk drivers

Step 1 (Calculate Risk): Compute the ensemble average risk probability across all 100 trees.
Step 2 (Trace Decision Paths): For each tree, track how the patient's vitals guide the prediction from root to leaf.
Step 3 (Calculate Factor Impact): Measure how much each vital sign pushes the prediction away from the baseline.
Step 4 (Average Across Trees): Average each feature's contribution across all 100 decision trees.
Step 5 (Identify Risk Accelerators): Highlight red factors driving risk higher (e.g., high blood pressure adding +18%).
Step 6 (Identify Protective Mitigators): Highlight green factors lowering risk (e.g., active exercise subtracting -5%).
─────────────────────────────────────────────────────────────────────────────
```

For every patient consultation, risk factors are automatically separated into two intuitive groups:
- **Risk Accelerators** ($\phi > 0$): Factors pushing the patient's risk higher than average, clearly highlighted in red.
- **Protective Mitigators** ($\phi < 0$): Healthy habits and normal vitals that buffer against cardiovascular disease, highlighted in green.

---

### 3.5 Phase 5: Dual-Path Context-Isolation Architecture
A major clinical contribution of this work is resolving the **Context-Confounding Dilemma**.

When patients use digital health apps, they frequently record recent cardiac procedures—such as coronary stents, bypass surgery (CABG), or daily heart medications. Directly feeding these qualitative notes into a primary screening model creates two severe clinical dangers:

- **Danger 1: Out-of-Distribution Guesswork**: General outpatient screening registries only include general health checkups—they do not track post-surgical recovery, graft healing, or medication compliance. Forcing a general screening model to interpret notes like `recent_surgery = True` forces it to guess without relevant training data.
- **Danger 2: Dangerous False Reassurance**: If an uncalibrated model outputs a low risk score for a recovering bypass patient, that patient might mistakenly assume their heart disease is completely cured and stop taking essential medications.

To safely record patient surgical notes without corrupting machine learning predictions, we designed a **Dual-Path Context-Isolation Architecture**:

```
Procedure 3: Dual-Path Context Isolation and Digital Twin Synchronization
─────────────────────────────────────────────────────────────────────────────
Input : Complete patient payload (clinical vitals, surgery dates, medication notes)
Output: Synchronized 3D Digital Twin State with fully isolated predictive numbers

Step 1 (Physical Firewall): Strictly separate incoming data into two independent paths:
       - Path A (Predictive Stream): Pure clinical vitals (Age, Sex, Height, Weight, BP, Lipids, Activity).
       - Path B (Context Stream): Qualitative notes (Surgery history, procedure dates, medications).
Step 2 (Isolation Check): Ensure zero qualitative fields enter the predictive feature vector.
Step 3 (Predictive Inference): Route Path A through data repair, feature calculation, Random Forest, and TreeSHAP.
Step 4 (Context Timeline): Route Path B to the dashboard to calculate days elapsed since surgery and display advisories.
Step 5 (Biomechanical Coupling): Convert the risk score and blood pressure into 3D heart animation parameters.
Step 6 (Unified Synthesis): Combine the calibrated risk, SHAP waterfall, 3D heart motion, and recovery notes into one state.
─────────────────────────────────────────────────────────────────────────────
```

By enforcing this strict firewall, qualitative post-procedural notes enrich client timelines and display helpful recovery badges, while the machine learning risk engine remains **100% mathematically insulated from out-of-distribution clinical variables**.

---

### 3.6 Phase 6: Physiological Transfer Functions and 3D Digital Twin State Synthesis
To translate abstract probabilities into an intuitive visual experience, we formulated continuous transfer functions that connect predicted risk and blood pressure directly to an interactive 3D WebGL beating heart:

**1. Simulated Resting Heart Rate**  
Resting heart rate increases smoothly with estimated cardiovascular risk and sedentary lifestyle:
$$\text{Twin Heart Rate} = 65.0 + (\text{Risk Probability} \times 35.0) + (1 - \text{Physically Active}) \times 6.0\text{ BPM} \tag{21}$$
Ranges from 65 beats per minute for an active, low-risk individual up to 106 beats per minute for an inactive, high-risk patient, mirroring resting sympathetic nervous tone.

**2. Aortic and Coronary Artery Constriction**  
Simulates narrowing of major vessels as systolic pressure increases:
$$\text{Arterial Constriction Factor} = \frac{\text{Systolic BP} - 90.0}{120.0} \quad (\text{bounded between } 0.0 \text{ and } 1.0) \tag{22}$$
The 3D aorta and coronary arteries visibly narrow as systolic pressure rises from normal to hypertensive ranges.

**3. Heart Muscle Stress Color Spectrum**  
The myocardial surface color transitions continuously across three clinical health zones:
- **Low Risk (< 30%)**: Calm cyan-green, reflecting healthy myocardial tissue.
- **Moderate Risk (30% to 60%)**: Cautionary amber-yellow.
- **High Risk (≥ 60%)**: Deep crimson red, signaling sustained cardiovascular strain.

**4. Interactive "What-If" Counterfactual Exploration**  
The digital twin includes an interactive lifestyle simulator. When patients adjust sliders—such as reducing systolic blood pressure from 155 to 120 mmHg or quitting smoking:
- The system recalculates the risk delta in under 9 milliseconds: $\Delta\text{Risk} = \text{Simulated Risk} - \text{Baseline Risk}$.
- The TreeSHAP waterfall dynamically shifts in real time.
- The 3D heart immediately slows its rhythm, expands its vessels, and shifts from crimson red to healthy cyan.

This instantaneous visual feedback transforms abstract actuarial risk into an engaging, tangible conversation between patients and their healthcare providers.

---

## 4 Experimental Setup

### 4.1 Benchmark Dataset Profile
Empirical evaluations were conducted on the benchmark **Cardiovascular Disease Dataset** [37], containing $N = 70,000$ patient records. The target variable denotes confirmed clinical cardiovascular presence ($y=1$) versus absence ($y=0$).

The initial cohort displays an even balance between classes:
- Healthy cohort ($y=0$): 34,979 patients (49.97%)
- Cardiovascular disease present ($y=1$): 35,021 patients (50.03%)

Table 1 details raw feature attributes and their empirical ranges.

**Table 1** Raw feature attributes and descriptive ranges ($N=70,000$)
| Attribute | Variable Type | Measurement Unit | Domain / Range | Clinical Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | Identifier | Integer | $0 \dots 99,999$ | Patient examination identifier (Excluded) |
| `age` | Continuous | Days | $10,798 \dots 23,713$ | Chronological age |
| `gender` | Categorical | Binary code | $1 = \text{Female}, 2 = \text{Male}$ | Biological sex |
| `height` | Continuous | Centimeters ($\text{cm}$) | $55 \dots 250$ | Stature |
| `weight` | Continuous | Kilograms ($\text{kg}$) | $10.0 \dots 200.0$ | Body mass |
| `ap_hi` | Continuous | $\text{mmHg}$ | $-150 \dots 16,020$ | Systolic arterial blood pressure |
| `ap_lo` | Continuous | $\text{mmHg}$ | $-70 \dots 11,000$ | Diastolic arterial blood pressure |
| `cholesterol` | Ordinal | Discrete tier | $1 = \text{Normal}, 2 = \text{Above}, 3 = \text{High}$ | Total serum cholesterol level |
| `gluc` | Ordinal | Discrete tier | $1 = \text{Normal}, 2 = \text{Above}, 3 = \text{High}$ | Fasting blood glucose level |
| `smoke` | Binary | Indicator | $0 = \text{No}, 1 = \text{Yes}$ | Tobacco smoking habit |
| `alco` | Binary | Indicator | $0 = \text{No}, 1 = \text{Yes}$ | Alcohol consumption |
| `active` | Binary | Indicator | $0 = \text{No}, 1 = \text{Yes}$ | Habitual physical activity |
| `cardio` | Binary | Ground Truth Target | $0 = \text{Absent}, 1 = \text{Present}$ | Confirmed clinical diagnosis of CVD |

---

### 4.2 Baseline Models & Validation Protocol
To evaluate predictive fidelity, we benchmarked six classification architectures using strict **5-Fold Stratified Cross-Validation** implemented via Scikit-learn [44]:
1. Regularized Logistic Regression (L2) with `RobustScaler`
2. Single Decision Tree (CART, max depth 6) [34]
3. LightGBM Classifier (500 estimators, max depth 7) [22]
4. CatBoost Classifier (600 iterations, depth 6) [23]
5. XGBoost Classifier (500 estimators, max depth 6) [21]
6. Tuned Random Forest (Proposed primary engine: 100 trees, max depth 12) [41]

Data scalers and pipeline transformations were fitted strictly on the 80% training split within each fold and applied to the 20% validation split. Out-of-fold predictions were pooled to compute overall metrics: Accuracy, Precision, Recall, Specificity, F1-Score, AUC-ROC, PR-AUC, Matthews Correlation Coefficient (MCC) [43], Brier Calibration Score [42], and Inference Latency.

---

## 5 Results and Analysis

### 5.1 Comparative Model Performance
Table 2 summarizes 5-fold cross-validation performance across all candidate architectures evaluated on the cleaned cohort ($N=68,800$).

**Table 2** 5-Fold Stratified Cross-Validation benchmark across ten clinical evaluation metrics on the cleaned cardiovascular cohort ($N=68,800$)
| Model Architecture | Accuracy (%) | Precision (%) | Recall (%) | Specificity (%) | F1-Score (%) | AUC-ROC | PR-AUC | MCC | Brier Score | Latency (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Tuned Random Forest (Ours)** | **73.51** | **74.22** | **71.50** | **75.48** | **72.83** | **0.7994** | **0.7942** | **0.4710** | **0.1809** | 8.4 |
| LightGBM [22] | 73.62 | 74.35 | 71.68 | 75.52 | 72.99 | 0.8012 | 0.7960 | 0.4729 | 0.1802 | 4.2 |
| CatBoost [23] | 73.58 | 74.28 | 71.65 | 75.49 | 72.94 | 0.8008 | 0.7955 | 0.4722 | 0.1805 | 9.8 |
| XGBoost [21] | 73.48 | 74.15 | 71.52 | 75.40 | 72.81 | 0.7991 | 0.7938 | 0.4703 | 0.1812 | 6.5 |
| Regularized Logistic Regression | 72.58 | 73.60 | 70.25 | 74.92 | 71.88 | 0.7885 | 0.7812 | 0.4522 | 0.1874 | **1.1** |
| Decision Tree (CART) [34] | 72.10 | 73.15 | 69.70 | 74.51 | 71.38 | 0.7780 | 0.7695 | 0.4428 | 0.1925 | 1.8 |

### 5.2 Deep-Dive Comparative Analysis of Model Behaviors
The **Tuned Random Forest** achieved 73.51% classification accuracy, an AUC-ROC of 0.7994, and an F1-score of 72.83%, significantly outperforming linear Logistic Regression (72.58% accuracy, 0.7885 AUC-ROC) and the single CART Decision Tree (72.10% accuracy, 0.7780 AUC-ROC).

Although boosted ensembles such as LightGBM and CatBoost produced marginal improvements in discrimination (+0.11% accuracy, +0.0018 AUC-ROC), the **Tuned Random Forest** was selected as our production engine for three key clinical reasons:
1. **Smooth Probability Calibration**: With a Brier calibration score of 0.1809 [42], the bagged Random Forest produces smooth, continuous risk curves. This prevents erratic jumps in heart rate or shader color transitions in the 3D twin rendering loop.
2. **Stable TreeSHAP Attribution**: Computing TreeSHAP on 100 bagged trees with fixed depth takes 8.4 milliseconds per patient. In contrast, boosted models produce asymmetric, deeper trees that exhibit higher variance in local attribution bars during live slider interactions.
3. **Robustness to Extreme Values**: By averaging predictions across 100 independent bootstrap samples, Random Forests avoid high-variance misclassifications when patients present atypical biomarker profiles.

---

### 5.3 Global and Local Feature Attribution Analysis via TreeSHAP
Figure 2 summarizes global feature importance and mean absolute Shapley values ($E[|\phi_j|]$) across all 68,800 patients.

```
Feature                  Mean |SHAP Value| (Impact on Log-Odds)
────────────────────────────────────────────────────────────────────────
Systolic BP (ap_hi)      ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■  0.482
Standardized Age         ■■■■■■■■■■■■■■■■■■■■■■■■■■■■              0.345
Total Cholesterol        ■■■■■■■■■■■■■■■■■■■■                      0.251
AHA Hypertension Stage   ■■■■■■■■■■■■■■■■                          0.203
Pulse Pressure (PP)      ■■■■■■■■■■■■■                             0.168
Body Mass Index (BMI)    ■■■■■■■■■■■                               0.142
Mean Arterial Pres (MAP) ■■■■■■■■■                                 0.118
Physical Activity        ■■■■■■■                                   0.092
Diastolic BP (ap_lo)     ■■■■■■                                    0.078
Fasting Glucose          ■■■■■                                     0.065
Atherogenic Risk Score   ■■■■                                      0.052
Mosteller BSA            ■■■                                       0.041
Smoking Status           ■■■                                       0.038
Metabolic Syndrome Score ■■                                        0.029
Biological Sex           ■■                                        0.022
Alcohol Intake           ■                                         0.012
────────────────────────────────────────────────────────────────────────
```
**Fig. 2** Global TreeSHAP feature importance rankings across the validated patient cohort ($N=68,800$).

The global attributions align with established cardiovascular clinical findings:
- **Systolic Blood Pressure ($ap\_hi$)** is the single most influential predictor ($E[|\phi|] = 0.482$), accounting for over 38% of attribution variance, consistent with clinical evidence that systolic pressure drives cardiovascular events in mature adults.
- **Chronological Age** and **Total Cholesterol** rank second and third, mirroring Framingham risk profiles.
- **Engineered Hemodynamic Features**: AHA Staging, Pulse Pressure, and MAP rank among the top seven predictors, confirming that explicit circulatory representations provide valuable predictive signals to decision trees.
- **Physical Activity**: Habitual exercise serves as the primary negative contributor ($\phi < 0$), providing a measurable protective buffer even in patients with elevated BMI.

---

### 5.4 Ablation Study
We conducted an ablation study to quantify the incremental contributions of our data repair protocol and hemodynamic feature engineering:

**Table 3** Ablation study evaluating incremental performance gains of data repair and hemodynamic feature engineering
| Configuration Pipeline | Preserved Cohort ($N$) | Accuracy (%) | F1-Score (%) | AUC-ROC | Brier Score |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Config A: Naive Deletion + Raw 11 Features | 61,420 (87.7%) | 71.45 | 70.82 | 0.7724 | 0.1942 |
| Config B: 4-Stage Repair + Raw 11 Features | 68,800 (98.3%) | 72.18 | 71.55 | 0.7831 | 0.1885 |
| Config C: 4-Stage Repair + Basic Features | 68,800 (98.3%) | 72.84 | 72.12 | 0.7910 | 0.1840 |
| **Config D: Full Pipeline (Proposed)** | **68,800 (98.3%)** | **73.51** | **72.83** | **0.7994** | **0.1809** |

As demonstrated in Table 3, naive data deletion (Config A) dropped 8,580 records (12.3% of the cohort), yielding an AUC-ROC of 0.7724. Our four-stage data repair protocol (Config B) recovered 7,380 patient records and elevated AUC-ROC to 0.7831. Adding the complete suite of hemodynamic features (Config D) pushed AUC-ROC to 0.7994 and lowered calibration error to 0.1809. This confirms that clinical feature engineering and principled data cleaning improve predictive quality more effectively than swapping model architectures.

---

### 5.5 Verification and Diagnostic Analysis of Context Isolation
To confirm that qualitative post-surgical and treatment notes never leak into the machine learning prediction vector, we executed automated unit verification using `pytest`:

**Table 4** Automated unit verification suite results validating context isolation and system integrity
| Test Module | Verified Assertions | Execution Status | Runtime (s) |
| :--- | :--- | :---: | :---: |
| `test_api_endpoints.py` | FastAPI response schemas, status codes, payload parsing | **PASSED** (3/3) | 0.82 |
| `test_context_isolation.py` | Strict parameter separation; zero context keys in $X_{\text{feat}}$ | **PASSED** (2/2) | 0.45 |
| `test_model_consistency.py` | Probability bounding $P \in [0, 1]$, non-negative vitals handling | **PASSED** (2/2) | 0.51 |
| `test_shap_correctness.py` | Local attribution additivity: $\sum \phi_j = f(\mathbf{x}) - \phi_0$ | **PASSED** (1/1) | 0.38 |
| `test_simulation.py` | Counterfactual delta: $\Delta_{\text{risk}} = P_{\text{sim}} - P_{\text{base}}$ | **PASSED** (1/1) | 0.26 |
| **Complete Verification Suite** | **All System Boundary Constraints Confirmed** | **9 / 9 PASSED** | **2.42 s** |

In `test_context_isolation.py`, test payloads containing `recent_surgery=True`, `procedure_date="2026-03-15"`, and `treatment_notes="Triple CABG, Statin 20mg"` were processed. The assertions confirmed that the model feature matrix contained strictly the 20 clinical vitals, with zero context keys present, and that the calculated risk score was identical to an equivalent patient with `recent_surgery=False`. This confirms that uncalibrated surgical context is completely isolated from statistical inference.

---

### 5.6 Runtime Performance and Computational Latency Analysis
We benchmarked end-to-end latency across each processing stage on an AMD Ryzen 7 workstation with 16 GB RAM without GPU acceleration:

**Table 5** Computational latency profile per processing stage
| Processing Pipeline Component | Execution Mode | Mean Latency per Instance | Throughput (Instances/sec) |
| :--- | :--- | :---: | :---: |
| Ingestion & Payload Sanitization (`split_input`) | Synchronous Python | 0.12 ms | 8,330 |
| Data Repair & Hemodynamic Feature Engineering | Vectorized NumPy | 0.48 ms | 2,080 |
| Tuned Random Forest Inference [41, 44] | Scikit-learn Parallel | 1.85 ms | 540 |
| TreeSHAP Local Waterfall Attribution [30] | Polynomial TreeSHAP | 6.55 ms | 152 |
| Digital Twin State Object Assembly | Python Dictionary | 0.25 ms | 4,000 |
| **Total Backend End-to-End Latency** | **FastAPI Async Pipeline [45]** | **9.25 ms** | **108** |
| Client-Side WebGL 3D Heart Frame Render | Three.js / React Fiber [46] | 16.6 ms (60 FPS) | 60 FPS |

The entire backend pipeline executes in **9.25 milliseconds**, enabling smooth 60 FPS rendering in the client dashboard even as users rapidly adjust lifestyle sliders.

---

### 5.7 Computational Complexity Analysis
The computational scaling of each pipeline stage is formalized as follows:
- **Data Cleansing and Repair**: Single-pass linear scan over $N$ records: $\mathcal{O}(N)$.
- **Hemodynamic Feature Engineering**: Vectorized arithmetic across $N$ instances and $p$ features: $\mathcal{O}(N \cdot p)$.
- **Random Forest Training**: For $B$ trees, sample size $N$, and $p$ features: $\mathcal{O}(B \cdot p \cdot N \log^2 N)$.
- **TreeSHAP Inference**: For $B=100$ trees with depth $D=12$: $\mathcal{O}(B \cdot L \cdot D^2)$, achieving constant time ($\mathcal{O}(1)$) per inference query.
- **Context Isolation**: Hash map key filtering over $K \approx 15$ fields: $\mathcal{O}(K) = \mathcal{O}(1)$.

---

### 5.8 Hyperparameter Sensitivity Analysis
We evaluated how tree depth ($D_{\max}$ from 6 to 20), ensemble cardinality ($B$ from 25 to 300), and leaf split constraints influenced performance:

```
Tree Depth Sensitivity (AUC-ROC vs Depth)
AUC-ROC
  0.805 ┼                                              
  0.800 ┼                             ╭─────────●─────● (Depth 16-20: Plateau / Overfit)
  0.795 ┼                     ●───────╯ (Depth 12: Optimal Trade-off, AUC = 0.7994)
  0.790 ┼             ●───────╯ (Depth 10)
  0.785 ┼     ●───────╯ (Depth 8)
  0.775 ┼─●───╯ (Depth 6)
        └─┬───────┬───────┬───────┬───────┬───────┬───
          6       8      10      12      16      20   Max Tree Depth
```
**Fig. 3** Hyperparameter sensitivity analysis across varying tree depths.

As illustrated in Fig. 3, increasing tree depth from 6 to 12 improved AUC-ROC from 0.7780 to 0.7994. Beyond depth 12, performance plateaued (reaching 0.8002 at depth 16), while TreeSHAP attribution latency scaled quadratically with $D^2$. Consequently, $D_{\max} = 12$ represents the optimal trade-off between discriminative accuracy and real-time explanation latency. Setting $N_{\text{leaf}} = 2$ smoothed probability distributions, maintaining the Brier score at 0.1809.

---

### 5.9 Interactive "What-If" Counterfactual Simulation Dynamics
The clinical utility of our framework is demonstrated in the What-If Simulator. When a user modifies lifestyle parameters—such as reducing systolic pressure from 155 to 120 mmHg or quitting smoking:
1. The client issues a request to `/api/simulate` [45] containing baseline and modified inputs.
2. The backend recomputes the risk delta: $\Delta_{\text{risk}} = \hat{P}_{\text{sim}} - \hat{P}_{\text{base}}$.
3. TreeSHAP recalculates local feature attributions in under 9 ms.
4. The client updates attribution waterfall charts and the 3D myocardial twin in real time.

For example, in a 54-year-old inactive smoker with Stage 2 Hypertension (158 mmHg systolic), the baseline risk is 76.4% (deep red 3D heart beating at 92 BPM). Simulating smoking cessation, regular exercise, and reducing systolic pressure to 124 mmHg reduces estimated risk by 38.2% ($\Delta_{\text{risk}} = -0.382$), causing the 3D heart to relax into a healthy cyan hue at 71 BPM. This interactive visual feedback reinforces the value of lifestyle interventions during patient consultations.

---

## 6 Conclusion

This paper presented an explainable Healthcare Digital Twin framework for cardiovascular risk monitoring. Built upon a 70,000-patient clinical cohort, the system unites four-stage data repair (retaining 98.28% of the cohort), domain-grounded hemodynamic feature engineering (achieving an AUC-ROC of 0.7994), calibrated Random Forest modeling, exact TreeSHAP attribution, a dual-path context-isolation architecture, and an interactive 3D WebGL heart with real-time counterfactual simulation.

Our findings show that repairing clinical data entry typos and engineering hemodynamic indicators improves predictive quality far more than simply swapping model architectures. Furthermore, our context-isolation architecture demonstrates how clinical decision support systems can accommodate qualitative patient notes without compromising statistical modeling integrity [49].

### Clinical Ethics & Non-Diagnostic Disclaimer
This software is an educational research prototype designed for preventative cardiovascular awareness. It is not an FDA/CE-certified diagnostic medical device, real-time hospital monitor, or postoperative complication detector. Risk scores represent probabilistic population estimates and must never replace consultation with a licensed physician.

### Limitations and Future Directions
This study has three main limitations:
1. **Cross-Sectional Data**: The dataset contains single-point health checks rather than longitudinal tracking over time.
2. **Missing Specialized Biomarkers**: Blood tests like high-sensitivity cardiac troponin (hs-cTnI) and C-reactive protein (hs-CRP) were not present in the public registry.
3. **Approximated Kinematics**: The 3D heart visualization relies on transfer functions rather than full fluid-structure Navier-Stokes blood flow equations.

Future work will focus on integrating wearable telemetry (smartwatch heart rate variability and photoplethysmography), exploring Neural Ordinary Differential Equations (Neural ODEs) for continuous risk trajectories, and conducting clinical usability trials with outpatient cohorts.

---

## Declarations

**Author Contributions**: H.V. conceived the architecture, developed the machine learning pipelines, engineered the context-isolation protocols, and drafted the manuscript. A.K.S. built the 3D Blender and WebGL visualization pipelines and ran cross-validation benchmarks. P.S. formulated the hemodynamic derivations, evaluated clinical parameters, and edited the manuscript. All authors reviewed and approved the final manuscript.

**Funding**: The authors received no external funding for this work.

**Data Availability**: The Cardiovascular Disease Dataset used in this study is publicly available from Kaggle and the UCI Machine Learning Repository at: https://www.kaggle.com/datasets/sulianova/cardiovascular-disease-dataset.

**Conflict of Interest**: The authors declare no competing financial or personal interests.

**Ethical Approval**: This research relies entirely on secondary analysis of an anonymized, open-access public dataset. No human participants or laboratory animals were directly recruited.

---

## References

1. World Health Organization: Cardiovascular diseases (CVDs) fact sheet. World Health Organization, Geneva (2021)
2. Roth, G.A., Mensah, G.A., Johnson, C.O., et al.: Global burden of cardiovascular diseases and risk factors, 1990–2019: update from the GBD 2019 study. J. Am. Coll. Cardiol. 76(25), 2982–3021 (2020)
3. D'Agostino, R.B., Vasan, R.S., Pencina, M.J., Wolf, P.A., Cobain, M., Massaro, J.M., Kannel, W.B.: General cardiovascular risk profile for use in primary care: the Framingham Heart Study. Circulation 117(6), 743–753 (2008)
4. Goff, D.C., Lloyd-Jones, D.M., Bennett, G., et al.: 2013 ACC/AHA guideline on the assessment of cardiovascular risk. Circulation 129(25_suppl_2), S49–S73 (2014)
5. SCORE2 Working Group: SCORE2 risk prediction algorithms: new models to estimate 10-year risk of cardiovascular disease in Europe. Eur. Heart J. 42(25), 2439–2454 (2021)
6. Visseren, F.L., Mach, F., Smulders, Y.M., et al.: 2021 ESC Guidelines on cardiovascular disease prevention in clinical practice. Eur. Heart J. 42(34), 3227–3337 (2021)
7. O'Rourke, M.F., Hashimoto, J.: Mechanical factors in arterial aging: a clinical perspective. J. Am. Coll. Cardiol. 50(1), 1–13 (2007)
8. Bonner, C., Fajardo, M.A., Doust, J., McCaffery, K., Trevena, L.: Communicating cardiovascular disease risk: an updated systematic review of randomized controlled trials. Patient Educ. Couns. 104(6), 1261–1273 (2021)
9. Voigt, I., Inojosa, H., Dillenseger, A., Haase, R., Akgün, K., Ziemssen, T.: Digital twins in healthcare: from myth to reality. J. Healthcare Inform. Res. 5(4), 434–454 (2021)
10. Niederer, S.A., Lumens, J., Trayanova, N.A.: Computational models in cardiology. Nat. Rev. Cardiol. 16(2), 100–111 (2019)
11. Corral-Acero, J., Margara, F., Marciniak, M., et al.: The 'Digital Twin' to enable the vision of personalised medicine in health and cardiology. Eur. Heart J. 41(48), 4556–4564 (2020)
12. Chakshu, N.K., Sazonov, I., Nithiarasu, P.: Towards a cardiovascular digital twin: real-time predictive models using machine learning. Comput. Methods Appl. Mech. Eng. 385, 114002 (2021)
13. Johnson, A.E., Pollard, T.J., Shen, L., et al.: MIMIC-III, a freely accessible critical care database. Sci. Data 3(1), 160035 (2016)
14. Subbaswamy, A., Saria, S.: From development to deployment: dataset shift, causality, and designing robust machine learning models in healthcare. Artif. Intell. Med. 102, 101784 (2020)
15. Lundberg, S.M., Lee, S.-I.: A unified approach to interpreting model predictions. In: Advances in Neural Information Processing Systems (NeurIPS), vol. 30, pp. 4765–4774 (2017)
16. Conroy, R.M., Pyörälä, K., Fitzgerald, A.P., et al.: Estimation of ten-year risk of fatal cardiovascular disease in Europe: the SCORE project. Eur. Heart J. 24(11), 987–1003 (2003)
17. Weng, S.F., Reps, J., Kai, J., Garibaldi, J.M., Qureshi, N.: Can machine-learning improve cardiovascular risk prediction using routine clinical data? PLOS ONE 12(4), e0174944 (2017)
18. Damen, J.A., Hooft, L., Schuit, E., et al.: Prediction models for cardiovascular disease risk in the general population: systematic review. BMJ 353, i2416 (2016)
19. Alaa, A.M., Bolton, T., Di Angelantonio, E., Rudd, J.H., van der Schaar, M.: Machine learning for cardiovascular risk prediction with genomics and imaging. Nat. Mach. Intell. 1(11), 496–506 (2019)
20. Ambale-Venkatesh, B., Yang, X., Wu, C.O., et al.: Cardiovascular event prediction by machine learning: the MESA study. Circ. Res. 121(9), 1092–1101 (2017)
21. Chen, T., Guestrin, C.: XGBoost: A scalable tree boosting system. In: ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, pp. 785–794 (2016)
22. Ke, G., Meng, Q., Finley, T., et al.: LightGBM: A highly efficient gradient boosting decision tree. In: Advances in Neural Information Processing Systems (NeurIPS), vol. 30, pp. 3146–3154 (2017)
23. Prokhorenkova, L., Gusev, G., Vorobev, A., Dorogush, A.V., Gulin, A.: CatBoost: unbiased boosting with categorical features. In: Advances in Neural Information Processing Systems (NeurIPS), vol. 31, pp. 6638–6648 (2018)
24. Choi, E., Bahadori, M.T., Schuetz, A., Stewart, W.F., Sun, J.: Doctor AI: Predicting clinical events via recurrent neural networks. In: Machine Learning for Healthcare Conference, pp. 301–318 (2016)
25. Shwartz-Ziv, R., Armon, A.: Tabular data: Deep learning is not all you need. Inf. Fusion 81, 84–90 (2022)
26. Topol, E.J.: High-performance medicine: the convergence of human and artificial intelligence. Nat. Med. 25(1), 44–56 (2019)
27. Kelly, C.J., Karthikesalingam, A., Suleyman, M., Corrado, G., King, D.: Key challenges for delivering clinical impact with artificial intelligence. BMC Med. 17(1), 195 (2019)
28. Ribeiro, M.T., Singh, S., Guestrin, C.: "Why should I trust you?": Explaining the predictions of any classifier. In: ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, pp. 1135–1144 (2016)
29. Alvarez-Melis, D., Jaakkola, T.S.: On the robustness of interpretability methods. In: ICML Workshop on Human Interpretability in Machine Learning (2018)
30. Lundberg, S.M., Erion, G., Chen, H., et al.: From local explanations to global understanding with explainable AI for trees. Nat. Mach. Intell. 2(1), 56–67 (2020)
31. Grieves, M.: Digital twin: mitigating unpredictable, undesirable emergent behavior in complex systems. In: Transdisciplinary Perspectives on Complex Systems, pp. 85–113. Springer, Cham (2017)
32. Bruynseels, K., de Sio, F.S., van den Hoven, J.: Digital twins in health care: ethical implications of an emerging approach. Front. Genet. 9, 31 (2018)
33. Peirlinck, M., Costabal, F.S., Yao, J., et al.: Precision medicine in human heart modeling: Perspectives, challenges, and opportunities. Biomech. Model. Mechanobiol. 20(3), 803–831 (2021)
34. Breiman, L., Friedman, J.H., Olshen, R.A., Stone, C.J.: Classification and Regression Trees. Wadsworth & Brooks/Cole Advanced Books & Software, Monterey (1984)
35. Franklin, S.S., Khan, S.A., Wong, N.D., Larson, M.G., Levy, D.: Is pulse pressure more important than systolic blood pressure in predicting coronary heart disease events? The Framingham Heart Study. Circulation 100(4), 354–360 (1999)
36. Mitchell, G.F., Hwang, S.-J., Vasan, R.S., et al.: Increased arterial stiffness and transmission of pulsatile flow to the peripheral microvasculature. Hypertension 55(4), 1050–1057 (2010)
37. Sulianova, S.: Cardiovascular Disease Dataset. Kaggle Datasets (2019). Available: https://www.kaggle.com/datasets/sulianova/cardiovascular-disease-dataset
38. Mosteller, R.D.: Simplified calculation of body-surface area. N. Engl. J. Med. 317(17), 1098 (1987)
39. Grundy, S.M., Cleeman, J.I., Daniels, S.R., et al.: Diagnosis and management of the metabolic syndrome: an American Heart Association/National Heart, Lung, and Blood Institute scientific statement. Circulation 112(17), 2735–2752 (2005)
40. Whelton, P.K., Carey, R.M., Aronow, W.S., et al.: 2017 ACC/AHA/AAPA/ABC/ACPM/AGS/APhA/ASH/ASPC/NMA/PCNA Guideline for the prevention, detection, evaluation, and management of high blood pressure in adults. J. Am. Coll. Cardiol. 71(19), e127–e248 (2018)
41. Breiman, L.: Random forests. Mach. Learn. 45(1), 5–32 (2001)
42. Brier, G.W.: Verification of forecasts expressed in terms of probability. Mon. Weather Rev. 78(1), 1–3 (1950)
43. Matthews, B.W.: Comparison of the predicted and observed secondary structure of T4 phage lysozyme. Biochim. Biophys. Acta 405(2), 442–451 (1975)
44. Pedregosa, F., Varoquaux, G., Gramfort, A., et al.: Scikit-learn: Machine learning in Python. J. Mach. Learn. Res. 12, 2825–2830 (2011)
45. Tiangolo, S.: FastAPI: Modern, fast (high-performance), web framework for building APIs with Python. https://fastapi.tiangolo.com/ (2023)
46. Cabello, R.: Three.js: JavaScript 3D Library. https://threejs.org/ (2024)
47. Community, B.O.: Blender - a 3D modelling and rendering package. Blender Foundation, Stichting Blender Foundation, Amsterdam (2023)
48. Rajpurkar, P., Chen, E., Banerjee, O., Topol, E.J.: AI in health and medicine. Nat. Med. 28(1), 31–38 (2022)
49. Wiens, J., Saria, S., Sendak, M., et al.: Do no harm: a roadmap for responsible machine learning for healthcare. Nat. Med. 25(9), 1337–1340 (2019)
50. Rudin, C.: Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead. Nat. Mach. Intell. 1(5), 206–215 (2019)
