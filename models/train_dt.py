from sklearn.tree import DecisionTreeClassifier
import joblib

def train_dt(X_train, y_train):
    model = DecisionTreeClassifier(random_state=42)
    model.fit(X_train, y_train)
    joblib.dump(model, 'Phishing-Detection-System/models/saved_models/dt_model.pkl')
    return model
