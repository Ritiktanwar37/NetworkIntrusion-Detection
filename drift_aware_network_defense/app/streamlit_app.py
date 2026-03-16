import streamlit as st
import pandas as pd
import requests
import sys
import subprocess
import time
import os
from pathlib import Path

# Add project root to sys.path
root_path = Path(__file__).resolve().parents[1]
sys.path.append(str(root_path))

# Import custom logger and exception
from src.core.logger import get_logger
from src.core.exceptions import BaseAppException

logger = get_logger(__name__)

# ---------------- BACKEND AUTO START (Robust Implementation) ---------------- #

def is_backend_running(url="http://127.0.0.1:8000/health"):
    try:
        response = requests.get(url, timeout=2)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False

def start_backend():
    if not is_backend_running():
        logger.info("Backend not detected. Starting FastAPI server...")
        
        api_main = root_path / "src" / "api" / "main.py"
        python_exe = sys.executable
        
        try:
            # Start backend as a background process
            subprocess.Popen(
                [python_exe, str(api_main)],
                cwd=str(root_path)
            )
            
            # Smart wait until backend becomes ready
            for i in range(10):
                if is_backend_running():
                    logger.info("Backend started successfully.")
                    return True
                time.sleep(1)
            
            logger.error("Backend failed to start after 10 seconds.")
            return False
        except Exception as e:
            logger.error(f"Error launching backend: {e}")
            return False
    return True

# Initialize backend on startup
start_backend()

# ---------------- STREAMLIT UI ---------------- #

