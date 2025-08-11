import streamlit as st
import pandas as pd
import plotly.express as px

st.title("AI Dataset Explorer (Free Version)")
st.write("Upload a CSV file and preview your data.")

uploaded_file = st.file_uploader("Upload CSV", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("### Preview of your dataset")
    st.dataframe(df.head())
