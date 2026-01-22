import streamlit as st
import cv2
import tempfile
import numpy as np
from accident_detection import detect_accident
from sendmail import send_frame_via_email

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Computer Vision-Based Intelligent Road Safety System",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- SESSION STATE ----------------
if "analysis_running" not in st.session_state:
    st.session_state.analysis_running = False

if "email_sent" not in st.session_state:
    st.session_state.email_sent = False

# ---------------- UI ----------------
st.title("🚦 Computer Vision-Based Intelligent Road Safety System")

tab1, tab2 = st.tabs(["Home", "Video Analysis"])

with tab1:
    st.subheader("Project Overview")
    st.markdown("""
    - **Accident Detection**
    """)

with tab2:

    video_file = st.file_uploader("Upload Traffic Video", type=["mp4", "avi", "mov"])

    if video_file:

        tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
        tfile.write(video_file.read())
        video_path = tfile.name

        start, stop = st.columns(2)

        if start.button("Start Analysis", disabled=st.session_state.analysis_running):
            st.session_state.analysis_running = True
            st.session_state.email_sent = False

        if stop.button("Stop", disabled=not st.session_state.analysis_running):
            st.session_state.analysis_running = False
            st.experimental_rerun()

        frame_box = st.empty()
        status_box = st.empty()

        if st.session_state.analysis_running:

            cap = cv2.VideoCapture(video_path)
            status_box.info("Running Accident Detection...")

            while cap.isOpened() and st.session_state.analysis_running:
                ret, frame = cap.read()
                if not ret:
                    break

                accident, _, annotated = detect_accident(frame)

                if accident:
                    status_box.error("ACCIDENT DETECTED!")

                    if not st.session_state.email_sent:
                        print(">>> ACCIDENT CONFIRMED — SENDING EMAIL")
                        send_frame_via_email(annotated, (17.385044, 78.486671))
                        st.session_state.email_sent = True
                else:
                    status_box.info("Monitoring...")

                frame_box.image(cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB), width='stretch')

            cap.release()

            st.session_state.analysis_running = False
            st.success("Analysis Completed")