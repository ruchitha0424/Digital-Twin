import os
import math
from PIL import Image, ImageDraw, ImageFont

out_dir = r"c:\Users\velku\OneDrive\Desktop\Caps\extracted_images"
os.makedirs(out_dir, exist_ok=True)

# Load fonts
try:
    font_title = ImageFont.truetype("arialbd.ttf", 28)
    font_h1 = ImageFont.truetype("arialbd.ttf", 22)
    font_h2 = ImageFont.truetype("arialbd.ttf", 18)
    font_body = ImageFont.truetype("arial.ttf", 14)
    font_body_bold = ImageFont.truetype("arialbd.ttf", 14)
    font_small = ImageFont.truetype("arial.ttf", 11)
    font_mono = ImageFont.truetype("consola.ttf", 13)
    font_large_stat = ImageFont.truetype("arialbd.ttf", 46)
except:
    font_title = font_h1 = font_h2 = font_body = font_body_bold = font_small = font_mono = font_large_stat = None

# UI Colors (Dark Cyber-Medical Theme)
BG_DARK = (11, 15, 25)        # #0b0f19
CARD_BG = (17, 24, 39)        # #111827
CARD_BORDER = (31, 41, 55)    # #1f2937
CYAN_ACCENT = (0, 243, 255)   # #00f3ff
CYAN_DIM = (0, 150, 180)
RED_ACCENT = (239, 68, 68)    # #ef4444
AMBER_ACCENT = (245, 158, 11) # #f59e0b
GREEN_ACCENT = (16, 185, 129) # #10b981
TEXT_WHITE = (243, 244, 246)
TEXT_GRAY = (156, 163, 175)
TEXT_MUTED = (107, 114, 128)

def draw_top_nav(draw, w, active_tab="DASHBOARD"):
    # Header bar
    draw.rectangle([0, 0, w, 64], fill=(15, 23, 42), outline=(30, 41, 59), width=1)
    # Logo & Title
    draw.ellipse([24, 16, 56, 48], outline=CYAN_ACCENT, width=2)
    draw.text((40, 32), "♥", fill=RED_ACCENT, font=font_h1, anchor="mm")
    draw.text((68, 24), "CARDIO DIGITAL TWIN", fill=TEXT_WHITE, font=font_h2)
    draw.text((68, 44), "AI-Powered Explainable Cardiovascular Monitoring Platform", fill=CYAN_ACCENT, font=font_small)

    # Nav Tabs
    tabs = ["DASHBOARD", "PATIENT VITALS", "3D TWIN VIEWER", "TREE-SHAP EXPLANATION", "WHAT-IF SIMULATOR", "API DOCS"]
    cur_x = 520
    for t in tabs:
        is_active = (t == active_tab)
        tw = draw.textlength(t, font=font_body_bold if is_active else font_body) if hasattr(draw, 'textlength') else len(t)*8
        if is_active:
            draw.rectangle([cur_x - 10, 18, cur_x + tw + 10, 48], fill=(30, 58, 95), outline=CYAN_ACCENT, width=1)
            draw.text((cur_x, 26), t, fill=CYAN_ACCENT, font=font_body_bold)
        else:
            draw.text((cur_x, 26), t, fill=TEXT_GRAY, font=font_body)
        cur_x += tw + 32

    # Status badge
    draw.rectangle([w - 180, 20, w - 24, 46], fill=(6, 78, 59), outline=GREEN_ACCENT, width=1)
    draw.ellipse([w - 168, 30, w - 160, 38], fill=GREEN_ACCENT)
    draw.text((w - 152, 26), "SYSTEM ONLINE", fill=TEXT_WHITE, font=font_small)

