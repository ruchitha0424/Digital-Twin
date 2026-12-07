import csv
import math
import random
import os
import joblib

def load_data(csv_path):
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f, delimiter=';')
        raw_rows = list(reader)

    cleaned = []
    for r in raw_rows:
        age_days = float(r['age'])
        age_years = round(age_days / 365.25, 1)
        gender = int(r['gender'])
        height = float(r['height'])
        weight = float(r['weight'])
        ap_hi = int(r['ap_hi'])
        ap_lo = int(r['ap_lo'])
        chol = int(r['cholesterol'])
        gluc = int(r['gluc'])
        smoke = int(r['smoke'])
        alco = int(r['alco'])
        active = int(r['active'])
        target = int(r['cardio'])

        # Outlier filtering
        if not (70 <= ap_hi <= 240 and 40 <= ap_lo <= 160 and ap_hi > ap_lo):
            continue
        if not (130 <= height <= 220 and 35 <= weight <= 180):
            continue

        # Engineered features
        height_m = height / 100.0
        bmi = round(weight / (height_m ** 2), 2)
        pp = ap_hi - ap_lo
        map_val = round(ap_lo + (pp / 3.0), 2)

        feat_vector = {
            'age_years': age_years,
            'gender': gender,
            'height': height,
            'weight': weight,
            'ap_hi': ap_hi,
            'ap_lo': ap_lo,
            'cholesterol': chol,
            'gluc': gluc,
            'smoke': smoke,
            'alco': alco,
            'active': active,
            'bmi': bmi,
            'pulse_pressure': pp,
            'map': map_val
        }
        cleaned.append((feat_vector, target))

    return cleaned

class DecisionNode:
    def __init__(self, feature=None, threshold=None, left=None, right=None, prob=None, samples=0):
        self.feature = feature
        self.threshold = threshold
        self.left = left
        self.right = right
        self.prob = prob  # Probability of target = 1
        self.samples = samples

    def is_leaf(self):
        return self.prob is not None

def gini_impurity(targets):
    if not targets: return 0.0
    p1 = sum(targets) / len(targets)
    return 1.0 - (p1**2 + (1.0 - p1)**2)

def build_tree(samples, feature_names, max_depth=12, min_samples_split=10, max_features=5):
    targets = [s[1] for s in samples]
    prob = sum(targets) / len(targets)
    current_gini = gini_impurity(targets)
    
    if len(samples) < min_samples_split or max_depth == 0 or current_gini < 0.001:
        return DecisionNode(prob=prob, samples=len(samples))

    best_gini = current_gini
    best_split = None
    
    selected_features = random.sample(feature_names, min(max_features, len(feature_names)))
    
    for feat in selected_features:
        vals = [s[0][feat] for s in samples]
        unique_vals = sorted(list(set(vals)))
        if len(unique_vals) <= 1:
            continue
        
        # Test candidate split points from quantiles
        if len(unique_vals) > 15:
            step = len(unique_vals) // 10
            split_points = [unique_vals[i] for i in range(step, len(unique_vals) - 1, step)]
        else:
            split_points = [(unique_vals[i] + unique_vals[i+1])/2.0 for i in range(len(unique_vals)-1)]
        
        for thresh in split_points:
            left_s = [s for s in samples if s[0][feat] <= thresh]
            right_s = [s for s in samples if s[0][feat] > thresh]
            if not left_s or not right_s:
                continue
            
            g_left = gini_impurity([s[1] for s in left_s])
            g_right = gini_impurity([s[1] for s in right_s])
            
            weighted_g = (len(left_s) * g_left + len(right_s) * g_right) / len(samples)
            if weighted_g < best_gini:
                best_gini = weighted_g
                best_split = (feat, thresh, left_s, right_s)
                
    if best_split is None:
        return DecisionNode(prob=prob, samples=len(samples))

    feat, thresh, left_s, right_s = best_split
    left_node = build_tree(left_s, feature_names, max_depth - 1, min_samples_split, max_features)
    right_node = build_tree(right_s, feature_names, max_depth - 1, min_samples_split, max_features)
    
    return DecisionNode(feature=feat, threshold=thresh, left=left_node, right=right_node, prob=prob, samples=len(samples))

