import streamlit as st
import tempfile
import os

from app.extractor import extract_text, extract_fields
from app.validator import find_missing_fields
from app.router import route_claim

st.set_page_config(page_title="Insurance Claims Agent", layout="wide")

st.title("🚗 Insurance Claims Processing Agent")

st.write("Upload FNOL document (PDF or TXT)")

uploaded_file = st.file_uploader("Choose a file", type=["pdf", "txt"])

if uploaded_file:
    # Save temp file
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(uploaded_file.read())
        temp_path = tmp.name

    st.success("File uploaded successfully!")

    if st.button("Process Claim"):
        text = extract_text(temp_path)
        data = extract_fields(text)
        missing_fields = find_missing_fields(data)
        route, reason = route_claim(data, missing_fields)

        # Layout
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📄 Extracted Fields")
            st.json(data)

        with col2:
            st.subheader("⚠️ Missing Fields")
            st.write(missing_fields if missing_fields else "None")

            st.subheader("🚦 Recommended Route")
            st.success(route)

            st.subheader("🧠 Reasoning")
            st.info(reason)

        # Clean temp file
        os.remove(temp_path)