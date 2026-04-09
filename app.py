import streamlit as st
from agent import run_agent
from pdf_generator import create_pdf
import pandas as pd
import matplotlib.pyplot as plt

st.title("AI Performance Review Agent")

name = st.text_input("Employee Name")
self_review = st.text_area("Self Review")
manager_review = st.text_area("Manager Feedback")
peer_review = st.text_area("Peer Feedback")

if st.button("Generate Review"):
    report, scores = run_agent(name, self_review, manager_review, peer_review)

    st.subheader("Performance Report")
    st.text(report)

    df = pd.DataFrame(list(scores.items()), columns=["Category", "Score"])

    st.subheader("Performance Chart")
    fig, ax = plt.subplots()
    ax.bar(df["Category"], df["Score"])
    st.pyplot(fig)

    pdf_file = create_pdf(report)

    with open(pdf_file, "rb") as f:
        st.download_button("Download PDF", f, file_name="report.pdf") 
        