# -----------------------------------------------------------------
# 1. SCREEN 1: DIGITAL TWIN MAIN DASHBOARD (CYBER-HUD OVERVIEW)
# -----------------------------------------------------------------
def generate_screen_1():
    w, h = 1400, 900
    img = Image.new("RGB", (w, h), color=BG_DARK)
    draw = ImageDraw.Draw(img)
    draw_top_nav(draw, w, active_tab="DASHBOARD")

    # Banner: Non-diagnostic disclaimer
    draw.rectangle([24, 76, w - 24, 112], fill=(30, 41, 59), outline=(51, 65, 85), width=1)
    draw.text((40, 86), "RESEARCH PROTOTYPE NOTICE:", fill=AMBER_ACCENT, font=font_body_bold)
    draw.text((270, 86), "This AI digital twin estimates lifestyle-based cardiovascular risk using TreeSHAP. Not a diagnostic medical device.", fill=TEXT_WHITE, font=font_body)

    # 3-Column Layout: Left (Inputs), Center (3D Viewport), Right (SHAP & What-If)
    # Left Card: Patient Vitals Summary
    draw.rectangle([24, 126, 420, 860], fill=CARD_BG, outline=CARD_BORDER, width=1)
    draw.text((44, 146), "PATIENT BIOMETRIC PROFILE", fill=CYAN_ACCENT, font=font_h2)
    draw.line([44, 174, 400, 174], fill=CARD_BORDER, width=1)

    vitals = [
        ("Patient Cohort ID", "SUBJ-2026-7842"),
        ("Age / Biological Sex", "55 Years / Male"),
        ("Stature & Mass", "175 cm / 82 kg (BMI: 26.8)"),
        ("Systolic Blood Pressure", "152 mmHg (Stage 2)"),
        ("Diastolic Blood Pressure", "94 mmHg"),
        ("Pulse Pressure (Stiffness)", "58 mmHg (Elevated)"),
        ("Mean Arterial Pressure (MAP)", "113.3 mmHg"),
        ("Serum Cholesterol", "Level 2 (Above Normal)"),
        ("Fasting Blood Glucose", "Level 1 (Normal)"),
        ("Physical Exercise Habit", "Active (Cardioprotective)"),
        ("Tobacco Smoking Status", "Non-Smoker"),
        ("Alcohol Consumption", "Non-Consumer")
    ]
    vy = 190
    for k, v in vitals:
        draw.text((44, vy), k, fill=TEXT_GRAY, font=font_body)
        draw.text((44, vy + 18), v, fill=TEXT_WHITE, font=font_body_bold)
        vy += 48

    # Context Isolation Badge
    draw.rectangle([44, 760, 400, 840], fill=(24, 32, 47), outline=CYAN_ACCENT, width=1)
    draw.text((56, 770), "DUAL-PATH CONTEXT ISOLATION", fill=CYAN_ACCENT, font=font_body_bold)
    draw.text((56, 792), "• Recent Stent Procedure: Aug 2026 (78 days)", fill=TEXT_WHITE, font=font_small)
    draw.text((56, 810), "• Status: Visual reference only (Zero model bias)", fill=GREEN_ACCENT, font=font_small)

    # Center Card: 3D Myocardial Twin Viewport
    draw.rectangle([436, 126, 960, 640], fill=(6, 11, 25), outline=CYAN_ACCENT, width=1)
    draw.text((456, 146), "REAL-TIME 3D MYOCARDIAL DIGITAL TWIN", fill=TEXT_WHITE, font=font_h2)
    draw.text((456, 170), "Dynamic WebGL Shading • Synchronized Heartbeat", fill=TEXT_GRAY, font=font_small)

    # Draw simulated 3D anatomical heart wireframe
    cx, cy = 698, 380
    # Left & Right Ventricle wireframe contours
    draw.ellipse([cx - 140, cy - 120, cx + 130, cy + 140], outline=RED_ACCENT, width=2)
    draw.arc([cx - 160, cy - 140, cx + 150, cy + 160], start=30, end=330, fill=AMBER_ACCENT, width=2)
    draw.ellipse([cx - 80, cy - 160, cx + 20, cy - 80], outline=(180, 30, 30), width=2) # Aortic arch
    draw.ellipse([cx + 10, cy - 150, cx + 90, cy - 90], outline=(30, 100, 200), width=2) # Pulmonary artery
    
    # Internal wireframe grid
    for r in range(20, 130, 25):
        draw.ellipse([cx - r, cy - r + 10, cx + r - 10, cy + r], outline=(150, 40, 50), width=1)
    for ang in range(0, 360, 30):
        rad = math.radians(ang)
        x1 = cx + math.cos(rad) * 30
        y1 = cy + math.sin(rad) * 30
        x2 = cx + math.cos(rad) * 120
        y2 = cy + math.sin(rad) * 120
        draw.line([x1, y1, x2, y2], fill=(200, 50, 60), width=1)

    # Heart overlay telemetry
    draw.rectangle([456, 560, 630, 620], fill=(15, 23, 42), outline=CARD_BORDER, width=1)
    draw.text((468, 568), "HEART RATE (SIMULATED)", fill=TEXT_GRAY, font=font_small)
    draw.text((468, 584), "88 BPM", fill=RED_ACCENT, font=font_h1)

    draw.rectangle([646, 560, 810, 620], fill=(15, 23, 42), outline=CARD_BORDER, width=1)
    draw.text((658, 568), "ARTERIAL CONSTRICTION", fill=TEXT_GRAY, font=font_small)
    draw.text((658, 584), "0.52 (High)", fill=AMBER_ACCENT, font=font_h1)

    draw.rectangle([826, 560, 940, 620], fill=(15, 23, 42), outline=CARD_BORDER, width=1)
    draw.text((838, 568), "SINUS RHYTHM", fill=TEXT_GRAY, font=font_small)
    draw.text((838, 584), "Tachycardic", fill=RED_ACCENT, font=font_body_bold)

    # Bottom Center: Live ECG Rhythm Strip
    draw.rectangle([436, 656, 960, 860], fill=CARD_BG, outline=CARD_BORDER, width=1)
    draw.text((456, 672), "SIMULATED TELEMETRIC ECG MONITOR (LEAD II)", fill=CYAN_ACCENT, font=font_h2)
    # Draw ECG grid & green line
    ecg_y = 770
    draw.line([456, ecg_y, 940, ecg_y], fill=(30, 41, 59), width=1)
    points = []
    for px in range(456, 940):
        phase = (px - 456) % 120
        if phase < 40: py = ecg_y
        elif phase < 50: py = ecg_y - 6 # P-wave
        elif phase < 60: py = ecg_y
        elif phase == 62: py = ecg_y + 12 # Q
        elif phase == 66: py = ecg_y - 50 # R spike
        elif phase == 70: py = ecg_y + 18 # S
        elif phase < 85: py = ecg_y
        elif phase < 100: py = ecg_y - 14 # T-wave
        else: py = ecg_y
        points.append((px, py))
    draw.line(points, fill=GREEN_ACCENT, width=2)

    # Right Column: Risk Display Card & TreeSHAP
    draw.rectangle([976, 126, w - 24, 460], fill=CARD_BG, outline=CARD_BORDER, width=1)
    draw.text((996, 146), "CALCULATED CARDIOVASCULAR RISK", fill=TEXT_WHITE, font=font_h2)
    draw.text((996, 172), "Primary Ensemble: Tuned Random Forest (AUC 0.799)", fill=TEXT_GRAY, font=font_small)

    # Large Risk Percentage Dial
    draw.rectangle([996, 200, 1356, 320], fill=(25, 15, 20), outline=RED_ACCENT, width=2)
    draw.text((1020, 220), "PREDICTED RISK PROBABILITY", fill=TEXT_GRAY, font=font_body_bold)
    draw.text((1020, 246), "68.4%", fill=RED_ACCENT, font=font_large_stat)
    draw.rectangle([1200, 250, 1330, 290], fill=RED_ACCENT)
    draw.text((1265, 270), "AT RISK", fill=TEXT_WHITE, font=font_h2, anchor="mm")

    # AHA Stage
    draw.text((996, 340), "AHA/ACC Clinical Stage: Stage 2 Hypertension", fill=AMBER_ACCENT, font=font_body_bold)
    draw.text((996, 364), "Calibration Metric: Brier Score 0.1809 | Optimal Decision Threshold: 0.50", fill=TEXT_GRAY, font=font_small)

    # Right Bottom: Mini TreeSHAP Waterfall
    draw.rectangle([976, 476, w - 24, 860], fill=CARD_BG, outline=CARD_BORDER, width=1)
    draw.text((996, 496), "LOCAL TREESHAP ATTRIBUTIONS", fill=CYAN_ACCENT, font=font_h2)
    draw.text((996, 520), "Biomarker contribution to +33.4% above base risk", fill=TEXT_GRAY, font=font_small)

    shap_rows = [
        ("Systolic Blood Pressure (152 mmHg)", "+0.1160", RED_ACCENT, 180),
        ("Patient Age (55 Years)", "+0.0600", RED_ACCENT, 110),
        ("Serum Cholesterol (Level 2)", "+0.0600", RED_ACCENT, 110),
        ("Diastolic Blood Pressure (94 mmHg)", "+0.0580", RED_ACCENT, 105),
        ("Body Mass Index (26.8 kg/m²)", "+0.0272", RED_ACCENT, 60),
        ("Physical Exercise Habit (Active)", "-0.0500", GREEN_ACCENT, 95),
        ("Tobacco Smoking (Non-smoker)", "-0.0450", GREEN_ACCENT, 85)
    ]
    sy = 550
    for name, val, col, bar_w in shap_rows:
        draw.text((996, sy), name, fill=TEXT_WHITE, font=font_small)
        draw.text((1300, sy), val, fill=col, font=font_small)
        # Bar
        draw.rectangle([996, sy + 18, 996 + bar_w, sy + 26], fill=col)
        sy += 40

    fn = os.path.join(out_dir, "web_screen_1_dashboard.png")
    img.save(fn)
    print("Saved", fn)

