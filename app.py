import streamlit as st
import os

st.set_page_config(page_title="ArchFusion Telangana", page_icon="🏛️", layout="wide")

st.title("ArchFusion Telangana")
st.caption("Share a story about a local architecture from your village")

# District/Village selection
districts = [
    "Adilabad", "Hyderabad", "Nizamabad", "Karimnagar", "Warangal",
    "Khammam", "Mahbubnagar", "Medak", "Nalgonda", "Ranga Reddy"
]

district = st.selectbox("Select Your District/Village:", districts)

# Architecture Name
architecture_name = st.text_input("Architecture Name:", placeholder="e.g., Charminar, Warangal Fort, Thousand Pillar Temple, etc.")

# Story textarea
story = st.text_area("Write your story here (optional):", placeholder="Share the details of the architecture, its significance, traditions, and your personal experience...")

# File uploader
uploaded_file = st.file_uploader(
    "Upload your file:",
    type=["png", "jpg", "jpeg", "mp3", "wav", "mp4", "txt", "pdf", "mpeg4"],
    help="Limit 200MB per file"
)

# Summary Language
languages = ["English", "Telugu", "English & Telugu"]
summary_lang = st.selectbox("Summary Language:", languages)

# Upload & Process button
if st.button("Upload & Process", use_container_width=True, type="primary"):
    if not architecture_name:
        st.error("Please enter the Architecture Name before uploading.")
    elif not uploaded_file:
        st.warning("No file uploaded. Only story text will be processed.")
        st.success(f"Architecture '{architecture_name}' from {district} has been submitted successfully!")
    else:
        # Save uploaded file
        save_dir = "uploads"
        os.makedirs(save_dir, exist_ok=True)
        save_path = os.path.join(save_dir, uploaded_file.name)
        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success(f"Architecture '{architecture_name}' from {district} uploaded successfully!")
        st.info(f"Story Language: {summary_lang}")

        if story:
            st.write("### Your Story")
            st.write(story)

        st.write("### Uploaded File Info")
        st.write({"filename": uploaded_file.name, "size (KB)": round(len(uploaded_file.getbuffer())/1024, 2)})