from sklearn.linear_model import LogisticRegression
import joblib

def train_lr(X_train, y_train):
    model = LogisticRegression(max_iter=1000, random_state=42)
    model.fit(X_train, y_train)
    joblib.dump(model, 'Phishing-Detection-System/models/saved_models/lr_model.pkl')
    return model