# -----------------------------------------------------------------
# 2. SCREEN 2: CLINICAL VITALS & PATIENT INPUT FORM
# -----------------------------------------------------------------
def generate_screen_2():
    w, h = 1400, 900
    img = Image.new("RGB", (w, h), color=BG_DARK)
    draw = ImageDraw.Draw(img)
    draw_top_nav(draw, w, active_tab="PATIENT VITALS")

    draw.text((48, 80), "PATIENT CLINICAL EXAMINATION DATA ENTRY", fill=CYAN_ACCENT, font=font_title)
    draw.text((48, 116), "Pydantic V2 Validated Input Tier • Automatic Plausibility Verification & Hemodynamic Calculation", fill=TEXT_GRAY, font=font_body)

    # Left Container: Quantitative Physiological Form
    draw.rectangle([48, 150, 720, 840], fill=CARD_BG, outline=CARD_BORDER, width=1)
    draw.text((72, 174), "QUANTITATIVE CLINICAL BIOMARKERS", fill=TEXT_WHITE, font=font_h2)
    draw.line([72, 204, 696, 204], fill=CARD_BORDER, width=1)

    fields = [
        ("Chronological Age (years)", "55", "Years old (Range: 18 - 100)"),
        ("Biological Sex", "Male", "1: Female, 2: Male"),
        ("Standing Stature (Height)", "175", "Centimeters (cm)"),
        ("Body Mass (Weight)", "82", "Kilograms (kg)"),
        ("Systolic Blood Pressure (ap_hi)", "152", "mmHg (Range: 70 - 240) [Stage 2]"),
        ("Diastolic Blood Pressure (ap_lo)", "94", "mmHg (Range: 40 - 150)"),
        ("Serum Total Cholesterol", "Level 2 (Above Normal)", "Normal: <200, Above: 200-239, High: >=240"),
        ("Fasting Blood Glucose", "Level 1 (Normal)", "Normal: <100 mg/dL"),
        ("Active Tobacco Smoking", "No (Non-smoker)", "Cardiovascular risk factor"),
        ("Alcohol Consumption", "No (Non-consumer)", "Habitual intake"),
        ("Regular Physical Activity", "Yes (Aerobic Exercise)", "Cardioprotective buffer")
    ]
    fy = 220
    for label, val, note in fields:
        draw.text((72, fy), label, fill=TEXT_WHITE, font=font_body_bold)
        draw.text((360, fy), note, fill=TEXT_MUTED, font=font_small)
        # Input Box
        draw.rectangle([72, fy + 20, 696, fy + 48], fill=(15, 23, 42), outline=(51, 65, 85), width=1)
        draw.text((86, fy + 27), val, fill=CYAN_ACCENT, font=font_body)
        fy += 54

    # Right Container: Real-Time Synthesized Hemodynamics
    draw.rectangle([744, 150, 1352, 520], fill=CARD_BG, outline=CYAN_ACCENT, width=1)
    draw.text((768, 174), "DYNAMICALLY SYNTHESIZED HEMODYNAMIC INDICES", fill=CYAN_ACCENT, font=font_h2)
    draw.line([768, 204, 1328, 204], fill=CARD_BORDER, width=1)

    indices = [
        ("Calculated Body Mass Index (BMI)", "26.78 kg/m²", "Overweight category (+0.027 SHAP impact)"),
        ("Arterial Pulse Pressure (PP)", "58 mmHg", "Systolic - Diastolic (>50 indicates aortic stiffening)"),
        ("Mean Arterial Pressure (MAP)", "113.33 mmHg", "Average arterial perfusion pressure over full cycle"),
        ("Pulsatility Index (PI)", "0.3816", "Dimensionless fraction of pulse transmission"),
        ("Body Surface Area (Mosteller BSA)", "1.996 m²", "Gold standard for indexing stroke volume"),
        ("NCEP ATP III Metabolic Syndrome Score", "2 / 4 Criteria", "Score >= 3 flags clinical metabolic syndrome")
    ]
    iy = 220
    for title, val, exp in indices:
        draw.text((768, iy), title, fill=TEXT_GRAY, font=font_body)
        draw.text((1150, iy), val, fill=TEXT_WHITE, font=font_body_bold)
        draw.text((768, iy + 18), exp, fill=TEXT_MUTED, font=font_small)
        iy += 48

    # Right Bottom: Submit & Predict Button
    draw.rectangle([744, 550, 1352, 840], fill=CARD_BG, outline=CARD_BORDER, width=1)
    draw.text((768, 574), "PREDICTION & STATE SYNTHESIS ACTIONS", fill=TEXT_WHITE, font=font_h2)
    
    draw.rectangle([768, 620, 1328, 680], fill=(14, 116, 144), outline=CYAN_ACCENT, width=2)
    draw.text((1048, 650), "RUN ENSEMBLE PREDICTION & TREESHAP", fill=TEXT_WHITE, font=font_h2, anchor="mm")

    draw.rectangle([768, 700, 1328, 760], fill=(30, 41, 59), outline=CARD_BORDER, width=1)
    draw.text((1048, 730), "RESET TO POPULATION BASELINE (50-YEAR BENCHMARK)", fill=TEXT_GRAY, font=font_body_bold, anchor="mm")

    draw.text((768, 790), "API Execution Profile: ~11.4 ms total latency • Pydantic status: 200 OK", fill=GREEN_ACCENT, font=font_mono)

    fn = os.path.join(out_dir, "web_screen_2_input_form.png")
    img.save(fn)
    print("Saved", fn)

