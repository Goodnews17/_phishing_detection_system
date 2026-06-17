import streamlit as st
import joblib
import pandas as pd
import os
import re # For IsDomainIP in feature extraction
import tldextract # For URL parsing in feature extraction

# Ensure the directory exists before writing the file
os.makedirs('Phishing-Detection-System/app', exist_ok=True)

# Define the feature extraction function directly within this cell
# This is a pragmatic choice to keep the Streamlit app self-contained for demo purposes
# In a production setting, this function would be imported from a separate module.

def extract_features_from_url(url_string):
    """
    Extracts features from a single URL string. 
    For demonstration, URL-string-based features are computed, 
    and content-based features are set to placeholder values.
    """
    # List of 50 numeric features the model expects (from kernel state `numeric_features`)
    # This list must match the features used during model training.
    feature_names = [
        'URLLength', 'DomainLength', 'IsDomainIP', 'URLSimilarityIndex', 
        'CharContinuationRate', 'TLDLegitimateProb', 'URLCharProb', 'TLDLength',
        'NoOfSubDomain', 'HasObfuscation', 'NoOfObfuscatedChar', 'ObfuscationRatio',
        'NoOfLettersInURL', 'LetterRatioInURL', 'NoOfDegitsInURL', 'DegitRatioInURL',
        'NoOfEqualsInURL', 'NoOfQMarkInURL', 'NoOfAmpersandInURL',
        'NoOfOtherSpecialCharsInURL', 'SpacialCharRatioInURL', 'IsHTTPS', 
        'LineOfCode', 'LargestLineLength', 'HasTitle', 'DomainTitleMatchScore',
        'URLTitleMatchScore', 'HasFavicon', 'Robots', 'IsResponsive',
        'NoOfURLRedirect', 'NoOfSelfRedirect', 'HasDescription', 'NoOfPopup',
        'NoOfiFrame', 'HasExternalFormSubmit', 'HasSocialNet', 'HasSubmitButton',
        'HasHiddenFields', 'HasPasswordField', 'Bank', 'Pay', 'Crypto',
        'HasCopyrightInfo', 'NoOfImage', 'NoOfCSS', 'NoOfJS', 'NoOfSelfRef',
        'NoOfEmptyRef', 'NoOfExternalRef'
    ]

    features = {}
    # Initialize all features with a default value (e.g., 0.0 or 0)
    for feature in feature_names:
        features[feature] = 0.0 # Use float for consistency

    # --- URL-string derived features ---
    features['URLLength'] = len(url_string)

    ext = tldextract.extract(url_string)
    domain = ext.domain
    suffix = ext.suffix
    subdomain = ext.subdomain

    features['DomainLength'] = len(domain)
    features['TLDLength'] = len(suffix)

    is_ip = re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', domain) is not None
    features['IsDomainIP'] = 1 if is_ip else 0

    features['NoOfSubDomain'] = subdomain.count('.') + 1 if subdomain else 0

    features['IsHTTPS'] = 1 if url_string.startswith('https://') else 0

    num_letters = sum(c.isalpha() for c in url_string)
    num_digits = sum(c.isdigit() for c in url_string)
    num_equals = url_string.count('=')
    num_qmark = url_string.count('?')
    num_ampersand = url_string.count('&')
    
    features['NoOfLettersInURL'] = num_letters
    features['LetterRatioInURL'] = num_letters / features['URLLength'] if features['URLLength'] > 0 else 0.0
    features['NoOfDegitsInURL'] = num_digits
    features['DegitRatioInURL'] = num_digits / features['URLLength'] if features['URLLength'] > 0 else 0.0
    features['NoOfEqualsInURL'] = num_equals
    features['NoOfQMarkInURL'] = num_qmark
    features['NoOfAmpersandInURL'] = num_ampersand

    other_special_chars_count = 0
    for char in url_string:
        if not char.isalnum() and char not in ('=', '?', '&', '.', '/', ':', '-') :
            other_special_chars_count += 1
    features['NoOfOtherSpecialCharsInURL'] = other_special_chars_count
    features['SpacialCharRatioInURL'] = other_special_chars_count / features['URLLength'] if features['URLLength'] > 0 else 0.0

    # --- Placeholder values for content-based/complex features ---
    features['URLSimilarityIndex'] = 100.0 
    features['TLDLegitimateProb'] = 0.5   
    features['URLCharProb'] = 0.5         
    features['CharContinuationRate'] = 0.0 
    features['ObfuscationRatio'] = 0.0    
    
    # Remaining features like LineOfCode, HasTitle, NoOfImage etc. remain at 0.0

    # Create a DataFrame with the features in the correct order
    df_features = pd.DataFrame([features], columns=feature_names)
    return df_features


