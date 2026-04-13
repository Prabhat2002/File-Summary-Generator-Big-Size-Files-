import streamlit as st
import Backend

st.set_page_config(page_title="File Summary Generator", layout="centered")

st.title("📄 File Summary Generator")
st.write("Upload a file and generate summary using AI")

uploaded_file = st.file_uploader("Upload file", type=["txt", "pdf"])

if st.button("🚀 Generate Summary"):
    if uploaded_file:

        with st.spinner("Reading file... ⏳"):
            text = Backend.extract_text(uploaded_file)

        if text == "Unsupported file format":
            st.error("Unsupported file type")
        elif len(text.strip()) == 0:
            st.error("File is empty")
        else:
            with st.spinner("Generating summary... 🤖"):
                result = Backend.generate_summary(text)

            st.success("Done ✅")
            st.write(result)

    else:
        st.warning("Please upload a file first")