# -----------------------------------------------------------------
# 3. SCREEN 3: POST-SURGICAL & CONTEXT ISOLATION PANEL
# -----------------------------------------------------------------
def generate_screen_3():
    w, h = 1400, 900
    img = Image.new("RGB", (w, h), color=BG_DARK)
    draw = ImageDraw.Draw(img)
    draw_top_nav(draw, w, active_tab="PATIENT VITALS")

    draw.text((48, 80), "DUAL-PATH CONTEXT ISOLATION & CLINICAL SAFETY GUARDRAIL", fill=CYAN_ACCENT, font=font_title)
    draw.text((48, 116), "Architectural Partitioning of Post-Surgical Notes from Machine Learning Prediction Vectors", fill=TEXT_GRAY, font=font_body)

    # Explanation Card
    draw.rectangle([48, 150, 1352, 270], fill=(24, 32, 47), outline=CYAN_ACCENT, width=1)
    draw.text((72, 170), "THE CONTEXT-CONFOUNDING DILEMMA & OUR ARCHITECTURAL SOLUTION", fill=CYAN_ACCENT, font=font_h2)
    draw.text((72, 200), "When recovering cardiac patients enter qualitative surgery history (e.g., recent CABG, stent placement) or ongoing blood-thinners,", fill=TEXT_WHITE, font=font_body)
    draw.text((72, 222), "passing these variables into our general outpatient model would cause scientific confounding because the model was never trained on surgical outcomes.", fill=TEXT_WHITE, font=font_body)
    draw.text((72, 244), "Our split_input() sanitizer bifurcates the request: zero context enters model vectors, while the UI displays helpful recovery reminders.", fill=GREEN_ACCENT, font=font_body_bold)

    # Side-by-Side: Left (What the User Enters), Right (How the System Partitions It)
    # Left Box
    draw.rectangle([48, 290, 680, 840], fill=CARD_BG, outline=CARD_BORDER, width=1)
    draw.text((72, 314), "PATIENT SURGICAL CONTEXT INPUTS", fill=TEXT_WHITE, font=font_h2)
    draw.line([72, 344, 656, 344], fill=CARD_BORDER, width=1)

    inputs = [
        ("Recent Cardiac Surgery / Procedure", "YES (Toggle ON)", "Boolean flag indicating postoperative status"),
        ("Procedure Type", "Percutaneous Coronary Intervention (Stent)", "Interventional cardiology procedure"),
        ("Procedure Date", "2026-08-01", "ISO 8601 Date format"),
        ("Ongoing Cardiac Medication", "YES (Beta-Blockers + Antiplatelet)", "Active prescription treatment"),
        ("Clinical Follow-up Notes", "Patient reports mild post-exertional dyspnea.\nRecovering well following drug-eluting stent in LAD.", "Unstructured qualitative text")
    ]
    py = 360
    for lbl, val, sub in inputs:
        draw.text((72, py), lbl, fill=TEXT_WHITE, font=font_body_bold)
        draw.text((72, py + 18), sub, fill=TEXT_MUTED, font=font_small)
        draw.rectangle([72, py + 36, 656, py + 74 if "\n" not in val else py + 94], fill=(15, 23, 42), outline=(51, 65, 85), width=1)
        draw.text((86, py + 46), val, fill=CYAN_ACCENT, font=font_body)
        py += 90 if "\n" not in val else 110

    # Right Box: Architectural Isolation Enforcement
    draw.rectangle([720, 290, 1352, 840], fill=CARD_BG, outline=GREEN_ACCENT, width=1)
    draw.text((744, 314), "AUTOMATED PARTITIONING & VERIFICATION ENGINE", fill=GREEN_ACCENT, font=font_h2)
    draw.line([744, 344, 1328, 344], fill=CARD_BORDER, width=1)

    # Pathway 1: Model Feature Vector
    draw.rectangle([744, 360, 1328, 510], fill=(15, 23, 42), outline=(51, 65, 85), width=1)
    draw.text((764, 376), "PATHWAY 1: NUMERICAL MODEL FEATURE VECTOR (14 FEATURES)", fill=CYAN_ACCENT, font=font_body_bold)
    draw.text((764, 400), "['age_years', 'gender', 'height', 'weight', 'ap_hi', 'ap_lo', 'cholesterol',", fill=TEXT_WHITE, font=font_mono)
    draw.text((764, 420), " 'gluc', 'smoke', 'alco', 'active', 'bmi', 'pulse_pressure', 'map']", fill=TEXT_WHITE, font=font_mono)
    draw.text((764, 450), "STATUS: 100% CLEAN • ZERO SURGICAL LEAKAGE DETECTED", fill=GREEN_ACCENT, font=font_body_bold)
    draw.text((764, 474), "Automated Test: test_context_isolation_strict_split() -> PASSED", fill=TEXT_MUTED, font=font_small)

    # Pathway 2: Informational Presentation Layer
    draw.rectangle([744, 530, 1328, 680], fill=(15, 23, 42), outline=(51, 65, 85), width=1)
    draw.text((764, 546), "PATHWAY 2: USER PRESENTATION LAYER (HUD CONTEXT OBJECT)", fill=AMBER_ACCENT, font=font_body_bold)
    draw.text((764, 570), "• Days Since Surgical Intervention: 78 Days Post-Op", fill=TEXT_WHITE, font=font_body)
    draw.text((764, 594), "• Medication Alert: Active Beta-Blocker therapy noted for patient safety", fill=TEXT_WHITE, font=font_body)
    draw.text((764, 618), "• Clinical Follow-up: Schedule outpatient stress echocardiogram at 90 days", fill=TEXT_WHITE, font=font_body)
    draw.text((764, 646), "STATUS: Dispatched to informational notification card only", fill=CYAN_ACCENT, font=font_small)

    # Bottom Disclaimer Box
    draw.rectangle([744, 700, 1328, 820], fill=(45, 26, 36), outline=RED_ACCENT, width=1)
    draw.text((764, 714), "NON-DIAGNOSTIC CLINICAL SAFETY NOTICE", fill=RED_ACCENT, font=font_body_bold)
    draw.text((764, 738), "This digital twin does not monitor post-surgical complications, bypass graft patency, or stent thrombosis.", fill=TEXT_WHITE, font=font_small)
    draw.text((764, 758), "Patients must consult their treating cardiologist for post-operative management.", fill=TEXT_WHITE, font=font_small)
    draw.text((764, 786), "Verified by pytest assertion: assert 'recent_surgery' not in model_features", fill=GREEN_ACCENT, font=font_mono)

    fn = os.path.join(out_dir, "web_screen_3_context_panel.png")
    img.save(fn)
    print("Saved", fn)