try:
    logger.info("Streamlit app starting")
    st.set_page_config(page_title="Network Security Analysis", page_icon="🛡️", layout="wide")

    # Premium CSS injection
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif;
        }
        
        .main {
            background-color: #0b0f19;
            color: #e2e8f0;
        }
        
        /* Gradient Title */
        .title-gradient {
            background: -webkit-linear-gradient(45deg, #00f2fe, #4facfe);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-size: 3rem;
            font-weight: 800;
            margin-bottom: 0px;
            padding-bottom: 0px;
        }
        
        .subtitle {
            color: #94a3b8;
            font-size: 1.1rem;
            margin-bottom: 2rem;
        }

        /* Glassmorphism Cards */
        .glass-card {
            background: rgba(30, 41, 59, 0.7);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border-radius: 12px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            padding: 20px;
            margin-top: 20px;
            margin-bottom: 20px;
        }
        
        .safe-box {
            background: rgba(16, 185, 129, 0.1);
            border-left: 5px solid #10b981;
            padding: 15px;
            border-radius: 5px;
            margin-top: 10px;
        }
        
        .phishing-box {
            background: rgba(239, 68, 68, 0.1);
            border-left: 5px solid #ef4444;
            padding: 15px;
            border-radius: 5px;
            margin-top: 10px;
        }

        /* Tabs styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 24px;
        }
        .stTabs [data-baseweb="tab"] {
            height: 50px;
            white-space: pre-wrap;
            background-color: transparent;
            border-radius: 4px 4px 0px 0px;
            gap: 1px;
            padding-top: 10px;
            padding-bottom: 10px;
            color: #94a3b8;
        }
        .stTabs [aria-selected="true"] {
            color: #38bdf8 !important;
            border-bottom: 2px solid #38bdf8 !important;
        }
        
        /* Button Styling */
        .stButton>button {
            background: linear-gradient(90deg, #3b82f6 0%, #2563eb 100%);
            color: white;
            border-radius: 8px;
            border: none;
            padding: 12px 28px;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        }
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
            background: linear-gradient(90deg, #60a5fa 0%, #3b82f6 100%);
            color: white;
        }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<p class="title-gradient">🛡️ Phishing Network Sentinel</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Advanced Machine Learning URL & Network Data Threat Analysis</p>', unsafe_allow_html=True)

    st.markdown("---")

    # Two distinct tabs for input
    tab1, tab2 = st.tabs(["🔗 Direct URL Scanner", "📁 Bulk CSV Analysis"])

    # Tab 1: Single URL Predictor
    with tab1:
        st.markdown("### 🌐 Analyze a Suspected URL")
        url_input = st.text_input("Enter the web address to scan", placeholder="e.g., https://secure-login-paypal.com/verify")
        
        if st.button("Deep Scan URL", key="url_btn"):
            if not url_input.strip():
                st.warning("Please enter a valid URL.")
            else:
                with st.spinner("Extracting heuristics and running neural analysis..."):
                    try:
                        api_url = "http://127.0.0.1:8000/api/predict_url"
                        response = requests.post(api_url, json={"url": url_input.strip()})
                        
                        if response.status_code == 200:
                            result_data = response.json()["predictions"]
                            result_df = pd.DataFrame(result_data)
                            
                            pred_val = result_df['predicted_column'].iloc[0]
                            conf_val = result_df['confidence_score'].iloc[0] * 100 if 'confidence_score' in result_df.columns else None
                            
                            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                            col1, col2 = st.columns(2)
                            
                            with col1:
                                if pred_val in [0]: # In our project, 0 is phishing
                                    st.markdown('<div class="phishing-box"><h3>🚨 Malicious / Phishing</h3><p>This URL exhibits strong heuristics of a cyber attack.</p></div>', unsafe_allow_html=True)
                                else:
                                    st.markdown('<div class="safe-box"><h3>✅ Safe / Legitimate</h3><p>No immediate phishing signatures detected.</p></div>', unsafe_allow_html=True)
                            
                            with col2:
                                if conf_val is not None:
                                    st.metric(label="AI Confidence Level", value=f"{conf_val:.2f}%", delta="High Precision" if conf_val > 80 else "Moderate")
                                else:
                                    st.metric(label="AI Confidence Level", value="N/A")
                            st.markdown('</div>', unsafe_allow_html=True)
                            
                            with st.expander("View Raw Heuristic Tensor Data"):
                                def highlight_prediction(val):
                                    if val == 0:
                                        return 'background-color: rgba(239, 68, 68, 0.2); color: #fca5a5;'
                                    else:
                                        return 'background-color: rgba(16, 185, 129, 0.2); color: #6ee7b7;'
                                styled_df = result_df.style.map(highlight_prediction, subset=['predicted_column'])
                                st.dataframe(styled_df, use_container_width=True)
                                
                        else:
                            try:
                                error_detail = response.json().get("error", response.text)
                            except:
                                error_detail = response.text
                            st.error(f"API Error: {error_detail}")
                    except Exception as e:
                        err_msg = str(BaseAppException(e,sys))
                        st.error(f"Backend Server Offline: {err_msg}")


    # Tab 2: Batch CSV Processor
    with tab2:
        st.markdown("### 🗃️ Bulk Predict from Network Features Data")
        
        with st.expander("ℹ️ Formatting Instructions & Templates"):
            st.info("Upload a CSV modeled after the standard Phishing Feature dataset (30 numeric columns).")
            # Provide a sample CSV for download to prevent schema mismatch
            try:
                sample_file = root_path / "src" / "data" / "phisingData.csv"
                sample_df = pd.read_csv(sample_file).head(5)
                if 'Result' in sample_df.columns:
                    sample_df = sample_df.drop(columns=['Result'])
                csv_buffer = sample_df.to_csv(index=False).encode('utf-8')
                
                st.download_button(
                    label="📄 Download Sample Format Template",
                    data=csv_buffer,
                    file_name="sample_network_data.csv",
                    mime="text/csv"
                )
            except Exception as e:
                logger.warning(f"Could not load sample data for download button: {e}")

        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        uploaded_file = st.file_uploader("Drag and drop your network CSV architecture", type=["csv"], key='csv_uploader')
        st.markdown('</div>', unsafe_allow_html=True)

        if uploaded_file is not None:
            try:
                st.write("#### 📊 Initial Preview")
                df = pd.read_csv(uploaded_file)
                logger.info("CSV file loaded successfully into Streamlit dataframe")
                st.dataframe(df.head(), use_container_width=True)
                
                if st.button("Run Batch Inference", key='csv_predict'):
                    logger.info("Predict button clicked")
                    with st.spinner("Processing massive dataset..."):
                        uploaded_file.seek(0)
                        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "text/csv")}
                        
                        try:
                            # Request to fast API endpoint
                            api_url = "http://127.0.0.1:8000/api/predict"
                            response = requests.post(api_url, files=files)
                            
                            if response.status_code == 200:
                                result_data = response.json()["predictions"]
                                result_df = pd.DataFrame(result_data)
                                
                                st.success("Batch Analysis Completed Successfully!")
                                st.markdown("### 📈 Inference Post-Mortem")
                                
                                # In our project, 0 is phishing
                                def highlight_prediction(val):
                                    if val == 0:
                                        return 'background-color: rgba(239, 68, 68, 0.2); color: #fca5a5; font-weight: bold;'
                                    else:
                                        return 'background-color: rgba(16, 185, 129, 0.2); color: #6ee7b7; font-weight: bold;'
                                        
                                # Apply styling to the output dataframe 
                                if 'confidence_score' in result_df.columns:
                                    result_df['confidence_score'] = (result_df['confidence_score'] * 100).round(2).astype(str) + '%'
                                    
                                if 'predicted_column' in result_df.columns:
                                    styled_df = result_df.style.map(highlight_prediction, subset=['predicted_column'])
                                    st.dataframe(styled_df, height=400, use_container_width=True)
                                else:
                                    st.dataframe(result_df, height=400, use_container_width=True)
                                logger.info("Streamlit prediction rendered successfully")
                            else:
                                # Safe parsing of JSON error response from FastAPI
                                try:
                                    error_detail = response.json().get("error", response.text)
                                except:
                                    error_detail = response.text
                                
                                logger.error(f"API returned an error code {response.status_code}: {error_detail}")
                                st.error(f"Inference Error: {error_detail}")
                        except Exception as e:
                            err_msg = str(BaseAppException(e,sys))
                            logger.error(f"Connection/Processing Error in Streamlit: {err_msg}")
                            st.error(f"Cannot reach AI microservice: {err_msg}. Ensure FastAPI is awake.")

            except Exception as e:
                err_msg = str(BaseAppException(e,sys))
                logger.error(f"Data loading error in Streamlit: {err_msg}")
                st.error(f"Corrupted CSV Payload: {err_msg}")

except Exception as e:
    err_msg = str(BaseAppException(e,sys))
    logger.error(f"Critical Streamlit App Error: {err_msg}")
    st.error(f"System Failure: {err_msg}")