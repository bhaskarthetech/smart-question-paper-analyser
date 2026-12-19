
import streamlit as st
import pandas as pd
import fitz
import joblib
import os
import re

st.set_page_config(page_title="Smart Question Paper Analyser", page_icon="📘")

st.title("📘 Smart Question Paper Analyser")
st.write("AI-powered Engineering Question Paper Analysis")

model = joblib.load("models/bloom_baseline.pkl")

uploaded_file = st.file_uploader("Upload Question Paper PDF", type=["pdf"])

if uploaded_file:
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = "\n".join(page.get_text() for page in doc)

    matches = list(re.finditer(r"(?m)^\s*(\d{1,2})\.\s+", text))
    questions = []

    for i, match in enumerate(matches):
        start = match.end()
        end = matches[i+1].start() if i+1 < len(matches) else len(text)
        q = re.sub(r"\s+", " ", text[start:end]).strip()

        if len(q) > 15:
            questions.append(q)

    if questions:
        predictions = model.predict(questions)

        result = pd.DataFrame({
            "Question": questions,
            "Predicted Bloom Level": predictions
        })

        st.success(f"{len(result)} questions extracted!")

        st.subheader("Bloom Level Distribution")
        st.bar_chart(result["Predicted Bloom Level"].value_counts())

        st.subheader("Question Analysis")
        st.dataframe(result)

        st.download_button(
            "Download CSV",
            result.to_csv(index=False),
            "analysis.csv"
        )
    else:
        st.warning("No numbered questions found.")
