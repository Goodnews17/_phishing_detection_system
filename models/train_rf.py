from sklearn.ensemble import RandomForestClassifier
import joblib
import pandas as pd

def train_rf(X_train, y_train):
    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)
    joblib.dump(model, 'Phishing-Detection-System/models/saved_models/rf_model.pkl')
    return model
