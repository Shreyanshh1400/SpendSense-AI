import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="SpendSense AI",
    page_icon="💰",
    layout="wide"
)

st.title("SpendSense AI")
st.subheader("Smart Personal Finance Analyzer")

st.write(
    "Track your expenses, analyze spending "
    "habits, and make smarter financial decisions."
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Expenses", "₹0")
col2.metric("Monthly Budget", "₹0")
col3.metric("Potential Savings", "₹0")

st.info(
    "Welcome to SpendSense AI. "
    "Expense tracking features are coming soon!"
)
