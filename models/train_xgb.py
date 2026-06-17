from xgboost import XGBClassifier
import joblib

def train_xgb(X_train, y_train):
    model = XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42)
    model.fit(X_train, y_train)
    joblib.dump(model, 'Phishing-Detection-System/models/saved_models/xgb_model.pkl')
    return model
