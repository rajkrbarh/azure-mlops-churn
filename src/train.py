import argparse
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

def main(args):
    # Simple sample training script for churn prediction
    data = pd.read_csv(args.data_path)
    # minimal preprocessing - assume label column 'churn' exists
    X = data.drop(columns=[args.label_col])
    y = data[args.label_col]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)

    preds = clf.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print(f"Test accuracy: {acc}")
    print(classification_report(y_test, preds))

    os.makedirs(args.output_dir, exist_ok=True)
    model_path = os.path.join(args.output_dir, 'model.pkl')
    joblib.dump(clf, model_path)
    print(f"Model saved to: {model_path}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--data-path', type=str, required=True)
    parser.add_argument('--label-col', type=str, default='churn')
    parser.add_argument('--output-dir', type=str, default='outputs')
    args = parser.parse_args()
    main(args)