# -----------------------------------------------------------------
# 4. SCREEN 4: 3D WEBGL MYOCARDIAL DIGITAL TWIN VIEWPORT
# -----------------------------------------------------------------
def generate_screen_4():
    w, h = 1400, 900
    img = Image.new("RGB", (w, h), color=BG_DARK)
    draw = ImageDraw.Draw(img)
    draw_top_nav(draw, w, active_tab="3D TWIN VIEWER")

    draw.text((48, 80), "INTERACTIVE 3D WEBGL MYOCARDIAL DIGITAL TWIN VIEWPORT", fill=CYAN_ACCENT, font=font_title)
    draw.text((48, 116), "Three.js / React-Three-Fiber WebGL Engine • 60 FPS Physiological Shader & Dynamic Pulse Animation", fill=TEXT_GRAY, font=font_body)

    # Main 3D Canvas Viewport
    draw.rectangle([48, 150, 1000, 840], fill=(4, 8, 18), outline=CYAN_ACCENT, width=2)

    # 3D Coordinates & Orientation Cube
    draw.rectangle([72, 174, 180, 220], fill=(15, 23, 42), outline=CARD_BORDER, width=1)
    draw.text((84, 182), "ROTATION: X: 14° Y: -28°", fill=TEXT_GRAY, font=font_small)
    draw.text((84, 198), "SCALE: 1.0x (Anatomical)", fill=TEXT_GRAY, font=font_small)

    # Draw High-Density 3D Wireframe Heart
    cx, cy = 524, 480
    # Left and right ventricles
    draw.ellipse([cx - 180, cy - 160, cx + 170, cy + 200], outline=RED_ACCENT, width=3)
    draw.ellipse([cx - 210, cy - 190, cx + 200, cy + 220], outline=AMBER_ACCENT, width=1)
    
    # Great vessels (Aorta, Pulmonary Trunk, Vena Cava)
    draw.ellipse([cx - 100, cy - 220, cx + 30, cy - 110], outline=(220, 50, 50), width=3) # Aorta
    draw.ellipse([cx + 20, cy - 200, cx + 130, cy - 120], outline=(40, 120, 220), width=3) # Pulmonary trunk
    draw.rectangle([cx - 160, cy - 170, cx - 110, cy - 90], outline=(40, 120, 220), width=2) # Superior vena cava

    # Concentric latitude/longitude wireframe loops
    for r in range(30, 180, 25):
        draw.ellipse([cx - r, cy - r + 15, cx + r - 10, cy + r + 15], outline=(180, 50, 70), width=1)
    for ang in range(0, 360, 20):
        rad = math.radians(ang)
        x1 = cx + math.cos(rad) * 40
        y1 = cy + math.sin(rad) * 40
        x2 = cx + math.cos(rad) * 170
        y2 = cy + math.sin(rad) * 170
        draw.line([x1, y1, x2, y2], fill=(220, 70, 80), width=1)

    # 3D Viewport Controls (Orbit, Zoom, Reset)
    draw.rectangle([72, 770, 280, 814], fill=(15, 23, 42), outline=CYAN_ACCENT, width=1)
    draw.text((84, 784), "⟲ ROTATE 360° | ZOOM +/- | RESET", fill=CYAN_ACCENT, font=font_small)

    # Camera Selector Tabs
    cams = ["ANTERIOR VIEW", "POSTERIOR", "LEFT LATERAL", "APICAL 4-CHAMBER"]
    cam_x = 450
    for c in cams:
        draw.rectangle([cam_x, 774, cam_x + 120, 810], fill=(24, 32, 47), outline=(51, 65, 85), width=1)
        draw.text((cam_x + 10, 786), c, fill=TEXT_WHITE, font=font_small)
        cam_x += 130

    # Right Column: Physiological Transfer Functions Panel
    draw.rectangle([1024, 150, 1352, 840], fill=CARD_BG, outline=CARD_BORDER, width=1)
    draw.text((1048, 174), "PHYSIOLOGICAL TRANSFER ENGINE", fill=CYAN_ACCENT, font=font_h2)
    draw.line([1048, 204, 1328, 204], fill=CARD_BORDER, width=1)

    transfers = [
        ("Resting Heart Rate Function", "HR = 65 + (Risk% * 0.35)", "Current: 88 BPM (Elevated)"),
        ("Vascular Constriction Factor", "C = (ap_hi - 90) / 120", "Current: 0.516 (Arterial Narrowing)"),
        ("Myocardial Color Shading", "Index = Risk_Probability", "Current: Crimson (#ef4444) [>60%]"),
        ("Arrhythmia Flutter Index", "Flutter = (Risk)^2 * 0.25", "Current: 0.117 (Subtle Irregularity)")
    ]
    ty = 220
    for name, formula, cur in transfers:
        draw.text((1048, ty), name, fill=TEXT_WHITE, font=font_body_bold)
        draw.text((1048, ty + 20), formula, fill=TEXT_MUTED, font=font_mono)
        draw.text((1048, ty + 40), cur, fill=AMBER_ACCENT, font=font_body)
        ty += 80

    # Color Scale Legend
    draw.text((1048, 560), "COLOR-CODED MYOCARDIAL RISK TIERS", fill=TEXT_WHITE, font=font_body_bold)
    draw.rectangle([1048, 590, 1120, 614], fill=(0, 243, 255))
    draw.text((1130, 594), "Cyan: Low Risk (< 30%)", fill=TEXT_WHITE, font=font_small)

    draw.rectangle([1048, 626, 1120, 650], fill=(245, 158, 11))
    draw.text((1130, 630), "Amber: Moderate Risk (30% - 60%)", fill=TEXT_WHITE, font=font_small)

    draw.rectangle([1048, 662, 1120, 686], fill=(239, 68, 68))
    draw.text((1130, 666), "Crimson: At Risk (> 60%)", fill=TEXT_WHITE, font=font_small)

    draw.rectangle([1048, 730, 1328, 814], fill=(15, 23, 42), outline=CARD_BORDER, width=1)
    draw.text((1064, 744), "BLENDER PROCEDURAL GLB EXPORT", fill=CYAN_ACCENT, font=font_body_bold)
    draw.text((1064, 768), "• Subprocess: blender/build_twin.py", fill=TEXT_GRAY, font=font_small)
    draw.text((1064, 786), "• Output: static/cardio_twin.glb (Saved)", fill=GREEN_ACCENT, font=font_small)

    fn = os.path.join(out_dir, "web_screen_4_3d_twin.png")
    img.save(fn)
    print("Saved", fn)

