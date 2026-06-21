import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import pickle
import os

def train_cache_model():
    # Step 1: Data load karo
    if not os.path.exists('cache_dataset.csv'):
        print("❌ cache_dataset.csv nahi mili!")
        print("Pehle generate_data.py chalao")
        return
    
    df = pd.read_csv('cache_dataset.csv')
    print(f"📊 Data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"Label distribution:\n{df['will_return'].value_counts()}")
    
    # Step 2: Features aur label alag karo
    feature_cols = ['frequency', 'recency', 'occupancy', 
                    'in_cache', 'overall_rank', 'recent_count']
    
    X = df[feature_cols]
    y = df['will_return']
    
    # Step 3: Train/Test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Step 4: Model train karo — Random Forest
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=8,
        random_state=42,
        class_weight='balanced'  # imbalanced data handle karo
    )
    model.fit(X_train, y_train)
    
    # Step 5: Evaluate
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    
    print(f"\n✅ Model Accuracy: {round(acc * 100, 2)}%")
    print("\n📋 Classification Report:")
    print(classification_report(y_test, y_pred))
    
    # Step 6: Feature importance
    print("\n🔍 Feature Importance:")
    for feat, imp in sorted(
        zip(feature_cols, model.feature_importances_),
        key=lambda x: -x[1]
    ):
        bar = '█' * int(imp * 40)
        print(f"  {feat:15s}: {bar} {round(imp*100, 1)}%")
    
    # Step 7: Model save karo
    with open('cache_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    
    print("\n💾 Model saved as cache_model.pkl")
    return model


if __name__ == "__main__":
    train_cache_model()