# Write the content to the file using standard Python I/O
with open('Phishing-Detection-System/app/streamlit_app.py', 'w') as f:
    f.write('')

hide_streamlit_style = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
"""

st.markdown(hide_streamlit_style, unsafe_allow_html=True)

#Page config
st.set_page_config(
    page_title="Phishing Detector",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.title("Phishing URL Detection System")
st.markdown("""
This app uses Machine Learning to predict if a URL is **Legitimate** or **Phishing**
based on numeric features extracted from the PhiUSIIL dataset.
 """)


# Model Selection
model_option = st.selectbox(
    'Choose Model for Prediction',
    ('Random Forest', 'Logistic Regression', 'Decision Tree', 'XGBoost'))


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

model_paths = {
    "Random Forest":
        os.path.join(BASE_DIR,
                     "models",
                     "saved_models",
                     "rf_model.pkl"),

    "Logistic Regression":
        os.path.join(BASE_DIR,
                     "models",
                     "saved_models",
                     "lr_model.pkl"),

    "Decision Tree":
        os.path.join(BASE_DIR,
                     "models",
                     "saved_models",
                     "dt_model.pkl"),

    "XGBoost":
        os.path.join(BASE_DIR,
                     "models",
                     "saved_models",
                     "xgb_model.pkl")
}

# Single URL input
url_input = st.text_input("Enter a single URL to scan:", "https://")

# File uploader for multiple URLs
uploaded_file = st.file_uploader("Or, upload a CSV file containing URLs for batch processing", type=["csv"])

def get_prediction_result(prediction):
    return "Phishing" if prediction[0] == 0 else "Legitimate"

if st.button("Run Diagnostic"):
    if url_input and url_input != "https://": # Check if single URL is provided
        try:
            path = model_paths[model_option]
            if not os.path.exists(path):
                path = path.replace('../', 'Phishing-Detection-System/')
            model = joblib.load(path)
            st.write(f"**Model:** {model_option} loaded successfully.")

            # Extract features for the single URL
            features_df = extract_features_from_url(url_input)
            prediction = model.predict(features_df)
            st.success(f"The URL is predicted as: **{get_prediction_result(prediction)}**")

        except Exception as e:
            st.error(f"Error processing single URL or loading model: {e}")

    elif uploaded_file is not None:
        try:
            path = model_paths[model_option]
            if not os.path.exists(path):
                path = path.replace('../', 'Phishing-Detection-System/')
            model = joblib.load(path)
            st.write(f"**Model:** {model_option} loaded successfully.")

            df_urls = pd.read_csv(uploaded_file)
            st.write(f"Successfully loaded {len(df_urls)} URLs from the CSV file.")

            if 'URL' not in df_urls.columns:
                st.error("CSV must contain a 'URL' column.")
            else:
                # Process each URL in the dataframe
                all_features = []
                for url in df_urls['URL']:
                    all_features.append(extract_features_from_url(url).iloc[0]) # .iloc[0] to get series
                
                if all_features:
                    features_df_batch = pd.DataFrame(all_features)
                    predictions_batch = model.predict(features_df_batch)
                    df_urls['Prediction'] = [get_prediction_result([p]) for p in predictions_batch]
                    st.subheader("Batch Predictions:")
                    st.dataframe(df_urls[['URL', 'Prediction']])
                else:
                    st.warning("No URLs found in the CSV to process.")

        except Exception as e:
            st.error(f"Error processing file or model: {e}")
    else:
        st.error("Please enter a URL or upload a CSV file first.")

st.sidebar.info("To run this: `streamlit run app/streamlit_app.py`")

