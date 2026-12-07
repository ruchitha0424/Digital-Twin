import pandas as pd
import numpy as np
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

def load_and_preprocess_data(csv_path):
    print(f"Loading data from {csv_path}...")
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Dataset not found at {csv_path}")
        
    df = pd.read_csv(csv_path)
    
    # Pre-calculated or raw cleaning check
    if 'ap_hi' in df.columns and 'ap_lo' in df.columns:
        df = df[(df['ap_hi'] >= 50) & (df['ap_hi'] <= 250)]
        df = df[(df['ap_lo'] >= 30) & (df['ap_lo'] <= 150)]
        df = df[df['ap_hi'] > df['ap_lo']]
    
    if 'age_years' not in df.columns:
        df['age_years'] = (df['age'] / 365.25).round(1)
    if 'bmi' not in df.columns:
        df['bmi'] = df['weight'] / ((df['height'] / 100) ** 2)
    if 'pulse_pressure' not in df.columns:
        df['pulse_pressure'] = df['ap_hi'] - df['ap_lo']
        
    df['map'] = df['ap_lo'] + (df['ap_hi'] - df['ap_lo']) / 3.0
    
    feature_cols = [
        'age_years', 'gender', 'height', 'weight', 'ap_hi', 'ap_lo',
        'cholesterol', 'gluc', 'smoke', 'alco', 'active',
        'bmi', 'pulse_pressure', 'map'
    ]
    
    X = df[feature_cols]
    y = df['cardio']
    return X, y

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(base_dir, 'data', 'cardio_cleaned.csv')
    if not os.path.exists(csv_path):
        csv_path = os.path.join(base_dir, 'data', 'cardio_train.csv')
        
    models_dir = os.path.join(base_dir, 'models')
    os.makedirs(models_dir, exist_ok=True)
    
    X, y = load_and_preprocess_data(csv_path)
    
    X_train, X_temp, y_train, y_temp = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )
    X_val, X_test, y_val, y_test = train_test_split(
        X_temp, y_temp, test_size=0.5, random_state=42, stratify=y_temp
    )
    
    print(f"Dataset split: Train={len(X_train)}, Val={len(X_val)}, Test={len(X_test)}")
    
    # Benchmark Models
    models = {
        'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
        'Decision Tree': DecisionTreeClassifier(random_state=42),
        'Random Forest (Default)': RandomForestClassifier(n_estimators=100, random_state=42),
    }
    
    results = []
    for name, m in models.items():
        print(f"Training {name}...")
        m.fit(X_train, y_train)
        preds = m.predict(X_test)
        probs = m.predict_proba(X_test)[:, 1]
        results.append({
            'Model': name,
            'Accuracy': round(accuracy_score(y_test, preds), 4),
            'Precision': round(precision_score(y_test, preds), 4),
            'Recall': round(recall_score(y_test, preds), 4),
            'F1': round(f1_score(y_test, preds), 4),
            'AUC-ROC': round(roc_auc_score(y_test, probs), 4)
        })
    
    # Tuned Random Forest
    print("Training & Tuning Random Forest...", flush=True)
    rf_tuned = RandomForestClassifier(
        n_estimators=100,
        max_depth=12,
        min_samples_split=5,
        min_samples_leaf=2,
        max_features='sqrt',
        random_state=42,
        n_jobs=2
    )
    rf_tuned.fit(X_train, y_train)
    
    preds_rf = rf_tuned.predict(X_test)
    probs_rf = rf_tuned.predict_proba(X_test)[:, 1]
    results.append({
        'Model': 'Tuned Random Forest',
        'Accuracy': round(accuracy_score(y_test, preds_rf), 4),
        'Precision': round(precision_score(y_test, preds_rf), 4),
        'Recall': round(recall_score(y_test, preds_rf), 4),
        'F1': round(f1_score(y_test, preds_rf), 4),
        'AUC-ROC': round(roc_auc_score(y_test, probs_rf), 4)
    })
    
    res_df = pd.DataFrame(results)
    print("\n--- Model Comparison Table ---", flush=True)
    print(res_df.to_string(index=False), flush=True)
    
    # Save Tuned Random Forest model
    model_path = os.path.join(models_dir, 'tuned_random_forest.pkl')
    joblib.dump(rf_tuned, model_path)
    print(f"\nSaved Tuned Random Forest to {model_path}", flush=True)
    
    if hasattr(rf_tuned, 'feature_names_in_'):
        print("Features in trained model:", list(rf_tuned.feature_names_in_), flush=True)

if __name__ == '__main__':
    main()