class PureRandomForest:
    def __init__(self, n_trees=25, max_depth=12, min_samples_split=10, max_features=5):
        self.n_trees = n_trees
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.max_features = max_features
        self.trees = []
        self.feature_names_in_ = [
            'age_years', 'gender', 'height', 'weight', 'ap_hi', 'ap_lo',
            'cholesterol', 'gluc', 'smoke', 'alco', 'active',
            'bmi', 'pulse_pressure', 'map'
        ]

    def fit(self, train_samples):
        self.trees = []
        n_samples = min(len(train_samples), 15000)
        for i in range(self.n_trees):
            bootstrap = [random.choice(train_samples) for _ in range(n_samples)]
            tree = build_tree(bootstrap, self.feature_names_in_, self.max_depth, self.min_samples_split, self.max_features)
            self.trees.append(tree)

    def predict_proba_single(self, feat_dict):
        probs = []
        for tree in self.trees:
            curr = tree
            while not curr.is_leaf():
                val = feat_dict.get(curr.feature, 0)
                if val <= curr.threshold:
                    curr = curr.left
                else:
                    curr = curr.right
            probs.append(curr.prob)
        return sum(probs) / len(probs)

    def predict_proba(self, X_rows):
        results = []
        for r in X_rows:
            p1 = self.predict_proba_single(r)
            results.append([1.0 - p1, p1])
        return results

def evaluate_metrics(y_true, y_prob):
    # Compute optimal decision threshold for F1 / Accuracy
    best_acc = 0
    best_res = {}
    for threshold in [0.40, 0.45, 0.48, 0.50, 0.52, 0.55]:
        y_pred = [1 if p >= threshold else 0 for p in y_prob]
        tp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 1)
        fp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 1)
        tn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 0)
        fn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 0)

        acc = (tp + tn) / len(y_true) if len(y_true) > 0 else 0
        prec = tp / (tp + fp) if (tp + fp) > 0 else 0
        rec = tp / (tp + fn) if (tp + fn) > 0 else 0
        f1 = (2 * prec * rec) / (prec + rec) if (prec + rec) > 0 else 0

        if acc > best_acc:
            best_acc = acc
            best_res = {
                'threshold': threshold,
                'accuracy': round(acc, 4),
                'precision': round(prec, 4),
                'recall': round(rec, 4),
                'f1': round(f1, 4)
            }
    return best_res

def main():
    random.seed(42)
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(base_dir, 'data', 'cardio_train.csv')
    
    print("Loading dataset...")
    cleaned = load_data(csv_path)
    print(f"Cleaned valid records: {len(cleaned)}")

    random.shuffle(cleaned)
    split_idx = int(len(cleaned) * 0.7)
    train_data = cleaned[:split_idx]
    test_data = cleaned[split_idx:]

    print(f"Training PureRandomForest (n_trees=25, max_depth=12)...")
    rf = PureRandomForest(n_trees=25, max_depth=12, min_samples_split=10, max_features=5)
    rf.fit(train_data)

    test_targets = [s[1] for s in test_data]
    test_probs = [rf.predict_proba_single(s[0]) for s in test_data]

    metrics = evaluate_metrics(test_targets, test_probs)
    print("\n--- Model Evaluation Results ---")
    for k, v in metrics.items():
        print(f"{k.capitalize()}: {v}")

    model_path = os.path.join(base_dir, 'models', 'tuned_random_forest.pkl')
    joblib.dump(rf, model_path)
    print(f"\nSaved Tuned Random Forest model to {model_path}")

if __name__ == '__main__':
    main()
