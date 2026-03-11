import streamlit as st
import joblib

# Load model and vectorizer
vectorizer = joblib.load("vectorizer.jb")
model = joblib.load("lr_model.jb")

# Page configuration
st.set_page_config(
    page_title="Fake News Detector",
    page_icon="📰",
    layout="centered"
)

# Header
st.title("📰 Fake News Detection System")
st.markdown("### AI Powered News Authenticity Checker")
st.write("Paste a news article below and the model will predict whether it is **Real or Fake**.")

st.divider()

# Input box
news_text = st.text_area(
    "Enter News Article",
    height=200,
    placeholder="Paste news content here..."
)

# Button
if st.button("🔍 Analyze News"):

    if news_text.strip():

        # Transform input
        transformed_input = vectorizer.transform([news_text])

        # Prediction
        prediction = model.predict(transformed_input)
        probability = model.predict_proba(transformed_input)

        real_prob = probability[0][1]
        fake_prob = probability[0][0]

        st.subheader("Prediction Result")

        if prediction[0] == 1:
            st.success("✅ This News is Likely REAL")
        else:
            st.error("🚨 This News is Likely FAKE")

        # Confidence score
        st.subheader("Model Confidence")

        st.progress(float(max(real_prob, fake_prob)))

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Real News Probability", f"{real_prob*100:.2f}%")

        with col2:
            st.metric("Fake News Probability", f"{fake_prob*100:.2f}%")

    else:
        st.warning("⚠ Please enter some text to analyze.")