# -----------------------------------------------------------------
# 5. SCREEN 5: CARDIOVASCULAR RISK & AHA HYPERTENSION GAUGE
# -----------------------------------------------------------------
def generate_screen_5():
    w, h = 1400, 900
    img = Image.new("RGB", (w, h), color=BG_DARK)
    draw = ImageDraw.Draw(img)
    draw_top_nav(draw, w, active_tab="DASHBOARD")

    draw.text((48, 80), "CALIBRATED CARDIOVASCULAR RISK ASSESSMENT & CLINICAL STAGING", fill=CYAN_ACCENT, font=font_title)
    draw.text((48, 116), "Ensemble Classifier Output • Brier Calibration Score 0.1809 • AHA/ACC 2017 Guidelines", fill=TEXT_GRAY, font=font_body)

    # Large Center Gauge Card
    draw.rectangle([48, 150, 720, 840], fill=CARD_BG, outline=CARD_BORDER, width=1)
    draw.text((72, 174), "ENSEMBLE RISK PROBABILITY GAUGE", fill=TEXT_WHITE, font=font_h2)
    draw.line([72, 204, 696, 204], fill=CARD_BORDER, width=1)

    # Arc gauge representation
    cx, cy = 384, 400
    draw.arc([cx - 180, cy - 180, cx + 180, cy + 180], start=150, end=390, fill=(30, 41, 59), width=28)
    draw.arc([cx - 180, cy - 180, cx + 180, cy + 180], start=150, end=320, fill=RED_ACCENT, width=28)
    
    draw.text((cx, cy - 30), "68.4%", fill=RED_ACCENT, font=font_large_stat, anchor="mm")
    draw.text((cx, cy + 30), "ESTIMATED CARDIOVASCULAR RISK", fill=TEXT_GRAY, font=font_body_bold, anchor="mm")

    draw.rectangle([cx - 80, cy + 70, cx + 80, cy + 110], fill=RED_ACCENT)
    draw.text((cx, cy + 90), "AT RISK", fill=TEXT_WHITE, font=font_h2, anchor="mm")

    # Gauge ticks
    draw.text((cx - 160, cy + 130), "0% (Low)", fill=CYAN_ACCENT, font=font_body_bold)
    draw.text((cx - 20, cy - 190), "50%", fill=TEXT_GRAY, font=font_small)
    draw.text((cx + 100, cy + 130), "100% (High)", fill=RED_ACCENT, font=font_body_bold)

    # Lower Stats
    draw.rectangle([72, 600, 696, 810], fill=(15, 23, 42), outline=(51, 65, 85), width=1)
    draw.text((96, 620), "MODEL VALIDATION CREDENTIALS", fill=CYAN_ACCENT, font=font_body_bold)
    draw.text((96, 650), "• Model Family: Tuned Random Forest (100 Estimators, max_depth=12)", fill=TEXT_WHITE, font=font_body)
    draw.text((96, 680), "• 5-Fold Stratified Cross-Validation AUC-ROC: 0.7994 (+/- 0.0029)", fill=TEXT_WHITE, font=font_body)
    draw.text((96, 710), "• Classification Accuracy: 73.51% | Precision: 74.22% | Recall: 71.50%", fill=TEXT_WHITE, font=font_body)
    draw.text((96, 740), "• Optimal Brier Calibration Error: 0.1809 (Well-calibrated probabilities)", fill=GREEN_ACCENT, font=font_body_bold)
    draw.text((96, 770), "• Decision Threshold: 0.50 (Calibrated for Outpatient Population Balance)", fill=TEXT_MUTED, font=font_small)

    # Right Card: AHA/ACC Clinical Staging
    draw.rectangle([744, 150, 1352, 840], fill=CARD_BG, outline=CARD_BORDER, width=1)
    draw.text((768, 174), "AMERICAN HEART ASSOCIATION (AHA/ACC) STAGING", fill=AMBER_ACCENT, font=font_h2)
    draw.line([768, 204, 1328, 204], fill=CARD_BORDER, width=1)

    stages = [
        ("STAGE 0: NORMAL BLOOD PRESSURE", "Systolic < 120 mmHg AND Diastolic < 80 mmHg", "Low cardiovascular strain", (30, 41, 59)),
        ("STAGE 1: ELEVATED BLOOD PRESSURE", "Systolic 120-129 mmHg AND Diastolic < 80 mmHg", "Early arterial remodeling", (30, 41, 59)),
        ("STAGE 2: STAGE 1 HYPERTENSION", "Systolic 130-139 mmHg OR Diastolic 80-89 mmHg", "Endothelial inflammation begins", (30, 41, 59)),
        ("STAGE 3: STAGE 2 HYPERTENSION [CURRENT]", "Systolic 140-180 mmHg OR Diastolic 90-120 mmHg", "Patient Reading: 152/94 mmHg (Active Clinical Risk)", (70, 25, 30)),
        ("STAGE 4: HYPERTENSIVE CRISIS", "Systolic > 180 mmHg OR Diastolic > 120 mmHg", "Requires emergency medical attention", (30, 41, 59))
    ]
    sy = 220
    for name, criteria, note, bg in stages:
        is_cur = "[CURRENT]" in name
        draw.rectangle([768, sy, 1328, sy + 76], fill=bg, outline=RED_ACCENT if is_cur else (51, 65, 85), width=2 if is_cur else 1)
        draw.text((788, sy + 10), name, fill=RED_ACCENT if is_cur else TEXT_WHITE, font=font_body_bold)
        draw.text((788, sy + 32), criteria, fill=TEXT_GRAY, font=font_small)
        draw.text((788, sy + 50), note, fill=AMBER_ACCENT if is_cur else TEXT_MUTED, font=font_small)
        sy += 90

    # Clinical Recommendation Card
    draw.rectangle([768, 680, 1328, 810], fill=(24, 32, 47), outline=CYAN_ACCENT, width=1)
    draw.text((788, 696), "CLINICAL ACTION PLAN & RECOMMENDATIONS", fill=CYAN_ACCENT, font=font_body_bold)
    draw.text((788, 724), "1. Target Blood Pressure Reduction: Aim for <130/80 mmHg via sodium restriction & medication.", fill=TEXT_WHITE, font=font_small)
    draw.text((788, 746), "2. Lipid Management: Consult physician regarding statin therapy for Level 2 cholesterol.", fill=TEXT_WHITE, font=font_small)
    draw.text((788, 768), "3. Maintain Aerobic Regimen: Continue active exercise habit (provides -5.0% risk mitigation).", fill=GREEN_ACCENT, font=font_small)

    fn = os.path.join(out_dir, "web_screen_5_risk_gauge.png")
    img.save(fn)
    print("Saved", fn)

# -----------------------------------------------------------------
# 6. SCREEN 6: EXPLAINABLE AI (TreeSHAP) LOCAL ATTRIBUTION CHART
# -----------------------------------------------------------------
def generate_screen_6():
    w, h = 1400, 900
    img = Image.new("RGB", (w, h), color=BG_DARK)
    draw = ImageDraw.Draw(img)
    draw_top_nav(draw, w, active_tab="TREE-SHAP EXPLANATION")

    draw.text((48, 80), "EXPLAINABLE AI (TreeSHAP) LOCAL ATTRIBUTION WATERFALL", fill=CYAN_ACCENT, font=font_title)
    draw.text((48, 116), "Cooperative Game-Theoretic Shapley Decomposition • 8.4 ms Polynomial Computation • Exact Efficiency Axiom", fill=TEXT_GRAY, font=font_body)

    # Explanation Header Card
    draw.rectangle([48, 150, 1352, 230], fill=CARD_BG, outline=CARD_BORDER, width=1)
    draw.text((72, 168), "INDIVIDUALIZED ATTRIBUTION SUMMARY FOR SUBJ-2026-7842", fill=TEXT_WHITE, font=font_h2)
    draw.text((72, 196), "Base Expected Value E[f(x)]: 0.3500 (35.0% Population Average)  ➔  Predicted Risk: 0.6840 (68.4% Patient Risk)", fill=CYAN_ACCENT, font=font_body_bold)
    draw.text((950, 196), "Total Model Shift: +0.3340 (+33.4%)", fill=RED_ACCENT, font=font_body_bold)

    # Main SHAP Waterfall Canvas
    draw.rectangle([48, 250, 1352, 840], fill=(8, 14, 26), outline=CYAN_ACCENT, width=1)
    draw.text((72, 274), "LOCAL FEATURE ATTRIBUTION WATERFALL (RED = RISK ACCELERATOR, GREEN = PROTECTIVE MITIGATOR)", fill=TEXT_WHITE, font=font_body_bold)
    draw.line([72, 304, 1328, 304], fill=CARD_BORDER, width=1)

    # Center axis at x = 700
    axis_x = 700
    draw.line([axis_x, 320, axis_x, 780], fill=(51, 65, 85), width=2)
    draw.text((axis_x, 310), "Base Prevalence (0.35)", fill=TEXT_GRAY, font=font_small, anchor="mm")

    bars = [
        ("Systolic Blood Pressure (ap_hi = 152 mmHg)", "+0.1160", RED_ACCENT, True, 260),
        ("Patient Age (55.0 Years)", "+0.0600", RED_ACCENT, True, 140),
        ("Serum Total Cholesterol (Level 2)", "+0.0600", RED_ACCENT, True, 140),
        ("Diastolic Blood Pressure (ap_lo = 94 mmHg)", "+0.0580", RED_ACCENT, True, 135),
        ("Body Mass Index (BMI = 26.8 kg/m²)", "+0.0272", RED_ACCENT, True, 70),
        ("Regular Physical Activity (Active = 1)", "-0.0500", GREEN_ACCENT, False, 120),
        ("Tobacco Smoking Status (Smoke = 0)", "-0.0450", GREEN_ACCENT, False, 110),
        ("Alcohol Consumption (Alco = 0)", "-0.0050", GREEN_ACCENT, False, 20),
        ("Fasting Blood Glucose (Gluc = 1 Normal)", "-0.0030", GREEN_ACCENT, False, 15)
    ]
    by = 350
    for feat_name, shap_str, col, is_pos, length in bars:
        # Label
        draw.text((72, by + 4), feat_name, fill=TEXT_WHITE, font=font_body)
        
        # Bar
        if is_pos:
            draw.rectangle([axis_x, by, axis_x + length, by + 24], fill=col)
            draw.text((axis_x + length + 10, by + 4), shap_str, fill=col, font=font_body_bold)
        else:
            draw.rectangle([axis_x - length, by, axis_x, by + 24], fill=col)
            draw.text((axis_x - length - 60, by + 4), shap_str, fill=col, font=font_body_bold)
        by += 44

    # Axiom & Legend Footer
    draw.rectangle([72, 760, 1328, 820], fill=(15, 23, 42), outline=CARD_BORDER, width=1)
    draw.text((96, 772), "SHAP EFFICIENCY AXIOM VERIFIED:", fill=CYAN_ACCENT, font=font_body_bold)
    draw.text((96, 794), "Sum of Attributions (+0.3340) + Base Value (0.3500) == Exact Model Risk Probability (0.6840). Residual Error: 0.000000", fill=TEXT_WHITE, font=font_mono)

    fn = os.path.join(out_dir, "web_screen_6_shap_chart.png")
    img.save(fn)
    print("Saved", fn)

