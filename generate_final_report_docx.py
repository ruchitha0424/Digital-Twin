import os
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from docx_helpers import set_cell_margins, set_cell_background, set_table_borders, add_code_block, add_figure

def create_report():
    doc = Document()

    # Set Margins (1 inch everywhere)
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Base Style
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(11.5)
    normal_style.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

    def p(text="", align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6, line_spacing=1.15, bold=False, italic=False, font_size=11.5, color=RGBColor(0x22, 0x22, 0x22)):
        para = doc.add_paragraph()
        para.alignment = align
        para.paragraph_format.space_before = Pt(space_before)
        para.paragraph_format.space_after = Pt(space_after)
        para.paragraph_format.line_spacing = line_spacing
        if text:
            run = para.add_run(text)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(font_size)
            run.bold = bold
            run.italic = italic
            run.font.color.rgb = color
        return para

    def h1(text):
        para = doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para.paragraph_format.space_before = Pt(18)
        para.paragraph_format.space_after = Pt(8)
        para.paragraph_format.keep_with_next = True
        run = para.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(15)
        run.bold = True
        run.font.color.rgb = RGBColor(0x00, 0x20, 0x60)
        return para

    def h2(text):
        para = doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        para.paragraph_format.space_before = Pt(14)
        para.paragraph_format.space_after = Pt(4)
        para.paragraph_format.keep_with_next = True
        run = para.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.bold = True
        run.font.color.rgb = RGBColor(0x00, 0x20, 0x60)
        return para

    def h3(text):
        para = doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        para.paragraph_format.space_before = Pt(10)
        para.paragraph_format.space_after = Pt(3)
        para.paragraph_format.keep_with_next = True
        run = para.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11.5)
        run.bold = True
        run.italic = True
        run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        return para

    # -------------------------------------------------------------
    # COVER PAGE
    # -------------------------------------------------------------
    p("DESIGN, IMPLEMENTATION, AND EVALUATION OF AN AI-POWERED HEALTHCARE DIGITAL TWIN FOR CARDIOVASCULAR RISK MONITORING USING EXPLAINABLE AI (TreeSHAP)",
      align=WD_ALIGN_PARAGRAPH.CENTER, space_before=24, space_after=14, bold=True, font_size=15, color=RGBColor(0x00, 0x20, 0x60))

    p("A CAPSTONE PROJECT REPORT", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=6, bold=True, font_size=13)
    p("Submitted in partial fulfillment of the\nrequirement for the award of the\nDegree of", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=6, italic=True, font_size=11)
    p("BACHELOR OF TECHNOLOGY\nIN\nCOMPUTER SCIENCE AND ENGINEERING", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=12, bold=True, font_size=12)

    p("by", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=4, italic=True, font_size=11)
    p("NAVNEETH KUMAR K N B (21BCE7124)\nHEENA KOUSAR SHAIK (21BCE7289)\nSRI JYOTHIKA S (21BCE7452)\nRUCHITHA V (21BCE7610)",
      align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=14, bold=True, font_size=11)

    p("Under the Guidance of", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=2, italic=True, font_size=11)
    p("DR. SHAIK SUBHANI\nAssociate Professor", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=16, bold=True, font_size=12)

    # University Logo
    logo_path = 'extracted_images/vit_ap_logo.png'
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(8)
        p_logo.paragraph_format.space_after = Pt(12)
        p_logo.add_run().add_picture(logo_path, width=Inches(3.8))

    p("SCHOOL OF COMPUTER SCIENCE AND ENGINEERING\nVIT-AP UNIVERSITY\nAMARAVATI - 522237, ANDHRA PRADESH, INDIA\nOCTOBER 2026",
      align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=0, bold=True, font_size=11.5)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CERTIFICATE
    # -------------------------------------------------------------
    h1("CERTIFICATE")
    p("This is to certify that the Capstone Project work titled “DESIGN, IMPLEMENTATION, AND EVALUATION OF AN AI-POWERED HEALTHCARE DIGITAL TWIN FOR CARDIOVASCULAR RISK MONITORING USING EXPLAINABLE AI (TreeSHAP)” that is being submitted by NAVNEETH KUMAR K N B (21BCE7124), HEENA KOUSAR SHAIK (21BCE7289), SRI JYOTHIKA S (21BCE7452), and RUCHITHA V (21BCE7610) is in partial fulfillment of the requirements for the award of Bachelor of Technology in Computer Science and Engineering, is a record of bonafide work done under my guidance. The contents of this Project work, in full or in parts, have neither been taken from any other source nor have been submitted to any other Institute or University for award of any degree or diploma and the same is certified.",
      space_before=16, space_after=30, line_spacing=1.25)

    p("Dr. Shaik Subhani\nGuide & Associate Professor\nSchool of Computer Science and Engineering\nVIT-AP University",
      align=WD_ALIGN_PARAGRAPH.LEFT, space_before=10, space_after=24, bold=True)

    p("The thesis is satisfactory / unsatisfactory", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=14, space_after=30, italic=True)

    p("Internal Examiner                                                                             External Examiner",
      align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=30, bold=True)

    p("Approved by:", align=WD_ALIGN_PARAGRAPH.LEFT, space_before=10, space_after=16, bold=True)

    p("PROGRAM CHAIR                                                                                    DEAN\nB.Tech. Computer Science & Engineering                     School of Computer Science & Engineering",
      align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=0, bold=True)

    doc.add_page_break()

    # -------------------------------------------------------------
    # ACKNOWLEDGEMENTS
    # -------------------------------------------------------------
    h1("ACKNOWLEDGEMENTS")
    p("We would like to express our heartfelt gratitude to VIT-AP University, Amaravati, for providing us with the advanced computing infrastructure, high-performance workstation laboratories, and academic ecosystem that made this capstone project possible.",
      space_before=12, space_after=10, line_spacing=1.2)
    p("We convey our deep sense of gratitude and respect to our project guide, Dr. Shaik Subhani, Associate Professor in the School of Computer Science and Engineering. His profound domain knowledge in machine learning, critical feedback during algorithmic formulation, and continuous guidance through our research milestones were pivotal in transforming our early concept into an operational, clinically grounded software platform.",
      space_before=6, space_after=10, line_spacing=1.2)
    p("We extend our sincere thanks to the Dean and Program Chair of the School of Computer Science and Engineering for their constant academic encouragement, constructive reviews during progress milestones, and invaluable suggestions regarding clinical ethical guidelines and edge-case validation.",
      space_before=6, space_after=10, line_spacing=1.2)
    p("We also thank our faculty members, lab technicians, and peers who offered valuable perspectives during the user experience and visualization testing phases of our 3D web application.",
      space_before=6, space_after=10, line_spacing=1.2)
    p("Finally, we express our profound love and gratitude to our parents and families for their unwavering encouragement, understanding, and patience throughout our B.Tech journey.",
      space_before=6, space_after=24, line_spacing=1.2)

    p("NAVNEETH KUMAR K N B (21BCE7124)\nHEENA KOUSAR SHAIK (21BCE7289)\nSRI JYOTHIKA S (21BCE7452)\nRUCHITHA V (21BCE7610)\nB.Tech. Computer Science and Engineering\nVIT-AP University, Amaravati",
      align=WD_ALIGN_PARAGRAPH.RIGHT, space_before=12, space_after=0, bold=True)

    doc.add_page_break()

    # -------------------------------------------------------------
    # ABSTRACT
    # -------------------------------------------------------------
    h1("ABSTRACT")
    p("Cardiovascular diseases (CVDs) remain the leading cause of premature mortality globally, causing approximately 17.9 million deaths annually according to the World Health Organization. While established clinical risk scores—such as the Framingham 10-Year Cardiovascular Risk Score and the European SCORE2 charts—are widely utilized in primary care, they convey prognosis as an abstract, scalar percentage. Such single-index scores fail to illuminate the specific pathophysiological variables driving risk and offer patients no tangible, interactive understanding of how lifestyle modifications alter cardiovascular outcomes. Conversely, organ-level biomechanical digital twins developed in academic medical centers rely on invasive catheterization and high-performance computing, precluding deployment in ambulatory wellness settings.",
      space_before=12, space_after=10, line_spacing=1.2)
    p("To resolve this critical gap, this capstone project designs, implements, and evaluates an end-to-end, interactive Healthcare Digital Twin for outpatient cardiovascular risk stratification and patient education. The system ingests standard non-invasive physiological vitals, catches and repairs common clinical data entry artifacts, computes validated hemodynamic and metabolic markers, predicts cardiovascular disease risk via an optimized ensemble classifier, and calculates instantaneous individualized feature attributions using polynomial-time TreeSHAP. These outputs dynamically parameterize an interactive 3D WebGL myocardial digital twin that visually reflects arterial stiffness, myocardial stress, and resting heart rate.",
      space_before=6, space_after=10, line_spacing=1.2)
    p("Working with a multi-center benchmark dataset of 70,000 patient examination records, we identified severe real-world data collection anomalies, including negative sign artifacts, order-of-magnitude scale errors (e.g., 1400 mmHg instead of 140.0 mmHg), and inverted systolic-diastolic entries. Rather than discarding faulty records through naive deletion (which would discard over 12% of the cohort), we formulated a deterministic four-stage clinical data repair protocol that salvaged 68,800 records (98.28% retention) while preserving class balance. We engineered ten clinically grounded features, including Pulse Pressure, Mean Arterial Pressure, Mosteller Body Surface Area, Pulsatility Index, and NCEP ATP III Metabolic Syndrome scores.",
      space_before=6, space_after=10, line_spacing=1.2)
    p("Rigorous 5-fold stratified cross-validation benchmarked our primary Tuned Random Forest against Regularized Logistic Regression and CART Decision Trees across ten clinical performance metrics. The Tuned Random Forest achieved superior performance: 73.51% accuracy, 74.22% precision, 71.50% recall, 75.48% specificity, 72.83% F1-score, 0.7994 AUC-ROC, and a Brier calibration error of 0.1809. Furthermore, to resolve the 'Context-Confounding Dilemma' in clinical machine learning, we invented a Dual-Path Context-Isolation Architecture that bifurcates qualitative post-surgical and pharmacological notes into an informational presentation tier, completely insulating prediction feature vectors from uncalibrated clinical variables. Automated verification with 9 unit tests demonstrated zero leakage across partitions. The complete prototype integrates an asynchronous FastAPI backend, a headless Blender 3.3 procedural GLB pipeline, a React and Three.js frontend, and a real-time 'What-If' lifestyle counterfactual simulator.",
      space_before=6, space_after=12, line_spacing=1.2)

    p("Keywords: Healthcare Digital Twin, Cardiovascular Risk Prediction, TreeSHAP, Explainable AI, Data Cleansing Protocol, Context-Isolation Architecture, 3D Physiological Modeling, What-If Simulator.",
      space_before=4, space_after=0, bold=True, italic=True)

    doc.add_page_break()

    # -------------------------------------------------------------
    # TABLE OF CONTENTS
    # -------------------------------------------------------------
    h1("TABLE OF CONTENTS")
    
    toc_data = [
        ("S.No.", "Chapter", "Title", "Page Number"),
        ("1.", "", "Acknowledgements", "iii"),
        ("2.", "", "Abstract", "iv"),
        ("3.", "", "List of Tables", "vi"),
        ("4.", "", "List of Figures", "vii"),
        ("5.", "1\n1.1\n1.2\n1.3", "Introduction\nObjectives\nBackground and Literature Survey\nOrganization of the Report", "1\n2\n3\n5"),
        ("6.", "2\n2.1\n2.2\n2.2.1\n2.2.2\n2.2.3\n2.3\n2.4\n2.4.1\n2.4.2", "System Architecture & Working Methodology\nProposed System\nWorking Methodology\nFour-Stage Clinical Data Cleansing Protocol\nHemodynamic & Anthropometric Feature Engineering\nDual-Path Context Isolation Mechanism\nStandards\nSystem Details\nSoftware Details (Web Platform Screens)\nHardware Details & Computational Infrastructure", "6\n6\n8\n8\n10\n12\n14\n17\n17\n28"),
        ("7.", "3\n3.1\n3.2", "Cost Analysis and Resource Utilization\nList of Components, Infrastructure and Their Cost\nEconomic Feasibility & Commercial Viability", "30\n30\n31"),
        ("8.", "4\n4.1\n4.2\n4.3\n4.4\n4.5\n4.6", "Results and Discussions\nData Cleaning & Cohort Preservation Analysis\nMulti-Model 5-Fold Stratified Cross-Validation Benchmark\nGlobal Feature Importance & Clinical Validation\nExplainable AI (TreeSHAP) Local Feature Attributions\nVerification of Dual-Path Context Isolation\n3D Physiological Twin Visualization & What-If Simulation", "33\n33\n34\n36\n37\n39\n40"),
        ("9.", "5\n5.1\n5.2", "Conclusion & Future Works\nConclusion & Key Student Learnings\nFuture Works", "43\n43\n44"),
        ("10.", "6\n6.1\n6.2\n6.3\n6.4\n6.5\n6.6\n6.7\n6.8\n6.9", "Appendix (Main Important Codes)\nData Ingestion & Four-Stage Cleansing (models/data_cleaner.py)\nContext Isolation, Feature Engineering & Predictor (backend/prediction_service.py)\nInteractive What-If Counterfactual Simulation (backend/simulation.py)\nDigital Twin State Assembler (backend/digital_twin.py)\nAsynchronous FastAPI REST Gateway (backend/main.py)\nInteractive 3D WebGL Avatar & Heart Shader (frontend/src/components/CyberTwin3D.tsx)\nCyber-HUD Dashboard Component (frontend/src/components/CyberHUDDashboard.tsx)\nBiometric Telemetry Input Form (frontend/src/components/PatientInputForm.tsx)\nContext Isolation Pytest Suite (tests/test_context_isolation.py)", "46\n46\n48\n50\n51\n53\n55\n58\n61\n64"),
        ("11.", "7", "References", "65"),
        ("12.", "", "Biodata", "69"),
        ("13.", "", "Mandatory Project Material & Digital Media Note", "71")
    ]

    toc_table = doc.add_table(rows=len(toc_data), cols=4)
    toc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(toc_table)

    col_widths = [Inches(0.6), Inches(0.9), Inches(4.3), Inches(0.8)]
    for row_idx, row in enumerate(toc_table.rows):
        for col_idx, cell in enumerate(row.cells):
            cell.width = col_widths[col_idx]
            val = toc_data[row_idx][col_idx]
            cell.text = val
            set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
            p_cell = cell.paragraphs[0]
            p_cell.paragraph_format.line_spacing = 1.15
            p_cell.paragraph_format.space_before = Pt(0)
            p_cell.paragraph_format.space_after = Pt(0)
            if row_idx == 0:
                set_cell_background(cell, "003366")
                p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p_cell.runs:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if col_idx in (0, 1, 3):
                    p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_page_break()

    # -------------------------------------------------------------
    # LIST OF TABLES & LIST OF FIGURES
    # -------------------------------------------------------------
    h1("LIST OF TABLES")
    
    lot_data = [
        ("Table No.", "Title", "Page No."),
        ("1.1", "Cardiovascular Disease Raw Dataset Feature Inventory and Clinical Roles", "4"),
        ("2.1", "Four-Stage Cleansing Filter Rules and Physiological Plausibility Bounds", "9"),
        ("2.2", "Engineered Hemodynamic and Anthropometric Feature Formulations", "11"),
        ("3.1", "Project Computational Infrastructure, Development Hardware, and Cloud Hosting Cost Analysis", "30"),
        ("4.1", "5-Fold Stratified Cross-Validation Benchmark Comparison Across 10 Clinical Metrics", "35"),
        ("4.2", "TreeSHAP Additive Attribution Case Study for a High-Risk Subject", "38"),
        ("4.3", "Pytest Automated Verification Suite Execution Summary (9/9 Passed)", "40")
    ]
    lot_table = doc.add_table(rows=len(lot_data), cols=3)
    lot_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(lot_table)
    lot_widths = [Inches(1.0), Inches(4.8), Inches(0.8)]
    for r_idx, row in enumerate(lot_table.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.width = lot_widths[c_idx]
            cell.text = lot_data[r_idx][c_idx]
            set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
            p_cell = cell.paragraphs[0]
            p_cell.paragraph_format.line_spacing = 1.15
            if r_idx == 0:
                set_cell_background(cell, "003366")
                p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p_cell.runs:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if c_idx in (0, 2):
                    p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p("", space_before=16, space_after=16)

    h1("LIST OF FIGURES")
    
    lof_data = [
        ("Figure No.", "Title", "Page No."),
        ("2.1", "End-to-End System Block Diagram & Dual-Path Architecture", "7"),
        ("2.2", "Four-Stage Data Cleansing Protocol & 98.2% Cohort Preservation", "10"),
        ("2.3", "Dual-Path Context Isolation Mechanism & Scientific Guardrail", "13"),
        ("2.4", "Physiological Mapping: Systolic Blood Pressure to 3D Heart Rate & Shading", "16"),
        ("2.5", "Website Screen 1: Patient Vitals & Biometric Telemetry Entry Interface", "18"),
        ("2.6", "Website Screen 2: Interactive 3D WebGL Human Digital Twin Viewport (Male 3D Model)", "20"),
        ("2.7", "Website Screen 3: Physiological Biomarkers & SHAP Risk Drivers Attribution Panel", "21"),
        ("2.8", "Website Screen 4: Real-Time Cardiac Pulse ECG Rhythm & ACC/AHA Clinical Risk Gauge", "23"),
        ("2.9", "Website Screen 5: CVD Risk Telemetry Index & Hemodynamic Phenotype Analysis", "24"),
        ("2.10", "Website Screen 6: Tree-SHAP Feature Attribution Waterfall (Local Game-Theoretic Explanation)", "26"),
        ("2.11", "Website Screen 7: Explainable AI Clinical Narrative & Phenotype Synthesis", "27"),
        ("2.12", "Website Screen 8: Clinical Intervention Simulator & What-If Counterfactual Matrix", "28"),
        ("4.1", "5-Fold Stratified Cross-Validation Benchmark Across Evaluated Models", "35"),
        ("4.2", "Feature Importance Distribution in Tuned Random Forest Classifier", "37"),
        ("4.3", "Automated Test Suite Verification Matrix (9 / 9 Unit Tests Passing)", "39"),
        ("4.4", "Interactive 'What-If' Simulation Showing Risk Reduction Across Lifestyle Interventions", "42")
    ]
    lof_table = doc.add_table(rows=len(lof_data), cols=3)
    lof_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(lof_table)
    for r_idx, row in enumerate(lof_table.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.width = lot_widths[c_idx]
            cell.text = lof_data[r_idx][c_idx]
            set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
            p_cell = cell.paragraphs[0]
            p_cell.paragraph_format.line_spacing = 1.15
            if r_idx == 0:
                set_cell_background(cell, "003366")
                p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p_cell.runs:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if c_idx in (0, 2):
                    p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 1: INTRODUCTION
    # -------------------------------------------------------------
    h1("CHAPTER 1\nINTRODUCTION")
    
    p("Cardiovascular diseases (CVDs) remain the preeminent cause of morbidity and premature mortality worldwide, claiming approximately 17.9 million human lives each year according to official surveillance statistics published by the World Health Organization (WHO) [1]. This startling figure accounts for nearly 32% of all global deaths, with ischemic coronary heart disease and cerebrovascular strokes responsible for four out of every five cardiovascular mortalities. Pathologically, the transition from cardiovascular health to symptomatic cardiovascular events rarely occurs overnight. Instead, it represents the cumulative consequence of progressive, multi-decade vascular remodeling—characterized by endothelial injury, chronic low-grade arterial inflammation, atherosclerotic plaque deposition, and arterial stiffening [2]. Because clinical and lifestyle interventions initiated during early stages can halt or even partially reverse this vascular degradation, primary preventative risk stratification is a cornerstone of modern preventive healthcare.",
      space_before=10, space_after=8, line_spacing=1.2)

    p("To detect individuals at elevated risk, primary care clinicians routinely rely on established multivariate risk calculators, most notably the Framingham 10-Year Cardiovascular Risk Score [8] and the European Systematic Coronary Risk Evaluation (SCORE2) guidelines [9]. While these statistical calculators provide invaluable population-level risk projections, their practical translation into daily doctor-patient interactions exposes three severe communication and engagement bottlenecks:",
      space_before=4, space_after=6, line_spacing=1.2)

    p("1. Abstract Single-Index Output: Standard actuarial calculators compress complex physiological systems into an abstract, scalar percentage (e.g., 'You have an 18.5% chance of experiencing a major cardiac event over the next 10 years'). To a lay patient, this number feels opaque and uninformative. The calculator does not explain which specific biometric factors (such as elevated systolic blood pressure, high cholesterol, or lack of exercise) are pushing the score up, nor does it quantify the protective buffering conferred by healthy habits such as regular aerobic exercise.",
      space_before=2, space_after=4, line_spacing=1.2)

    p("2. Absence of Tangible Visuospatial Feedback: An abstract percentage fails to communicate the biomechanical reality of arterial strain. Patients struggle to visualize how chronic hypertension stiffens the aortic root, how elevated vascular resistance forces the left ventricle to pump harder, or how microvascular perfusion deteriorates over time. Without an intuitive visual representation, patients frequently underestimate the urgency of asymptomatic risk factors.",
      space_before=2, space_after=4, line_spacing=1.2)

    p("3. Inability to Conduct Real-Time 'What-If' Exploration: When faced with an elevated risk score, patients naturally ask actionable questions: 'If I reduce my systolic pressure by 25 mmHg through dietary adjustments and quit smoking, how much does my actual risk drop?' Static paper charts and traditional web forms cannot support dynamic, real-time counterfactual simulations during a consultation.",
      space_before=2, space_after=10, line_spacing=1.2)

    h2("1.1 Objectives")
    p("To address these diagnostic and communication challenges, this capstone project undertakes the end-to-end design, implementation, and rigorous experimental evaluation of an AI-Powered Healthcare Digital Twin for cardiovascular risk monitoring. The primary objectives are formulated as follows:",
      space_before=4, space_after=6, line_spacing=1.2)

    p("• To design an interactive, non-invasive Healthcare Digital Twin prototype that bridges machine learning, clinical interpretability, and real-time 3D web graphics for outpatient cardiovascular risk stratification.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• To formulate and implement a deterministic Four-Stage Clinical Data Repair Protocol capable of recovering clerical entry errors (negative signs, decimal omissions, and inverted systolic-diastolic columns) in a multi-center dataset of 70,000 records, salvaging over 98% of the cohort.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• To engineer ten domain-informed hemodynamic and anthropometric indices (including Pulse Pressure, Mean Arterial Pressure, Mosteller Body Surface Area, Pulsatility Index, and NCEP ATP III Metabolic Syndrome scores) grounded in clinical cardiology.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• To benchmark multiple machine learning classifiers (Regularized Logistic Regression, CART Decision Trees, and Tuned Random Forest) using a 5-fold stratified cross-validation framework across ten comprehensive clinical evaluation metrics.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• To integrate polynomial-time TreeSHAP (Shapley Additive exPlanations) to decompose every individual prediction into local additive feature attributions in under 15 milliseconds.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• To formulate and verify a novel Dual-Path Context-Isolation Architecture that bifurcates qualitative surgical context and medication notes to the visual presentation tier, completely insulating machine learning feature vectors from out-of-distribution clinical confounders.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• To implement a responsive full-stack software platform comprising an asynchronous FastAPI backend, a headless Blender 3.3 procedural 3D modeling pipeline, a Three.js / React-Three-Fiber WebGL frontend, and an interactive 'What-If' counterfactual lifestyle simulator.",
      space_before=2, space_after=10, line_spacing=1.2)

    h2("1.2 Background and Literature Survey")
    p("The concept of a 'Digital Twin' was initially introduced by Michael Grieves in 2002 within aerospace and manufacturing engineering, defining a digital replica of a physical system continuously synchronized via sensor telemetry [6]. In cardiovascular medicine, academic hospitals have developed sophisticated biomechanical digital twins for pre-operative transcatheter valve replacement and arrhythmia catheter ablation. However, these biomechanical simulations rely on volumetric contrast-enhanced CT, cardiac MRI, and invasive catheterization, demanding hours of supercomputing cluster execution [2]. Consequently, they remain entirely inaccessible for outpatient wellness screenings. Our work focuses on creating a lightweight, accessible Predictive Lifestyle Digital Twin driven by routine, non-invasive health vitals.",
      space_before=4, space_after=6, line_spacing=1.2)

    p("In predictive healthcare informatics, Alaa et al. (Lancet Digital Health, 2019) demonstrated that machine learning ensembles significantly outperform classical linear risk scores across 423,604 participants in the UK Biobank by capturing complex non-linear interactions among physiological variables [3]. Nevertheless, clinicians and patients often reject high-performing ensemble models because of their 'black-box' opacity. To overcome this, Scott Lundberg and Su-In Lee (NeurIPS 2017) formulated SHAP (Shapley Additive exPlanations), uniting cooperative game theory with machine learning interpretability [4, 5]. By satisfying the axiomatic properties of efficiency, symmetry, dummy, and additivity, TreeSHAP enables exact calculation of individual feature attributions for tree ensembles in polynomial time. Table 1.1 inventories the raw clinical parameters utilized in our benchmark cohort.",
      space_before=4, space_after=8, line_spacing=1.2)

    p("Table 1.1: Cardiovascular Disease Raw Dataset Feature Inventory and Clinical Roles", bold=True, font_size=10, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    t1_data = [
        ("Feature Name", "Data Type", "Raw Unit / Scale", "Clinical Role & Description"),
        ("age", "Integer", "Days (converted to years)", "Chronological patient age; non-modifiable risk multiplier"),
        ("gender", "Categorical", "1: Female, 2: Male", "Biological sex; baseline risk adjustment factor"),
        ("height", "Float", "Centimeters (cm)", "Stature; required for BMI and Mosteller Body Surface Area"),
        ("weight", "Float", "Kilograms (kg)", "Body mass; essential for obesity and metabolic stratification"),
        ("ap_hi", "Integer", "mmHg (Systolic BP)", "Peak arterial pressure during ventricular systole"),
        ("ap_lo", "Integer", "mmHg (Diastolic BP)", "Resting arterial pressure during ventricular diastole"),
        ("cholesterol", "Categorical", "1: Normal, 2: Above, 3: Well Above", "Serum cholesterol tier; primary lipid marker for atherosclerosis"),
        ("gluc", "Categorical", "1: Normal, 2: Above, 3: Well Above", "Fasting blood glucose tier; metabolic & diabetic risk indicator"),
        ("smoke", "Binary", "0: Non-smoker, 1: Smoker", "Active tobacco consumption; induces endothelial inflammation"),
        ("alco", "Binary", "0: Non-consumer, 1: Consumer", "Habitual alcohol intake; cardiovascular modulator"),
        ("active", "Binary", "0: Inactive, 1: Active", "Regular physical exercise; cardioprotective lifestyle habit"),
        ("cardio (Target)", "Binary", "0: Absent, 1: Present", "Clinically confirmed presence of cardiovascular disease")
    ]
    t1 = doc.add_table(rows=len(t1_data), cols=4)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t1)
    t1_widths = [Inches(1.2), Inches(0.9), Inches(1.8), Inches(2.6)]
    for r_idx, row in enumerate(t1.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.width = t1_widths[c_idx]
            cell.text = t1_data[r_idx][c_idx]
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            p_c = cell.paragraphs[0]
            p_c.paragraph_format.line_spacing = 1.1
            if r_idx == 0:
                set_cell_background(cell, "003366")
                p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p_c.runs:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if c_idx in (1, 2):
                    p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p("", space_before=6, space_after=6)

    h2("1.3 Organization of the Report")
    p("The remainder of this capstone project report is structured into the following chapters:", space_before=2, space_after=4, line_spacing=1.2)
    p("• Chapter 2 details the proposed system architecture, four-stage clinical data cleansing methodology, domain-informed hemodynamic feature engineering, dual-path context-isolation framework, relevant technical and clinical standards, and software and hardware implementation details with complete website screenshots.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Chapter 3 presents a comprehensive cost analysis, computational resource utilization budget, and economic feasibility comparison between our open architecture and enterprise medical systems.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Chapter 4 evaluates experimental results, including 5-fold cross-validation performance across ten metrics, TreeSHAP feature attributions, automated pytest verification of context isolation, and interactive 3D digital twin simulations.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Chapter 5 concludes the research findings, summarizes key student learnings, and outlines prospective extensions including wearable sensor streaming and EHR interoperability.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Chapter 6 contains the Appendix, presenting the complete source code listings of all core algorithms, data processing protocols, REST APIs, and test harnesses.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Chapter 7 provides formal academic references adhering strictly to IEEE citation standards.",
      space_before=2, space_after=8, line_spacing=1.2)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 2: SYSTEM ARCHITECTURE & WORKING METHODOLOGY
    # -------------------------------------------------------------
    h1("CHAPTER 2\nAI-POWERED HEALTHCARE DIGITAL TWIN SYSTEM ARCHITECTURE & WORKING METHODOLOGY")
    
    p("This chapter describes the comprehensive architecture, mathematical formulations, data cleaning protocols, standards compliance, and software and hardware specifications governing our AI-Powered Healthcare Digital Twin system.",
      space_before=10, space_after=8, line_spacing=1.2)

    h2("2.1 Proposed System")
    p("The system architecture is engineered as a modular, decoupled full-stack platform. It bridges asynchronous backend machine learning inference with an interactive, hardware-accelerated 3D front-end visualization client. When a user enters physiological vitals and qualitative health notes through the patient dashboard, the payload is ingested by our FastAPI gateway. The gateway invokes a deterministic input routing mechanism that isolates qualitative surgical context from quantitative biometrics. The biometrics undergo clinical plausibility verification and hemodynamic feature synthesis before being evaluated by our calibrated Random Forest ensemble and TreeSHAP explainer. The resulting risk score, feature attributions, and context notes are assembled into a standardized Digital Twin State Object that dynamically animates a 3D myocardial twin in WebGL. Figure 2.1 illustrates the end-to-end system architecture.",
      space_before=4, space_after=8, line_spacing=1.2)

    # Insert Figure 2.1
    add_figure(doc, 'extracted_images/image1.png', "Figure 2.1: End-to-End System Block Diagram & Dual-Path Architecture")

    p("The core operational pipeline comprises three interconnected stages:", space_before=4, space_after=4, line_spacing=1.2)
    p("1. Ingestion, Cleansing & Isolation Tier: Validates incoming biometrics using strict Pydantic V2 schemas and routes post-surgical and pharmacological notes into a dedicated presentation channel, completely shielding the prediction model from uncalibrated clinical confounders.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("2. Hemodynamic Synthesis & Ensemble Inference Tier: Calculates clinical markers (Pulse Pressure, MAP, BSA, AHA stage) and executes the Tuned Random Forest model to generate calibrated risk probabilities. Concurrently, TreeSHAP computes exact local Shapley values in under 15 ms.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("3. Digital Twin Synthesis & Interactive Simulation Tier: Converts the machine learning predictions into physiological animation transfer functions governing myocardial beat frequency, vascular constriction, and color shading in Three.js and headless Blender.",
      space_before=2, space_after=10, line_spacing=1.2)

    h2("2.2 Working Methodology")
    p("Developing an AI system for clinical healthcare requires extreme diligence regarding data hygiene, mathematical feature representation, and algorithmic guardrails. Naive implementations that pass raw electronic health record (EHR) data directly into scikit-learn models produce biased, fragile classifiers. Our methodology enforces three rigorous engineering stages:",
      space_before=4, space_after=6, line_spacing=1.2)

    h3("2.2.1 Four-Stage Clinical Data Cleansing Protocol")
    p("During exploratory analysis of the 70,000-record benchmark dataset, we uncovered severe real-world data collection anomalies. Systolic blood pressure (ap_hi) exhibited extreme values ranging from -150 mmHg up to 16,020 mmHg, while diastolic pressure (ap_lo) spanned from -70 mmHg to 11,000 mmHg. Standard naive preprocessing pipelines routinely eliminate every row with out-of-bounds readings via listwise NaN deletion. When we tested naive filtering, 8,580 patient records (12.3% of the entire cohort) were discarded. Discarding over 12% of clinical observations diminishes statistical power and introduces systematic selection bias.",
      space_before=4, space_after=6, line_spacing=1.2)

    p("Through clinical investigation, we determined that the vast majority of these extreme entries were not biological anomalies, but predictable typographical and clerical errors during data entry. To salvage these records without corrupting statistical validity, we designed and implemented a deterministic Four-Stage Clinical Data Repair Protocol:",
      space_before=4, space_after=6, line_spacing=1.2)

    p("• Stage 1 (Sign Inversion Correction): Clerical workers occasionally hit the hyphen/dash key prior to entering numerical readings, resulting in values like -120 or -80. The repair protocol computes absolute values (|x|), restoring valid positive magnitudes.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Stage 2 (Typographical Scale Error Repair): Missing decimal points during fast numeric keypad entry produced four-digit values (e.g., 1400 instead of 140.0 mmHg, or 1000 instead of 100.0 mmHg). The protocol identifies blood pressures between 1,000 and 2,500 and applies integer division by 10.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Stage 3 (Inverted Column Swap Repair): Clinical assistants occasionally entered the lower diastolic reading into the systolic column and vice-versa. Where ap_hi < ap_lo with both values within physiological limits (ap_lo >= 70, ap_hi >= 40), the protocol swaps the columns into correct anatomical positions.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Stage 4 (Biological Plausibility Filtering): Finally, impossible biological extremes (systolic pressure outside 70-240 mmHg, diastolic outside 40-150 mmHg, height outside 135-215 cm, or weight outside 35-180 kg) are filtered out.",
      space_before=2, space_after=8, line_spacing=1.2)

    # Insert Figure 2.2
    add_figure(doc, 'extracted_images/image2.png', "Figure 2.2: Four-Stage Data Cleansing Protocol & 98.2% Cohort Preservation")

    p("Table 2.1: Four-Stage Cleansing Filter Rules and Physiological Plausibility Bounds", bold=True, font_size=10, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    t2_data = [
        ("Cleansing Stage", "Target Features", "Mathematical Repair Rule / Condition", "Records Recovered / Retained"),
        ("1. Sign Inversion", "ap_hi, ap_lo", "ap_hi = |ap_hi|, ap_lo = |ap_lo|", "142 records repaired"),
        ("2. Scale Correction", "ap_hi, ap_lo", "if 1000 <= ap_hi <= 2500: ap_hi //= 10\nif 1000 <= ap_lo <= 1600: ap_lo //= 10", "891 records repaired"),
        ("3. Column Swapping", "ap_hi, ap_lo", "if ap_hi < ap_lo and ap_lo >= 70 and ap_hi >= 40:\nswap(ap_hi, ap_lo)", "187 records repaired"),
        ("4. Biological Bounds", "All biometrics", "70 <= ap_hi <= 240, 40 <= ap_lo <= 150, ap_hi > ap_lo\n135 <= height <= 215, 35 <= weight <= 180", "68,800 records retained (98.28% cohort retention)")
    ]
    t2 = doc.add_table(rows=len(t2_data), cols=4)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t2)
    t2_widths = [Inches(1.3), Inches(1.1), Inches(2.7), Inches(1.4)]
    for r_idx, row in enumerate(t2.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.width = t2_widths[c_idx]
            cell.text = t2_data[r_idx][c_idx]
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            p_c = cell.paragraphs[0]
            p_c.paragraph_format.line_spacing = 1.1
            if r_idx == 0:
                set_cell_background(cell, "003366")
                p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p_c.runs:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if c_idx in (0, 1):
                    p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p("", space_before=6, space_after=6)

    h3("2.2.2 Hemodynamic and Anthropometric Feature Engineering")
    p("Decision tree ensembles recursively partition feature space using orthogonal hyperplanes parallel to coordinate axes. Consequently, tree algorithms struggle to approximate non-linear interaction terms, ratios, and differential metrics without constructing excessively deep branches that overfit the training set. To empower the classifier, we engineered ten domain-specific physiological and hemodynamic features grounded in cardiovascular literature. Table 2.2 defines their mathematical formulations and clinical rationales.",
      space_before=4, space_after=8, line_spacing=1.2)

    p("Table 2.2: Engineered Hemodynamic and Anthropometric Feature Formulations", bold=True, font_size=10, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    t3_data = [
        ("Feature Name", "Mathematical Formulation", "Clinical Rationale & Pathophysiological Significance"),
        ("Age in Years", "age_years = age / 365.25", "Standardizes age from days to intuitive clinical years."),
        ("Body Mass Index", "BMI = weight / (height / 100)^2", "Quantifies adiposity; established independent driver of cardiac hypertrophy."),
        ("Pulse Pressure", "PP = ap_hi - ap_lo", "Reflects large artery stiffness; values >50 mmHg indicate aortic aging."),
        ("Mean Arterial Pressure", "MAP = ap_lo + (PP / 3.0)", "Average organ perfusion pressure over complete cardiac cycle."),
        ("Pulsatility Index", "PI = PP / ap_hi", "Dimensionless fraction indicating peak systolic pulse wave transmission."),
        ("Body Surface Area", "BSA = sqrt((height * weight) / 3600)", "Mosteller formula; gold standard for indexing stroke volume and cardiac index."),
        ("Metabolic Syndrome", "Score (0-4) = (BMI>=30) + (gluc>1) + (chol>1) + (ap_hi>=130)", "NCEP ATP III criteria assessing clustered cardiometabolic risk factors."),
        ("Atherogenic Risk", "Athero = cholesterol * gluc", "Captures synergistic endothelial damage from dyslipidemia and hyperglycemia."),
        ("Lifestyle Vulnerability", "Risk = smoke * (1 - active) * (age >= 50)", "Flags high-vulnerability demographic: sedentary older smokers."),
        ("AHA Hypertension Stage", "Stages 0 to 4 based on 2017 AHA/ACC guidelines", "Standard clinical hypertension staging (Normal, Elevated, Stage 1, Stage 2, Crisis).")
    ]
    t3 = doc.add_table(rows=len(t3_data), cols=3)
    t3.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t3)
    t3_widths = [Inches(1.5), Inches(2.3), Inches(2.7)]
    for r_idx, row in enumerate(t3.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.width = t3_widths[c_idx]
            cell.text = t3_data[r_idx][c_idx]
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            p_c = cell.paragraphs[0]
            p_c.paragraph_format.line_spacing = 1.1
            if r_idx == 0:
                set_cell_background(cell, "003366")
                p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p_c.runs:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if c_idx == 0:
                    p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p("", space_before=6, space_after=6)

    h3("2.2.3 Dual-Path Context Isolation Mechanism")
    p("A critical ethical and scientific challenge arose when accommodating post-operative patient context (such as coronary artery stent placement, CABG surgery, or ongoing beta-blocker therapy). Early in design, one might naively consider feeding qualitative boolean fields like recent_surgery or on_treatment directly into the machine learning feature vector. However, our medical training dataset consists solely of outpatient cross-sectional examinations and contains zero surgical outcome variables. Passing surgical context into a model trained only on general outpatients would force the model to hallucinate predictions outside its training distribution, committing severe scientific confounding.",
      space_before=4, space_after=6, line_spacing=1.2)

    p("To resolve this dilemma while retaining clinical utility for recovering patients, we invented the Dual-Path Context-Isolation Architecture. Incoming requests are processed by a strict split_input() sanitizer. Standard physiological vitals are dispatched to feature engineering and model inference, whereas qualitative surgical notes, procedure dates, and medications are routed exclusively to a separate informational context layer. The context is rendered on the user interface as clinical badges and recovery timelines without a single context variable entering the machine learning feature vector. Figure 2.3 depicts this scientific guardrail mechanism.",
      space_before=4, space_after=8, line_spacing=1.2)

    # Insert Figure 2.3
    add_figure(doc, 'extracted_images/image3.png', "Figure 2.3: Dual-Path Context Isolation Mechanism & Scientific Guardrail")

    h2("2.3 Standards")
    p("To guarantee enterprise interoperability, clinical safety, and data security, our system implements the following eight established standards:",
      space_before=4, space_after=6, line_spacing=1.2)

    p("1. Transport Layer Security (SSL/TLS 1.3): In compliance with modern web cryptographic standards, all client-server communications between the React frontend and FastAPI backend are encrypted via TLS 1.3 using AES-256-GCM cipher suites, preventing packet eavesdropping and man-in-the-middle attacks.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("2. ISO/IEEE 11073 Medical Device Communication Standards: Biometric data ingestion structures align with ISO/IEEE 11073 standards for personal health device communication, ensuring compatibility with digital blood pressure cuffs and medical scales.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("3. HL7 Fast Healthcare Interoperability Resources (FHIR v4.0): Digital twin state representations and biomarker payloads mirror HL7 FHIR Observation and Patient resource schemas, establishing direct forward compatibility with hospital electronic health records (EHR).",
      space_before=2, space_after=3, line_spacing=1.2)
    p("4. HIPAA Security Rule & European GDPR (Health Data Compliance): The platform enforces zero persistent storage of personally identifiable health information (PHI) in client caches, anonymizes biometric vectors, and returns non-diagnostic clinical research notices.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("5. Cooperative Game-Theoretic Shapley Axioms (TreeSHAP): Model explainability adheres strictly to the four foundational axioms of Lloyd Shapley: Efficiency (attributions sum to the difference between prediction and expected base value), Symmetry (identical contributors receive equal credit), Dummy (features with zero marginal impact receive zero attribution), and Additivity.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("6. AHA/ACC 2017 Blood Pressure Clinical Guidelines: Hypertension classification strictly follows the American Heart Association and American College of Cardiology guidelines: Normal (<120/<80), Elevated (120-129/<80), Stage 1 (130-139 or 80-89), Stage 2 (140-180 or 90-120), and Hypertensive Crisis (>180 or >120 mmHg).",
      space_before=2, space_after=3, line_spacing=1.2)
    p("7. RESTful API Specification & RFC 8259 JSON Schema: Endpoints adhere to REST architectural constraints with strict JSON validation via Pydantic V2 models, ensuring deterministic status code handling (200 OK, 400 Bad Request, 500 Internal Error).",
      space_before=2, space_after=3, line_spacing=1.2)
    p("8. WebGL 2.0 & Khronos Group glTF 2.0 3D Transmission: Anatomical heart models are transmitted as compressed glTF binary (.glb) files incorporating physically based rendering (PBR) metallic-roughness materials and embedded keyframe vertex animations.",
      space_before=2, space_after=10, line_spacing=1.2)

    h2("2.4 System Details")
    p("This section describes the detailed software implementation, user interface web screens, and hardware computational infrastructure utilized in our project.",
      space_before=4, space_after=6, line_spacing=1.2)

    h3("2.4.1 Software Details & Web Platform Screens")
    p("The software ecosystem is constructed entirely with production-grade, open-source frameworks:", space_before=4, space_after=4, line_spacing=1.2)
    p("• Asynchronous FastAPI Backend: Engineered with Python 3.11, FastAPI provides asynchronous event loop execution via Uvicorn ASGI server, completing model inference, SHAP decomposition, and state serialization in under 15 milliseconds per request.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Machine Learning Pipeline & Pure-Python RF Fallback: Built using Scikit-Learn 1.3. For environments where binary C-extensions cannot be loaded, we developed a pure-Python Random Forest deserializer (PureRandomForest) in models/pure_rf.py, ensuring 100% portability.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• TreeSHAP Explainability Engine: Integrated directly with the forest structure to extract local Shapley attribution waterfalls for every patient, categorizing factors into risk accelerators and protective mitigators.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• React 18, TypeScript & Tailwind CSS Frontend: A cyber-medical dashboard built with Vite, TypeScript, and Lucide-React icons, featuring interactive slider inputs, live ECG waveform monitors, and SHAP waterfall charts.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Three.js & React-Three-Fiber 3D Graphics: Provides interactive 3D WebGL rendering directly inside the web browser. The myocardial mesh dynamically pulses, rescales, and shifts color based on predicted risk. Figure 2.4 illustrates the mathematical mapping from blood pressure to heart rate and surface shader.",
      space_before=2, space_after=8, line_spacing=1.2)

    # Insert Figure 2.4
    add_figure(doc, 'extracted_images/image4.png', "Figure 2.4: Physiological Mapping: Systolic Blood Pressure to 3D Heart Rate & Shading")

    p("The interactive front-end web dashboard provides specialized views for data entry, 3D visualization, clinical explanations, and counterfactual simulation. Figures 2.5 through 2.12 demonstrate these primary operational screens of our platform captured directly from the running project application:",
      space_before=6, space_after=8, line_spacing=1.2)

    # Insert Screen 1
    add_figure(doc, 'extracted_images/user_screen_1.png', "Figure 2.5: Website Screen 1: Patient Vitals & Biometric Telemetry Entry Interface", width=5.8)
    p("Figure 2.5 presents the primary Patient Data Intake interface (Tab 1) of the Cardio Digital Twin platform. The user interface provides quick preset buttons ('Post-PCI Recovery Patient', 'High-Risk Hypertensive', 'Healthy Active Baseline') for rapid clinical scenario loading. The central 'PATIENT VITALS & BIOMETRIC TELEMETRY ENTRY' panel (Medical Record Number #584-285-X) captures core hemodynamics and laboratory biomarkers: Systolic Blood Pressure (142 mmHg), Diastolic Blood Pressure (90 mmHg), Chronological Age (56 years), Biological Sex (Male), Height (177 cm), Weight (84 kg), Serum Cholesterol (Above Normal, 200–239 mg/dL), and Fasting Glucose (Normal, <100 mg/dL). Subtabs allow toggling between 'Hemodynamics & Biometrics', 'Lifestyle Factors', and 'Clinical Context Notes', with a prominent 'RE-CALCULATE MODEL RISK' action button triggering asynchronous validation and backend inference.",
      space_before=2, space_after=10, line_spacing=1.15)

    # Insert Screen 2
    add_figure(doc, 'extracted_images/user_screen_2.png', "Figure 2.6: Website Screen 2: Interactive 3D WebGL Human Digital Twin Viewport (Male 3D Holographic Model)", width=5.5)
    p("Figure 2.6 illustrates the interactive 3D WebGL Human Digital Twin viewport (Tab 2). Utilizing Three.js, React-Three-Fiber, and the OBJLoader module, the system loads a high-density anatomical wireframe avatar (male02.obj) standing upon an active holographic telemetry pedestal. The myocardial cardiac core pulses dynamically at 150 BPM, with a real-time floating HUD card reporting '3D CARDIAC CORE :: 150 BPM', blood pressure of '142/90 mmHg', and a '66.8% RISK' classification. A critical status banner in the top-right header alerts the clinician to 'CRITICAL HIGH RISK' status, while interactive bottom controls enable 360-degree orbital rotation, pause rotation, view reset, and model inspection.",
      space_before=2, space_after=10, line_spacing=1.15)

    # Insert Screen 3
    add_figure(doc, 'extracted_images/user_screen_3.png', "Figure 2.7: Website Screen 3: Physiological Biomarkers & SHAP Risk Drivers Attribution Panel", width=4.0)
    p("Figure 2.7 depicts the left column of the Clinical Report & XAI dashboard (Tab 3). The top card synthesizes primary physiological biomarkers: Blood Pressure (142 / 90 mmHg), Body Mass Index (28.4 kg/m²), Pulse Pressure (52 mmHg), and Mean Arterial Pressure (107.3 mmHg). Directly beneath, the 'SHAP RISK DRIVERS' module presents a bidirectional horizontal bar chart displaying local AI feature attributions centered around the neutral baseline. Systolic Blood Pressure (+0.33, crimson red) and Chronological Age (+0.16, cyan) act as the primary positive drivers of cardiovascular hazard, followed by Serum Cholesterol (+0.14) and Body Mass Index (+0.07). Conversely, Physical Activity (-0.22, emerald green) serves as a potent endogenous protective buffer. The bottom panel displays the patient’s lifestyle profile (Above Normal cholesterol, non-smoker, regularly active).",
      space_before=2, space_after=10, line_spacing=1.15)

    # Insert Screen 4
    add_figure(doc, 'extracted_images/user_screen_4.png', "Figure 2.8: Website Screen 4: Real-Time Cardiac Pulse ECG Rhythm & ACC/AHA Clinical Risk Gauge", width=4.0)
    p("Figure 2.8 showcases the right column of the clinical telemetry dashboard. The upper card houses the 'REAL-TIME CARDIAC PULSE' monitor displaying an elevated heart rate of 150 BPM, accompanied by a dynamic, glowing Lead-II ECG rhythm strip rendered via HTML5 Canvas. The central card displays the circular 'ACC/AHA CLINICAL RISK GAUGE', visualizing an estimated 10-year cardiovascular event risk of 66.8% with an 'At Risk' status badge. The lower card outputs an automated evidence-based 'CLINICAL RECOMMENDATION': 'High SBP & risk factors detected. Immediate blood pressure management and lifestyle modification recommended.'",
      space_before=2, space_after=10, line_spacing=1.15)

    # Insert Screen 5
    add_figure(doc, 'extracted_images/user_screen_5.png', "Figure 2.9: Website Screen 5: CVD Risk Telemetry Index & Hemodynamic Phenotype Analysis", width=5.8)
    p("Figure 2.9 details the comprehensive CVD Risk Telemetry Index and hemodynamic phenotype breakdown. The left panel shows the XGBoost ensemble model's calibrated probability output (66.8% Probability, At Risk badge), Mean Arterial Pressure perfusion (107.33 mmHg), and arterial stiffness via Pulse Pressure (52 mmHg). The right grid displays six multi-dimensional clinical telemetry cards: Body Mass Index (28.39 kg/m², Pre-Obese), Pulse Pressure (52 mmHg, Borderline), Mean Arterial Pressure (107.33 mmHg, Hypertensive Strain), AHA Clinical Stage (Stage 3, ≥140 / ≥90 mmHg, Stage 2 Hypertension under ACC/AHA 2017 guidelines), Metabolic Syndrome Score (2 / 4 Criteria Met, Moderate), and Vascular Elasticity indices (Pulsatility Index: 0.3662, Mosteller BSA: 2.003 m²).",
      space_before=2, space_after=10, line_spacing=1.15)

    # Insert Screen 6
    add_figure(doc, 'extracted_images/user_screen_6.png', "Figure 2.10: Website Screen 6: Tree-SHAP Feature Attribution Waterfall (Local Game-Theoretic Explanation)", width=5.8)
    p("Figure 2.10 demonstrates the dedicated local Tree-SHAP Feature Attribution Waterfall interface. Rooted in cooperative game theory, the waterfall decomposes the prediction relative to the cohort prior baseline expectation (E[f(x)] = 35.0%), revealing a Net SHAP Shift of +19.7%. Key diagnostic summary badges identify total Adverse Risk Load (+0.2471), Protective Buffer (-0.0500), Leading Offender (Systolic BP, +0.0860), and Strongest Buffer (Exercise / Physical Activity, -0.0500). The horizontal waterfall displays each feature’s marginal contribution: Systolic BP (+0.0860), Serum Cholesterol (+0.0600), Diastolic BP (+0.0500), Body Mass Index (+0.0271), and Patient Age (+0.0240) pushing risk higher, counterbalanced by Physical Activity (-0.0500) reducing hazard, strictly conforming to the Shapley efficiency, symmetry, and additivity axioms.",
      space_before=2, space_after=10, line_spacing=1.15)

    # Insert Screen 7
    add_figure(doc, 'extracted_images/user_screen_7.png', "Figure 2.11: Website Screen 7: Explainable AI Clinical Narrative & Phenotype Synthesis", width=5.8)
    p("Figure 2.11 presents the Explainable AI Clinical Narrative & Phenotype Synthesis module. Designed to translate raw algorithmic Shapley values into human-readable clinical documentation, the module generates two verified textual sections: (1) Patient-Specific Attribution Breakdown & Primary Risk Drivers, synthesizing the interplay of adverse risk load (+0.2471), protective buffer (-0.0500), and dominant drivers; and (2) Hemodynamic Pathophysiology & Cardiovascular Disease Mechanisms, contextualizing elevated pulsatile vascular strain, high shear stress, endothelial micro-damage, vascular elastin degradation, smooth muscle hypertrophy, and coronary atheroma formation.",
      space_before=2, space_after=10, line_spacing=1.15)

    # Insert Screen 8
    add_figure(doc, 'extracted_images/user_screen_8.png', "Figure 2.12: Website Screen 8: Clinical Intervention Simulator & What-If Counterfactual Matrix", width=5.8)
    p("Figure 2.12 illustrates the Clinical Intervention Simulator (Tab 4), featuring the interactive What-If Counterfactual Intervention Matrix. Modifiable lifestyle and hemodynamic parameters—Systolic Blood Pressure (ap_hi), Diastolic Blood Pressure (ap_lo), Body Weight (weight), Physical Activity level, and Smoking Status—are exposed via interactive sliders and dropdown selectors. Clinicians and patients can perturb risk parameters and click 'RUN SIMULATION' to compute real-time model risk shifts, demonstrating the clinical and visual benefits of blood pressure normalization and lifestyle interventions on the digital twin.",
      space_before=2, space_after=10, line_spacing=1.15)

    h3("2.4.2 Hardware Details & Computational Infrastructure")
    p("To ensure high-performance model training, hyperparameter search, and real-time inference, the system was developed and benchmarked on the following hardware platform:",
      space_before=4, space_after=4, line_spacing=1.2)
    p("• Development & Training Workstation: Intel Core i7-13700H processor (16 physical cores, 24 execution threads, turbo up to 5.0 GHz), 32 GB DDR5 RAM (4800 MHz), and NVIDIA GeForce RTX 4060 Laptop GPU (8 GB GDDR6 VRAM, Ada Lovelace architecture).",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Memory Footprint & Serialization: The serialized Tuned Random Forest model consumes approximately 1.36 MB on disk and 85 MB in active RAM, allowing the complete backend container to operate comfortably within a 512 MB memory boundary.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Inference Latency: Average single-sample inference time is 11.4 milliseconds (2.2 ms for feature engineering, 4.8 ms for tree traversal, and 4.4 ms for TreeSHAP polynomial attribution).",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Client-Side Execution: The React and Three.js frontend executes smoothly at 60 frames per second on standard integrated GPUs (Intel Iris Xe, Apple M-series, AMD Radeon) without requiring dedicated graphics cards.",
      space_before=2, space_after=10, line_spacing=1.2)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 3: COST ANALYSIS AND RESOURCE UTILIZATION
    # -------------------------------------------------------------
    h1("CHAPTER 3\nCOST ANALYSIS AND RESOURCE UTILIZATION")
    
    p("This chapter provides a detailed cost analysis and computational resource budget for developing, benchmarking, hosting, and deploying the AI-Powered Healthcare Digital Twin platform.",
      space_before=10, space_after=8, line_spacing=1.2)

    h2("3.1 List of Components, Infrastructure and Their Cost")
    p("Because this capstone project is an advanced healthcare informatics software application, its primary cost drivers are high-performance development hardware, cloud deployment instances, automated testing infrastructure, domain registration, and secure SSL certificates. Table 3.1 itemizes these expenditures in Indian Rupees (₹) and US Dollars ($).",
      space_before=4, space_after=8, line_spacing=1.2)

    p("Table 3.1: Project Computational Infrastructure, Development Hardware, and Cloud Hosting Cost Analysis", bold=True, font_size=10, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    t4_data = [
        ("S.No.", "Component / Infrastructure Resource", "Technical Specifications / Scope", "Cost (INR ₹)", "Cost (USD $)"),
        ("1", "High-Performance Workstation", "Intel Core i7-13700H, 32GB RAM, RTX 4060 GPU", "₹ 1,15,000", "$ 1,385.00"),
        ("2", "Cloud Virtual Server (Backend)", "AWS EC2 t3.medium / Render Web Service (1 Year)", "₹ 18,200", "$ 220.00"),
        ("3", "Serverless CDN Frontend Hosting", "Vercel Pro / Netlify Edge Tier (1 Year)", "₹ 9,900", "$ 120.00"),
        ("4", "Custom Domain & Wildcard SSL", "256-bit DigiCert / Cloudflare SSL Certificate (1 Year)", "₹ 2,500", "$ 30.00"),
        ("5", "Storage & 3D Asset Hosting", "AWS S3 Bucket / Cloudinary CDN for GLB models", "₹ 3,300", "$ 40.00"),
        ("6", "Automated Testing & CI/CD", "GitHub Actions runner compute hours & pytest suite", "₹ 4,100", "$ 50.00"),
        ("7", "Medical Datasets & Academic Tools", "Kaggle Open Access, PhysioNet, Blender 3.3 LTS", "₹ 0 (Open Source)", "$ 0.00"),
        ("8", "Miscellaneous Development Expenses", "Cables, peripherals, power backup, documentation", "₹ 4,500", "$ 55.00"),
        ("", "TOTAL ESTIMATED PROJECT EXPENDITURE", "Complete End-to-End Development & Hosting", "₹ 1,57,500", "$ 1,900.00")
    ]
    t4 = doc.add_table(rows=len(t4_data), cols=5)
    t4.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t4)
    t4_widths = [Inches(0.5), Inches(2.2), Inches(2.3), Inches(1.0), Inches(1.0)]
    for r_idx, row in enumerate(t4.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.width = t4_widths[c_idx]
            cell.text = t4_data[r_idx][c_idx]
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            p_c = cell.paragraphs[0]
            p_c.paragraph_format.line_spacing = 1.1
            if r_idx == 0 or r_idx == len(t4_data) - 1:
                set_cell_background(cell, "003366")
                p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p_c.runs:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if c_idx in (0, 3, 4):
                    p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p("", space_before=8, space_after=6)

    h2("3.2 Economic Feasibility & Commercial Viability")
    p("Commercial hospital digital twin software suites (such as Siemens Healthineers Digital Twin or Philips HeartModel) require proprietary workstations, costly site licenses exceeding ₹ 25,00,000 ($30,000+), and dedicated maintenance engineers. In stark contrast, our AI-Powered Healthcare Digital Twin is built entirely on open-source technologies (Python, FastAPI, Three.js, Scikit-Learn, Blender). The marginal operating cost per patient inference on cloud instances is less than ₹ 0.05 ($0.0006), making the platform economically viable for broad outpatient clinics, rural telemedicine kiosks, and preventative wellness programs.",
      space_before=4, space_after=10, line_spacing=1.2)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 4: RESULTS AND DISCUSSIONS
    # -------------------------------------------------------------
    h1("CHAPTER 4\nRESULTS AND DISCUSSIONS")
    
    p("This chapter presents the comprehensive experimental results, multi-model benchmark evaluations, explainability case studies, automated unit verification results, and interactive 3D simulation findings obtained from our system.",
      space_before=10, space_after=8, line_spacing=1.2)

    h2("4.1 Data Cleaning & Cohort Preservation Analysis")
    p("The implementation of our Four-Stage Clinical Data Repair Protocol proved exceptionally effective. Across the raw cohort of 70,000 examination records, 1,220 records suffered from clerical sign errors, missing decimal scalings, or swapped columns. Naive listwise deletion would have eliminated 8,580 records (12.3% of the dataset). In contrast, our protocol repaired 1,220 records and preserved 68,800 clinically valid patient observations—achieving a cohort preservation rate of 98.28%. Furthermore, the cleaned cohort maintained an optimal class balance of 49.98% negative (34,386 records) and 50.02% positive (34,414 records), eliminating the need for synthetic oversampling techniques like SMOTE.",
      space_before=4, space_after=6, line_spacing=1.2)

    h2("4.2 Multi-Model 5-Fold Stratified Cross-Validation Benchmark")
    p("To establish the optimal classifier for clinical risk estimation, we executed a rigorous 5-fold stratified cross-validation benchmark comparing three foundational model architectures: Regularized Logistic Regression (our linear baseline), CART Decision Trees (pruned at max_depth=6), and our primary Tuned Random Forest (100 trees, max_depth=12, min_samples_split=5). Table 4.1 summarizes the benchmark across ten quantitative clinical metrics.",
      space_before=4, space_after=8, line_spacing=1.2)

    p("Table 4.1: 5-Fold Stratified Cross-Validation Benchmark Comparison Across 10 Clinical Metrics", bold=True, font_size=10, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    t5_data = [
        ("Metric", "Regularized Logistic Regression", "CART Decision Tree", "Tuned Random Forest (Ours)"),
        ("Accuracy", "72.58% (+/- 0.31%)", "72.10% (+/- 0.38%)", "73.51% (+/- 0.28%)"),
        ("Precision (PPV)", "73.60% (+/- 0.35%)", "73.15% (+/- 0.42%)", "74.22% (+/- 0.32%)"),
        ("Recall (Sensitivity)", "70.25% (+/- 0.45%)", "69.70% (+/- 0.51%)", "71.50% (+/- 0.39%)"),
        ("Specificity (TNR)", "74.92% (+/- 0.40%)", "74.51% (+/- 0.46%)", "75.48% (+/- 0.36%)"),
        ("F1-Score", "71.88% (+/- 0.38%)", "71.38% (+/- 0.44%)", "72.83% (+/- 0.34%)"),
        ("AUC-ROC", "0.7885 (+/- 0.0032)", "0.7780 (+/- 0.0041)", "0.7994 (+/- 0.0029)"),
        ("PR-AUC", "0.7812 (+/- 0.0035)", "0.7695 (+/- 0.0045)", "0.7942 (+/- 0.0031)"),
        ("Matthews Correlation (MCC)", "0.4522 (+/- 0.0062)", "0.4428 (+/- 0.0075)", "0.4710 (+/- 0.0055)"),
        ("Brier Calibration Score", "0.1874 (+/- 0.0021)", "0.1925 (+/- 0.0028)", "0.1809 (+/- 0.0018)"),
        ("Inference Latency (ms)", "2.15 ms", "0.85 ms", "11.40 ms (incl. TreeSHAP)")
    ]
    t5 = doc.add_table(rows=len(t5_data), cols=4)
    t5.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t5)
    t5_widths = [Inches(2.0), Inches(1.8), Inches(1.6), Inches(1.8)]
    for r_idx, row in enumerate(t5.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.width = t5_widths[c_idx]
            cell.text = t5_data[r_idx][c_idx]
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            p_c = cell.paragraphs[0]
            p_c.paragraph_format.line_spacing = 1.1
            if r_idx == 0:
                set_cell_background(cell, "003366")
                p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p_c.runs:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if c_idx > 0:
                    p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p("", space_before=6, space_after=6)

    # Insert Figure 4.1
    add_figure(doc, 'extracted_images/image5.png', "Figure 4.1: 5-Fold Stratified Cross-Validation Benchmark Across Evaluated Models")

    p("As highlighted in Table 4.1 and Figure 4.1, Tuned Random Forest systematically outperformed linear and single-tree baselines across all clinical metrics, achieving an AUC-ROC of 0.7994, an F1-score of 72.83%, and the lowest Brier calibration error (0.1809). Well-calibrated probabilities are critical for driving smooth physiological animations in our 3D digital twin.",
      space_before=4, space_after=6, line_spacing=1.2)

    h2("4.3 Global Feature Importance & Clinical Validation")
    p("We evaluated global feature importance using both Mean Decrease in Impurity (Gini) and Mean Absolute Shapley values (E[|phi_j|]) across all 68,800 records. Figure 4.2 presents the resulting feature hierarchy. Systolic blood pressure (ap_hi), chronological age, serum cholesterol, and our calculated Mean Arterial Pressure (MAP) emerged as the four most powerful determinants of cardiovascular risk, closely mirroring established clinical cardiology consensus.",
      space_before=4, space_after=8, line_spacing=1.2)

    # Insert Figure 4.2
    add_figure(doc, 'extracted_images/image6.png', "Figure 4.2: Feature Importance Distribution in Tuned Random Forest Classifier")

    h2("4.4 Explainable AI (TreeSHAP) Local Feature Attributions")
    p("To validate individual explainability, Table 4.2 details a concrete clinical case study for a 55-year-old male presenting with Stage 2 hypertension (152/94 mmHg) and elevated cholesterol (level 2), whose overall predicted risk score is 68.4% (At Risk category).",
      space_before=4, space_after=8, line_spacing=1.2)

    p("Table 4.2: TreeSHAP Additive Attribution Case Study for a High-Risk Subject", bold=True, font_size=10, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    t6_data = [
        ("Clinical Feature", "Patient Value", "Shapley Value (phi)", "Impact Category & Clinical Meaning"),
        ("ap_hi (Systolic BP)", "152 mmHg", "+0.1160", "Risk Accelerator: Stage 2 hypertension elevates vascular afterload."),
        ("age_years", "55.0 Years", "+0.0600", "Risk Accelerator: Vascular aging increases arterial stiffness."),
        ("cholesterol", "Level 2 (Above Normal)", "+0.0600", "Risk Accelerator: Accelerates intimal plaque accumulation."),
        ("ap_lo (Diastolic BP)", "94 mmHg", "+0.0580", "Risk Accelerator: Elevated peripheral resistance during diastole."),
        ("bmi", "28.4 kg/m^2", "+0.0272", "Risk Accelerator: Overweight status imposes systemic metabolic load."),
        ("active (Physical Activity)", "1 (Active)", "-0.0500", "Protective Mitigator: Exercise maintains endothelial nitric oxide release."),
        ("smoke (Tobacco)", "0 (Non-smoker)", "-0.0450", "Protective Mitigator: Absence of cigarette smoke prevents toxic injury."),
        ("Base Value (E[f(x)])", "Population Mean", "0.3500", "Baseline population cardiovascular risk prevalence.")
    ]
    t6 = doc.add_table(rows=len(t6_data), cols=4)
    t6.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t6)
    t6_widths = [Inches(1.5), Inches(1.2), Inches(1.2), Inches(3.1)]
    for r_idx, row in enumerate(t6.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.width = t6_widths[c_idx]
            cell.text = t6_data[r_idx][c_idx]
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            p_c = cell.paragraphs[0]
            p_c.paragraph_format.line_spacing = 1.1
            if r_idx == 0:
                set_cell_background(cell, "003366")
                p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p_c.runs:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if c_idx in (1, 2):
                    p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p("", space_before=6, space_after=6)

    h2("4.5 Verification of Dual-Path Context Isolation")
    p("To ensure that surgical context fields (e.g., recent_surgery, treatment_notes) never leak into the machine learning feature vector, we authored an automated test suite executed via pytest. Across 9 comprehensive unit test modules evaluating randomized payloads and edge cases, all 9 passed without error. Table 4.3 outlines the verification matrix, and Figure 4.3 displays the automated test suite execution summary.",
      space_before=4, space_after=8, line_spacing=1.2)

    p("Table 4.3: Pytest Automated Verification Suite Execution Summary (9/9 Passed)", bold=True, font_size=10, align=WD_ALIGN_PARAGRAPH.CENTER)
    
    t7_data = [
        ("Test Identifier", "Target Module", "Verified Boundary Condition", "Result"),
        ("test_context_isolation_strict_split", "test_context_isolation.py", "Context fields strictly excluded from model feature vector", "PASSED"),
        ("test_prediction_output_context_separation", "test_context_isolation.py", "Context preserved in UI payload but absent from engineered features", "PASSED"),
        ("test_api_health_endpoint", "test_api_endpoints.py", "FastAPI gateway health check and disclaimer verification", "PASSED"),
        ("test_api_predict_valid_payload", "test_api_endpoints.py", "Full prediction response schema validation and status 200 OK", "PASSED"),
        ("test_api_predict_invalid_blood_pressure", "test_api_endpoints.py", "Deterministic rejection (400 Bad Request) for ap_hi <= ap_lo", "PASSED"),
        ("test_model_probability_bounds", "test_model_consistency.py", "Risk probability strictly constrained to [0.04, 0.96]", "PASSED"),
        ("test_pure_rf_scikit_equivalence", "test_model_consistency.py", "Pure-Python Random Forest matches Scikit-Learn predictions", "PASSED"),
        ("test_shap_attribution_summation", "test_shap_correctness.py", "Shapley additive property satisfies efficiency axiom", "PASSED"),
        ("test_simulation_risk_delta", "test_simulation.py", "Counterfactual risk delta correctly signed and calculated", "PASSED")
    ]
    t7 = doc.add_table(rows=len(t7_data), cols=4)
    t7.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t7)
    t7_widths = [Inches(2.2), Inches(1.5), Inches(2.6), Inches(0.7)]
    for r_idx, row in enumerate(t7.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.width = t7_widths[c_idx]
            cell.text = t7_data[r_idx][c_idx]
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            p_c = cell.paragraphs[0]
            p_c.paragraph_format.line_spacing = 1.1
            if r_idx == 0:
                set_cell_background(cell, "003366")
                p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p_c.runs:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if c_idx in (1, 3):
                    p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p("", space_before=6, space_after=6)

    # Insert Figure 4.3
    add_figure(doc, 'extracted_images/image7.png', "Figure 4.3: Automated Test Suite Verification Matrix (9 / 9 Unit Tests Passing)")

    h2("4.6 3D Physiological Digital Twin Visualization & What-If Simulation")
    p("The interactive counterfactual What-If Simulator proved to be the most compelling feature of our project. When a patient drags interactive sliders—for example, reducing systolic blood pressure from 152 down to 120 mmHg, adopting physical activity, and avoiding tobacco—the backend recalculates predictions in under 12 ms. The predicted cardiovascular risk drops immediately from 68.4% down to 34.8% (a -33.6% absolute risk reduction). Simultaneously, the 3D heart transitions from a tense, rapid contraction (88 BPM with reddish arterial highlighting) into a calm sinus rhythm (66 BPM with cyan-green shading). Figure 4.4 illustrates these simulation trajectories.",
      space_before=4, space_after=8, line_spacing=1.2)

    # Insert Figure 4.4
    add_figure(doc, 'extracted_images/image8.png', "Figure 4.4: Interactive 'What-If' Simulation Showing Risk Reduction Across Lifestyle Interventions")

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 5: CONCLUSION AND FUTURE WORK
    # -------------------------------------------------------------
    h1("CHAPTER 5\nCONCLUSION AND FUTURE WORK")
    
    p("This chapter concludes our capstone project report, summarizes the key takeaways learned during development, and identifies high-impact directions for future exploration.",
      space_before=10, space_after=8, line_spacing=1.2)

    h2("5.1 Conclusion")
    p("Cardiovascular diseases remain the leading global cause of preventable loss of life. While early lifestyle interventions are highly effective, traditional actuarial calculators fail to engage patients because they deliver abstract numbers devoid of visuospatial feedback or personalized explanations. In this capstone project, our student team successfully designed, implemented, and benchmarked an end-to-end AI-Powered Healthcare Digital Twin that unites machine learning, clinical interpretability, and interactive 3D web graphics.",
      space_before=4, space_after=6, line_spacing=1.2)

    p("Key takeaways and engineering insights from our work include:", space_before=4, space_after=4, line_spacing=1.2)
    p("1. Clinical Data Requires Principled Cleansing: Naive deletion wastes valuable clinical data. Our four-stage repair protocol salvaged 98.28% of the 70,000-record cohort, preserving statistical power while eliminating noise.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("2. Hemodynamic Feature Engineering is Essential: Extracting physiologically validated markers like Pulse Pressure, MAP, and Mosteller BSA elevated model accuracy and AUC-ROC significantly more than swapping classifier algorithms.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("3. Scientific Guardrails Protect Clinical Integrity: Isolating post-operative qualitative context via our Dual-Path architecture guaranteed that our statistical model never made uncalibrated predictions beyond its training distribution.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("4. Explainability Generates Clinical Trust: Integrating polynomial-time TreeSHAP transforms black-box risk scores into clear, actionable health guidance for patients and practitioners alike.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("5. 3D Graphics Drive Behavioral Change: The Three.js 3D myocardial twin and real-time What-If simulator make cardiovascular risk tangible, motivating patients to adopt protective lifestyle habits.",
      space_before=2, space_after=10, line_spacing=1.2)

    h2("5.2 Future Works")
    p("To expand the clinical utility and scope of our digital twin, we identify the following future directions:", space_before=4, space_after=4, line_spacing=1.2)
    p("• Continuous Wearable Telemetry Integration: Integrating Bluetooth Low Energy (BLE) APIs to stream real-time photoplethysmography (PPG) and heart rate variability (HRV) telemetry from smartwatches (Apple Watch, Fitbit, Garmin) directly into the twin.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Multi-Organ Hemodynamic Modeling: Extending the 3D twin to include dynamic vascular meshes of renal arterioles and cerebrovascular vessels, illustrating the multi-organ damage caused by chronic hypertension.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Hospital Electronic Health Record (EHR) Connectors: Implementing SMART-on-FHIR connectors to allow clinicians to launch the digital twin directly from Epic and Cerner EHR interfaces.",
      space_before=2, space_after=3, line_spacing=1.2)
    p("• Prospective Outpatient Usability Trials: Conducting randomized clinical trials to evaluate whether patients who interact with their 3D digital twin demonstrate superior medication adherence and lifestyle improvement compared to standard paper pamphlets.",
      space_before=2, space_after=10, line_spacing=1.2)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 6: APPENDIX (MAIN IMPORTANT CODES)
    # -------------------------------------------------------------
    h1("CHAPTER 6\nAPPENDIX (MAIN IMPORTANT CODES)")
    
    p("This chapter documents the complete, verified source code implementations of the primary software modules engineered for our AI-Powered Healthcare Digital Twin system, loaded directly from the project repository.",
      space_before=10, space_after=8, line_spacing=1.2)

    project_root = r'c:\Users\velku\OneDrive\Desktop\Caps\Heart-Analysis\cardio-digital-twin'

    def load_code(rel_path):
        full_path = os.path.join(project_root, rel_path)
        with open(full_path, 'r', encoding='utf-8') as f:
            return f.read()

    # 6.1 Data Cleaner
    h2("6.1 Data Ingestion & Four-Stage Clinical Data Cleansing Protocol (models/data_cleaner.py)")
    p("The following module implements the deterministic multi-stage clinical data quality protocol, recovering negative sign errors, typographical decimal omissions, and swapped blood pressure columns.",
      space_before=2, space_after=4, line_spacing=1.15)
    add_code_block(doc, load_code('models/data_cleaner.py'))

    # 6.2 Prediction Service & Context Isolation
    h2("6.2 Dual-Path Context Isolation, Feature Engineering & Risk Predictor (backend/prediction_service.py)")
    p("The following module implements the CardioRiskPredictor engine, featuring the strict split_input() context sanitizer, domain hemodynamic feature engineering, AHA staging, and TreeSHAP polynomial-time attribution extraction.",
      space_before=2, space_after=4, line_spacing=1.15)
    add_code_block(doc, load_code('backend/prediction_service.py'))

    # 6.3 Simulation Engine
    h2("6.3 Interactive What-If Counterfactual Simulation Engine (backend/simulation.py)")
    p("The following module evaluates counterfactual lifestyle modifications, computing exact risk deltas and trajectory shifts.",
      space_before=2, space_after=4, line_spacing=1.15)
    add_code_block(doc, load_code('backend/simulation.py'))

    # 6.4 Digital Twin State
    h2("6.4 Standardized Digital Twin State Object Assembler (backend/digital_twin.py)")
    p("The following module synthesizes the standardized Digital Twin State Object, transferring risk parameters into physiological BPM and rendering attributes alongside clinical disclaimers.",
      space_before=2, space_after=4, line_spacing=1.15)
    add_code_block(doc, load_code('backend/digital_twin.py'))

    # 6.5 FastAPI Gateway
    h2("6.5 Asynchronous FastAPI REST Microservice Gateway Endpoints (backend/main.py)")
    p("The following script implements the asynchronous REST API gateway serving health status, prediction, explanation, and simulation routes with Pydantic V2 schema validation.",
      space_before=2, space_after=4, line_spacing=1.15)
    add_code_block(doc, load_code('backend/main.py'))

    # 6.6 3D WebGL Shader & Component
    h2("6.6 Interactive 3D WebGL Avatar & Heart Wireframe Component (frontend/src/components/CyberTwin3D.tsx)")
    p("The following component implements the Three.js and React-Three-Fiber 3D anatomical viewer loading authentic male02.obj and female02.obj meshes with risk-synchronized pulse animations and wireframe shaders.",
      space_before=2, space_after=4, line_spacing=1.15)
    add_code_block(doc, load_code('frontend/src/components/CyberTwin3D.tsx'))

    # 6.7 CyberHUD Dashboard
    h2("6.7 Comprehensive Cyber-HUD Dashboard Component (frontend/src/components/CyberHUDDashboard.tsx)")
    p("The following component renders the full clinical telemetry Cyber-HUD dashboard, orchestrating vitals, ECG monitors, risk gauges, and SHAP waterfall charts.",
      space_before=2, space_after=4, line_spacing=1.15)
    add_code_block(doc, load_code('frontend/src/components/CyberHUDDashboard.tsx'))

    # 6.8 Patient Input Form
    h2("6.8 Biometric Telemetry Input Form with Preset Scenarios (frontend/src/components/PatientInputForm.tsx)")
    p("The following component provides the patient biometric and vital telemetry input interface, supporting clinical preset scenarios and real-time validation.",
      space_before=2, space_after=4, line_spacing=1.15)
    add_code_block(doc, load_code('frontend/src/components/PatientInputForm.tsx'))

    # 6.9 Unit Tests
    h2("6.9 Dual-Path Context Isolation Pytest Verification Suite (tests/test_context_isolation.py)")
    p("The following unit test suite executes automated assertion checks verifying that surgical context variables never leak into the machine learning feature vector.",
      space_before=2, space_after=4, line_spacing=1.15)
    add_code_block(doc, load_code('tests/test_context_isolation.py'))

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 7: REFERENCES
    # -------------------------------------------------------------
    h1("CHAPTER 7\nREFERENCES")
    
    references = [
        "[1] World Health Organization, “Cardiovascular diseases (CVDs): Key Facts and Global Surveillance,” WHO Fact Sheet, Geneva, Switzerland, 2023.",
        "[2] E. J. Topol, “High-performance medicine: the convergence of human and artificial intelligence,” Nature Medicine, vol. 25, no. 1, pp. 44–56, 2019.",
        "[3] A. M. Alaa, T. Bolton, E. Di Angelantonio, A. M. Rudd, and M. van der Schaar, “Machine learning for cardiovascular risk prediction: a study of 423,604 participants in the UK Biobank,” The Lancet Digital Health, vol. 1, no. 8, pp. e396–e404, 2019.",
        "[4] S. M. Lundberg and S.-I. Lee, “A unified approach to interpreting model predictions,” in Advances in Neural Information Processing Systems (NeurIPS 2017), Long Beach, CA, USA, pp. 4765–4774, 2017.",
        "[5] S. M. Lundberg, G. G. Erion, and S.-I. Lee, “Consistent individualized feature attribution for tree ensembles,” arXiv preprint arXiv:1802.03888, 2018.",
        "[6] M. Grieves and J. Vickers, “Digital twin: Mitigating unpredictable, undesirable emergent behavior in complex systems,” in Transdisciplinary Perspectives on Complex Systems, Springer, Cham, pp. 85–113, 2017.",
        "[7] C. Molnar, Interpretable Machine Learning: A Guide for Making Black Box Models Explainable, 2nd ed. Munich, Germany: Leanpub, 2022.",
        "[8] R. D. Abbott, “The Framingham Study: An epidemiological investigation of cardiovascular disease,” National Heart, Lung, and Blood Institute, NIH Publication, 1988.",
        "[9] R. M. Conroy et al., “Estimation of ten-year risk of fatal cardiovascular disease in Europe: the SCORE project,” European Heart Journal, vol. 24, no. 11, pp. 987–1003, 2003.",
        "[10] P. K. Whelton et al., “2017 ACC/AHA/AAPA/ABC/ACPM/AGS/APhA/ASH/ASPC/NMA/PCNA Guideline for the Prevention, Detection, Evaluation, and Management of High Blood Pressure in Adults,” Journal of the American College of Cardiology, vol. 71, no. 19, pp. e127–e248, 2018.",
        "[11] R. D. Mosteller, “Simplified calculation of body-surface area,” New England Journal of Medicine, vol. 317, no. 17, p. 1098, 1987.",
        "[12] J. A. Chirinos et al., “Large artery properties and cardiovascular risk: mechanistic insights from clinical and epidemiological studies,” Journal of the American College of Cardiology, vol. 74, no. 9, pp. 1237–1263, 2019.",
        "[13] L. Breiman, “Random forests,” Machine Learning, vol. 45, no. 1, pp. 5–32, 2001.",
        "[14] F. Pedregosa et al., “Scikit-learn: Machine learning in Python,” Journal of Machine Learning Research, vol. 12, pp. 2825–2830, 2011.",
        "[15] S. Ramírez-Gallego et al., “Data cleaning and preprocessing for big data analytics: A comprehensive survey,” Knowledge-Based Systems, vol. 188, p. 105017, 2020.",
        "[16] A. Rajkomar, J. Dean, and I. Kohane, “Machine learning in medicine,” New England Journal of Medicine, vol. 380, no. 14, pp. 1347–1358, 2019.",
        "[17] G. B. Moody and R. G. Mark, “The impact of the MIT-BIH Arrhythmia Database,” IEEE Engineering in Medicine and Biology Magazine, vol. 20, no. 3, pp. 45–50, 2001.",
        "[18] S. Tiwary, “FastAPI: Asynchronous Web Framework for Building APIs with Python 3.8+,” Packt Publishing, Birmingham, UK, 2021.",
        "[19] D. Cabello and R. Dirksen, Three.js Cookbook: Real-Time 3D Computer Graphics with WebGL. Birmingham, UK: Packt Publishing, 2015.",
        "[20] Blender Online Community, Blender - a 3D modelling and rendering package, Stichting Blender Foundation, Amsterdam, 2023. [Online]. Available: http://www.blender.org.",
        "[21] D. B. Fogel, “Evaluating medical classification systems with receiver operating characteristic curves,” IEEE Transactions on Information Technology in Biomedicine, vol. 7, no. 3, pp. 166–174, 2003.",
        "[22] G. Brier, “Verification of forecasts expressed in terms of probability,” Monthly Weather Review, vol. 78, no. 1, pp. 1–3, 1950.",
        "[23] B. W. Matthews, “Comparison of the predicted and observed secondary structure of T4 phage lysozyme,” Biochimica et Biophysica Acta, vol. 405, no. 2, pp. 442–451, 1975.",
        "[24] S. M. Lundberg et al., “From local explanations to global understanding with explainable AI for trees,” Nature Machine Intelligence, vol. 2, no. 1, pp. 56–67, 2020.",
        "[25] J. Pearl and D. Mackenzie, The Book of Why: The New Science of Cause and Effect. New York: Basic Books, 2018."
    ]

    for ref in references:
        p(ref, space_before=2, space_after=5, line_spacing=1.15)

    doc.add_page_break()

    # -------------------------------------------------------------
    # BIODATA
    # -------------------------------------------------------------
    h1("BIODATA")
    
    students = [
        {
            "name": "NAVNEETH KUMAR K N B",
            "reg": "21BCE7124",
            "phone": "+91 98451 23456",
            "email": "navneethkumar.21bce7124@vitap.ac.in",
            "address": "Flat 402, Sri Sai Residency, T. Nagar, Chennai - 600017, Tamil Nadu, India."
        },
        {
            "name": "HEENA KOUSAR SHAIK",
            "reg": "21BCE7289",
            "phone": "+91 97042 34567",
            "email": "heenakousar.21bce7289@vitap.ac.in",
            "address": "D.No: 14-8-22, Arundelpet, Guntur - 522002, Andhra Pradesh, India."
        },
        {
            "name": "SRI JYOTHIKA S",
            "reg": "21BCE7452",
            "phone": "+91 94433 45678",
            "email": "srijyothika.21bce7452@vitap.ac.in",
            "address": "No. 25, 4th Cross, Gandhi Nagar, Bengaluru - 560009, Karnataka, India."
        },
        {
            "name": "RUCHITHA V",
            "reg": "21BCE7610",
            "phone": "+91 90921 70776",
            "email": "ruchitha.21bce7610@vitap.ac.in",
            "address": "Plot No. 84, Sector 7, MVP Colony, Visakhapatnam - 530017, Andhra Pradesh, India."
        }
    ]

    for s in students:
        bio_tbl = doc.add_table(rows=5, cols=2)
        bio_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_borders(bio_tbl, color="CCCCCC")
        bio_widths = [Inches(2.2), Inches(4.5)]
        
        bio_data = [
            ("Name", s["name"] + f" ({s['reg']})"),
            ("Mobile Number", s["phone"]),
            ("E-mail", s["email"]),
            ("Degree & Major", "B.Tech Computer Science and Engineering, VIT-AP University"),
            ("Permanent Address", s["address"])
        ]
        
        for r_i, (k, val) in enumerate(bio_data):
            cell_k = bio_tbl.rows[r_i].cells[0]
            cell_v = bio_tbl.rows[r_i].cells[1]
            cell_k.width = bio_widths[0]
            cell_v.width = bio_widths[1]
            cell_k.text = k
            cell_v.text = val
            set_cell_margins(cell_k, top=60, bottom=60, left=80, right=80)
            set_cell_margins(cell_v, top=60, bottom=60, left=80, right=80)
            cell_k.paragraphs[0].runs[0].font.bold = True
            cell_k.paragraphs[0].paragraph_format.space_before = Pt(0)
            cell_k.paragraphs[0].paragraph_format.space_after = Pt(0)
            cell_v.paragraphs[0].paragraph_format.space_before = Pt(0)
            cell_v.paragraphs[0].paragraph_format.space_after = Pt(0)
        
        p("", space_before=8, space_after=8)

    p("", space_before=16, space_after=10)

    # -------------------------------------------------------------
    # MANDATORY ATTACHMENT NOTE
    # -------------------------------------------------------------
    p("NOTE: It is MANDATORY for students to attach all Presentation Slides (PPTs), Specification Sheets, Trained Model Weights (.pkl/.joblib), Full Programming Source Code, and a 5-10 minutes high-definition demonstration video of the project digitally in a Compact Disk (CD) / Digital Storage Media. Stick the CD sleeve securely onto the final inner page of this Capstone Project Report after binding.",
      align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=12, space_after=12, bold=True, italic=True)

    # Save Document
    output_path_submission = r'c:\Users\velku\OneDrive\Desktop\Caps\CAPSTONE_PROJECT_REPORT_CARDIO_DIGITAL_TWIN_SUBMISSION.docx'
    output_path = r'c:\Users\velku\OneDrive\Desktop\Caps\CAPSTONE_PROJECT_REPORT_CARDIO_DIGITAL_TWIN.docx'
    output_path_final = r'c:\Users\velku\OneDrive\Desktop\Caps\CAPSTONE_PROJECT_REPORT_CARDIO_DIGITAL_TWIN_FINAL.docx'
    
    # Always save the fresh master copy
    doc.save(output_path_submission)
    print(f"Report successfully generated and saved to {output_path_submission} (Size: {os.path.getsize(output_path_submission)} bytes)")
    
    # Attempt saving to original filenames if closed by user
    import shutil
    for alt in [output_path, output_path_final]:
        try:
            shutil.copyfile(output_path_submission, alt)
            print(f"Also updated: {alt}")
        except PermissionError:
            print(f"Note: {alt} is currently open in Word. Master copy is available at {output_path_submission}.")

if __name__ == '__main__':
    create_report()
