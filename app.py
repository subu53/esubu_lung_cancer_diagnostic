import streamlit as st
import requests
from PIL import Image
import io

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Esubu Tech - Lung Cancer Diagnostic AI",
    page_icon="🫁",
    layout="wide"
)

# --- CUSTOM CSS (BRANDING) ---
# Enforcing Esubu Tech Red/Green and Logo placement
st.markdown("""
    <style>
    .main-header {
        font-family: 'Arial', sans-serif;
        color: #1a5e20; /* Esubu Green */
    }
    .stButton>button {
        background-color: #d32f2f; /* Esubu Red */
        color: white;
        border-radius: 5px;
    }
    .disclaimer {
        font-size: 0.8em;
        color: #555;
        border-left: 3px solid #d32f2f;
        padding-left: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR (METADATA) ---
with st.sidebar:
    # Placeholder for your logo (Ensure you have a file named 'logo.png' or comment this out)
    # st.image("logo.png", width=150) 
    st.title("Project Metadata")
    st.info("""
    **Student:** Mutuku Sammy Subu
    **Reg No:** 23/07291
    **Supervisor:** Gladys Mange
    **Institution:** KCA University
    """)
    st.markdown("---")
    st.write("**Contact:** +254 720 811 346")
    st.write("**Web:** www.esubutech.online")

# --- MAIN INTERFACE ---
st.title("🫁 Lung Cancer Diagnostic AI System")
st.markdown("**Powered by MedGemma 1.5 (Multimodal) & Esubu Tech**")
st.markdown("---")

# --- CONNECTION SETTINGS ---
# ⚠️ THIS IS THE LINK FROM YOUR RUNNING NOTEBOOK
API_URL = "https://natalie-uninoculable-gala.ngrok-free.dev/analyze"

# --- UPLOAD SECTION ---
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("1. Upload Scan")
    uploaded_file = st.file_uploader("Upload Chest CT Slice or X-Ray", type=['png', 'jpg', 'jpeg'])

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Scan Preview", use_container_width=True)

with col2:
    st.subheader("2. AI Clinical Analysis")
    
    if uploaded_file:
        if st.button("RUN DIAGNOSIS"):
            with st.spinner("Connecting to Esubu Tech AI Engine..."):
                try:
                    # Prepare the file for the API
                    # We need to reset the file pointer to the beginning
                    uploaded_file.seek(0)
                    files = {"file": uploaded_file}
                    
                    # Send to your Kaggle Backend
                    response = requests.post(API_URL, files=files)
                    
                    if response.status_code == 200:
                        result = response.json()
                        
                        # --- NEW DEBUGGING BLOCK ---
                        if "error" in result:
                            st.error(f"⚠️ AI Engine Error: {result['error']}")
                            st.info("Tip: Check your Kaggle Notebook logs for more details.")
                        else:
                            st.success("Analysis Complete")
                            st.markdown("### 📋 Findings")
                            st.write(result.get("diagnosis", "No diagnosis returned."))
                            
                            st.markdown("---")
                            st.markdown('<div class="disclaimer">⚠️ <b>DISCLAIMER:</b> ... </div>', unsafe_allow_html=True)
                        # ---------------------------
                        
                    else:
                        st.error(f"Server Error: {response.status_code}")
                        
                except Exception as e:
                    st.error(f"Connection Failed: {e}")
                    st.info("Tip: Ensure the Kaggle notebook is still running!")

    else:
        st.info("Please upload an image to begin analysis.")

# --- FOOTER ---
st.markdown("---")

st.markdown("© 2026 Esubu Tech | KCA University Final Year Project")