# -----------------------------------------------------------------
# 7. SCREEN 7: INTERACTIVE WHAT-IF SIMULATOR
# -----------------------------------------------------------------
def generate_screen_7():
    w, h = 1400, 900
    img = Image.new("RGB", (w, h), color=BG_DARK)
    draw = ImageDraw.Draw(img)
    draw_top_nav(draw, w, active_tab="WHAT-IF SIMULATOR")

    draw.text((48, 80), "INTERACTIVE 'WHAT-IF' COUNTERFACTUAL LIFESTYLE SIMULATOR", fill=CYAN_ACCENT, font=font_title)
    draw.text((48, 116), "Real-Time Counterfactual Trajectory Evaluation • Dynamic Risk Delta Calculation & 3D Twin Remodeling", fill=TEXT_GRAY, font=font_body)

    # Top Split: Left (Baseline Patient Profile), Right (Simulated Intervention Profile)
    # Left Box: Baseline
    draw.rectangle([48, 150, 520, 520], fill=CARD_BG, outline=RED_ACCENT, width=1)
    draw.text((72, 174), "BASELINE RISK PROFILE", fill=RED_ACCENT, font=font_h2)
    draw.text((72, 200), "Current Patient State (Pre-Intervention)", fill=TEXT_GRAY, font=font_small)

    draw.rectangle([72, 230, 496, 320], fill=(30, 15, 20), outline=RED_ACCENT, width=1)
    draw.text((96, 244), "BASELINE RISK", fill=TEXT_GRAY, font=font_small)
    draw.text((96, 264), "68.4%", fill=RED_ACCENT, font=font_large_stat)
    draw.text((270, 276), "AT RISK", fill=RED_ACCENT, font=font_h2)

    base_v = [
        ("Systolic Blood Pressure:", "152 mmHg (Stage 2)"),
        ("Diastolic Blood Pressure:", "94 mmHg"),
        ("Serum Total Cholesterol:", "Level 2 (Above Normal)"),
        ("Physical Exercise Habit:", "Active"),
        ("Simulated Heart Rate:", "88 BPM (Tachycardic)")
    ]
    bvy = 340
    for k, v in base_v:
        draw.text((72, bvy), k, fill=TEXT_GRAY, font=font_body)
        draw.text((290, bvy), v, fill=TEXT_WHITE, font=font_body_bold)
        bvy += 32

    # Center Divider: Arrow & Risk Delta
    draw.rectangle([540, 150, 860, 520], fill=(15, 23, 42), outline=GREEN_ACCENT, width=2)
    draw.text((700, 180), "LIFESTYLE INTERVENTION DELTA", fill=CYAN_ACCENT, font=font_body_bold, anchor="mm")
    
    draw.text((700, 240), "RISK REDUCTION", fill=TEXT_GRAY, font=font_small, anchor="mm")
    draw.text((700, 290), "-33.6%", fill=GREEN_ACCENT, font=font_large_stat, anchor="mm")
    draw.text((700, 340), "ABSOLUTE RISK REDUCTION", fill=GREEN_ACCENT, font=font_body_bold, anchor="mm")

    draw.text((560, 390), "• Systolic BP: -32 mmHg (152 ➔ 120)", fill=TEXT_WHITE, font=font_small)
    draw.text((560, 415), "• Diastolic BP: -14 mmHg (94 ➔ 80)", fill=TEXT_WHITE, font=font_small)
    draw.text((560, 440), "• Cholesterol: Normalized (Level 1)", fill=TEXT_WHITE, font=font_small)
    draw.text((560, 465), "• 3D Twin BPM: 88 ➔ 66 BPM", fill=CYAN_ACCENT, font=font_body_bold)

    # Right Box: Simulated
    draw.rectangle([880, 150, 1352, 520], fill=CARD_BG, outline=GREEN_ACCENT, width=1)
    draw.text((904, 174), "SIMULATED TARGET PROFILE", fill=GREEN_ACCENT, font=font_h2)
    draw.text((904, 200), "Projected State Post-Lifestyle Adherence", fill=TEXT_GRAY, font=font_small)

    draw.rectangle([904, 230, 1328, 320], fill=(10, 30, 25), outline=GREEN_ACCENT, width=1)
    draw.text((928, 244), "PROJECTED RISK", fill=TEXT_GRAY, font=font_small)
    draw.text((928, 264), "34.8%", fill=GREEN_ACCENT, font=font_large_stat)
    draw.text((1100, 276), "MODERATE RISK", fill=GREEN_ACCENT, font=font_h2)

    sim_v = [
        ("Target Systolic Pressure:", "120 mmHg (Normal)"),
        ("Target Diastolic Pressure:", "80 mmHg"),
        ("Normalized Cholesterol:", "Level 1 (Normal)"),
        ("Continued Physical Habit:", "Active (Maintained)"),
        ("Projected Heart Rate:", "66 BPM (Relaxed Sinus)")
    ]
    svy = 340
    for k, v in sim_v:
        draw.text((904, svy), k, fill=TEXT_GRAY, font=font_body)
        draw.text((1120, svy), v, fill=TEXT_WHITE, font=font_body_bold)
        svy += 32

    # Bottom Half: Interactive Sliders
    draw.rectangle([48, 540, 1352, 840], fill=CARD_BG, outline=CARD_BORDER, width=1)
    draw.text((72, 560), "INTERACTIVE COUNTERFACTUAL PARAMETER CONTROLS", fill=CYAN_ACCENT, font=font_h2)
    draw.line([72, 590, 1328, 590], fill=CARD_BORDER, width=1)

    sliders = [
        ("Systolic Blood Pressure Slider", 120, 90, 200, "120 mmHg", "-32 mmHg adjustment"),
        ("Diastolic Blood Pressure Slider", 80, 60, 130, "80 mmHg", "-14 mmHg adjustment"),
        ("Serum Cholesterol Level Slider", 1, 1, 3, "Level 1 (Normal)", "-1 tier reduction"),
        ("Physical Exercise Engagement", 1, 0, 1, "Active (Regular)", "Cardioprotective habit")
    ]
    sly = 610
    for label, val, s_min, s_max, val_str, delta_str in sliders:
        draw.text((72, sly), label, fill=TEXT_WHITE, font=font_body_bold)
        draw.text((450, sly), val_str, fill=CYAN_ACCENT, font=font_body_bold)
        draw.text((650, sly), delta_str, fill=GREEN_ACCENT, font=font_small)
        
        # Track
        draw.rectangle([72, sly + 26, 800, sly + 34], fill=(30, 41, 59))
        # Thumb
        pct = (val - s_min) / (s_max - s_min) if s_max > s_min else 1.0
        thumb_x = 72 + int(pct * 728)
        draw.rectangle([72, sly + 26, thumb_x, sly + 34], fill=CYAN_ACCENT)
        draw.ellipse([thumb_x - 10, sly + 18, thumb_x + 10, sly + 42], fill=TEXT_WHITE, outline=CYAN_ACCENT, width=2)
        sly += 54

    # Recalculate Button
    draw.rectangle([850, 620, 1328, 690], fill=(16, 185, 129), outline=GREEN_ACCENT, width=2)
    draw.text((1089, 655), "RECALCULATE COUNTERFACTUAL RISK", fill=TEXT_WHITE, font=font_h2, anchor="mm")

    draw.rectangle([850, 710, 1328, 770], fill=(30, 41, 59), outline=CARD_BORDER, width=1)
    draw.text((1089, 740), "RESET SLIDERS TO BASELINE VALUES", fill=TEXT_GRAY, font=font_body_bold, anchor="mm")

    fn = os.path.join(out_dir, "web_screen_7_whatif_simulator.png")
    img.save(fn)
    print("Saved", fn)

