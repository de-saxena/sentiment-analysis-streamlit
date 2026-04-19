import streamlit as st
import pickle
import re
import nltk
from nltk.corpus import stopwords

# Page settings
st.set_page_config(page_title="Sentiment Analyzer", page_icon="🎬", layout="centered")

# Custom styling
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .title {
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        color: #00ffd5;
    }
    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #aaaaaa;
        margin-bottom: 30px;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">🎬 Sentiment Analysis</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Analyze movie reviews using Machine Learning</div>', unsafe_allow_html=True)

# Load stopwords safely
try:
    stop_words = set(stopwords.words('english'))
except:
    nltk.download('stopwords')
    stop_words = set(stopwords.words('english'))

# Load model
model = pickle.load(open("model(2).pkl", "rb"))
vectorizer = pickle.load(open("vectorizer(2).pkl", "rb"))

# Clean text function
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z]', ' ', text)
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

# Prediction
def predict_sentiment(text):
    cleaned = clean_text(text)
    vector = vectorizer.transform([cleaned])
    prediction = model.predict(vector)[0]
    prob = model.predict_proba(vector).max()
    return prediction, prob

# Input box
user_input = st.text_area("✍️ Enter your review:", height=150)

# Button
if st.button("🔍 Analyze"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter a review")
    else:
        result, confidence = predict_sentiment(user_input)

        if result == "positive":
            st.markdown(f"""
                <div style="background-color:#1e7e34;padding:20px;border-radius:10px;text-align:center;">
                <h2 style="color:white;">😊 Positive Sentiment</h2>
                <p style="color:white;">Confidence: {confidence:.2f}</p>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
                <div style="background-color:#c82333;padding:20px;border-radius:10px;text-align:center;">
                <h2 style="color:white;">😡 Negative Sentiment</h2>
                <p style="color:white;">Confidence: {confidence:.2f}</p>
                </div>
            """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("💡 Built with Machine Learning (TF-IDF + Logistic Regression)")