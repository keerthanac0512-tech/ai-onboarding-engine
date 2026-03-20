import streamlit as st
from visualization.viz import plot_skill_distribution
from visualization.summary import generate_summary
import pandas as pd

st.title("AI Onboarding Visualization")

# Upload CSV from Member 3
uploaded_file = st.file_uploader("Upload Member 3's CSV output", type="csv")

if uploaded_file:
    # Show file data preview
    st.subheader("CSV Preview")
    df = pd.read_csv(uploaded_file)
    st.dataframe(df)

    # Plot skill distribution
    st.subheader("Skill Distribution Graph")
    plot_skill_distribution(uploaded_file)

    # Show user-wise summary
    st.subheader("User-wise Summary")
    # Capture the summary in Streamlit
    from io import StringIO
    import sys

    buffer = StringIO()
    sys.stdout = buffer
    generate_summary(uploaded_file)
    sys.stdout = sys.__stdout__
    summary_text = buffer.getvalue()
    st.text(summary_text)