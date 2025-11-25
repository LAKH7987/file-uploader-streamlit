import streamlit as st
from PyPDF2 import PdfReader

st.set_page_config(page_title="PDF Text Extractor", layout="wide")

st.title("📄 PDF Text Extractor using PyPDF2")
st.write("Upload a PDF file and extract text page by page.")

uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file is not None:
    try:
        reader = PdfReader(uploaded_file)
        st.success("PDF loaded successfully!")

        # Show number of pages
        st.write(f"**Total Pages:** {len(reader.pages)}")

        # Extract all text
        all_text = ""
        for i, page in enumerate(reader.pages):
            text = page.extract_text() or ""
            st.subheader(f"Page {i+1}")
            st.text_area(f"Text from Page {i+1}", text, height=200)
            all_text += text + "\n"

        # Download button
        st.download_button(
            label="⬇ Download Extracted Text",
            data=all_text,
            file_name="extracted_text.txt"
        )

    except Exception as e:
        st.error(f"Error: {str(e)}")