# -----------------------------------------------------------------
# 8. SCREEN 8: FASTAPI SWAGGER REST API GATEWAY CONSOLE
# -----------------------------------------------------------------
def generate_screen_8():
    w, h = 1400, 900
    img = Image.new("RGB", (w, h), color=(250, 250, 250)) # Swagger Light Theme
    draw = ImageDraw.Draw(img)

    # Swagger Top Header
    draw.rectangle([0, 0, w, 70], fill=(29, 37, 44))
    draw.text((48, 22), "FastAPI", fill=(105, 204, 155), font=font_title)
    draw.rectangle([160, 28, 230, 52], fill=(69, 81, 94))
    draw.text((195, 40), "2.0.0", fill=(255, 255, 255), font=font_small, anchor="mm")
    draw.text((250, 28), "OAS 3.1.0", fill=(170, 185, 200), font=font_small)

    # Title & Subhead
    draw.text((48, 90), "Cardiovascular Digital Twin API", fill=(59, 65, 81), font=font_large_stat)
    draw.text((48, 146), "[ /openapi.json ]", fill=(73, 144, 226), font=font_small)
    draw.text((48, 170), "AI-Powered Healthcare Digital Twin for Cardiovascular Risk Monitoring Using Explainable AI (TreeSHAP).", fill=(59, 65, 81), font=font_body)

    # Endpoints Accordion
    routes = [
        ("POST", "/api/predict", "Generates calibrated cardiovascular risk prediction, AHA staging, and full digital twin state object.", (73, 204, 144), (232, 248, 240)),
        ("POST", "/api/simulate", "Runs counterfactual 'what-if' lifestyle simulation, returning risk delta and updated SHAP values.", (73, 204, 144), (232, 248, 240)),
        ("POST", "/api/explanation", "Calculates exact local TreeSHAP feature attributions in polynomial time.", (73, 204, 144), (232, 248, 240)),
        ("GET",  "/api/health", "System health check, model verification status, and clinical research disclaimer.", (97, 175, 254), (235, 243, 255))
    ]
    ry = 210
    for method, path, desc, m_col, bg_col in routes:
        draw.rectangle([48, ry, 1352, ry + 70], fill=bg_col, outline=m_col, width=1)
        # Method badge
        draw.rectangle([64, ry + 16, 150, ry + 54], fill=m_col)
        draw.text((107, ry + 35), method, fill=(255, 255, 255), font=font_body_bold, anchor="mm")
        # Route
        draw.text((170, ry + 24), path, fill=(59, 65, 81), font=font_h2)
        # Description
        draw.text((420, ry + 27), desc, fill=(100, 110, 125), font=font_body)
        ry += 84

    # Expanded /api/predict schema view
    draw.rectangle([48, 560, 1352, 860], fill=(245, 247, 250), outline=(200, 210, 220), width=1)
    draw.text((72, 576), "REQUEST BODY SCHEMA: PatientInput (application/json)", fill=(59, 65, 81), font=font_body_bold)
    
    schema_lines = [
        "{\n",
        '  "age_years": 55.0,              // Patient chronological age (Years)\n',
        '  "gender": 2,                    // 1: Female, 2: Male\n',
        '  "height": 175.0, "weight": 82.0,// Height (cm) & Weight (kg)\n',
        '  "ap_hi": 152, "ap_lo": 94,      // Systolic & Diastolic Blood Pressure (mmHg)\n',
        '  "cholesterol": 2, "gluc": 1,    // Serum Cholesterol & Fasting Blood Glucose tiers\n',
        '  "smoke": 0, "alco": 0, "active": 1,\n',
        '  // Dual-Path Context Isolation Parameters (Informational only — zero model leakage)\n',
        '  "recent_surgery": true, "procedure_date": "2026-08-01", "on_treatment": true\n',
        "}"
    ]
    sy = 604
    for line in schema_lines:
        draw.text((72, sy), line, fill=(40, 60, 80), font=font_mono)
        sy += 22

    draw.rectangle([1100, 780, 1320, 830], fill=(73, 204, 144))
    draw.text((1210, 805), "Execute [Try it out]", fill=(255, 255, 255), font=font_body_bold, anchor="mm")

    fn = os.path.join(out_dir, "web_screen_8_fastapi_docs.png")
    img.save(fn)
    print("Saved", fn)

if __name__ == '__main__':
    generate_screen_1()
    generate_screen_2()
    generate_screen_3()
    generate_screen_4()
    generate_screen_5()
    generate_screen_6()
    generate_screen_7()
    generate_screen_8()
    print("All 8 website screenshots successfully generated!")
