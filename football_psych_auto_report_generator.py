import streamlit as st
import pandas as pd
import numpy as np
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

st.set_page_config(page_title="Football Psychological Assessment", layout="wide")

st.title("🏆 Football Psychological Assessment")
st.write("""
Please answer each statement honestly on a 1–5 scale:
1 = Strongly Disagree | 2 = Disagree | 3 = Neutral | 4 = Agree | 5 = Strongly Agree
""")

# === Example subset of questions (replace with your 60) ===
questions = {
    1: "I can stay calm when my team concedes a goal late in the game.",
    2: "I train hard even when I'm tired.",
    3: "I enjoy competing against stronger opponents.",
}

responses = {}
for q_num, text in questions.items():
    responses[q_num] = st.slider(text, 1, 5, 3, key=f"q{q_num}")

if st.button("Submit and Generate Report"):
    df = pd.DataFrame(list(responses.items()), columns=["Question", "Response"])

    # === Example scoring logic ===
    drive_commitment = np.mean([responses[1], responses[2]])
    competitive_edge = responses[3]
    overall_index = np.mean([drive_commitment, competitive_edge])

    st.subheader("Your Results")
    st.write(f"**Drive & Commitment:** {drive_commitment:.2f}")
    st.write(f"**Competitive Edge:** {competitive_edge:.2f}")
    st.write(f"**Overall Psychological Readiness Index:** {overall_index:.2f}")

    # === PDF generation ===
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    c.drawString(100, 800, "Football Psychological Assessment Report")
    c.drawString(100, 780, f"Drive & Commitment: {drive_commitment:.2f}")
    c.drawString(100, 765, f"Competitive Edge: {competitive_edge:.2f}")
    c.drawString(100, 750, f"Overall Index: {overall_index:.2f}")
    c.save()
    buffer.seek(0)

    st.download_button(
        label="📄 Download PDF Report",
        data=buffer,
        file_name="psych_assessment_report.pdf",
        mime="application/pdf",
    )
