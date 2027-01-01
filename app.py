
import streamlit as st
import pandas as pd
import sqlite3

# Page configuration
st.set_page_config(
    page_title="SpendSense AI",
    page_icon="💰",
    layout="wide"
)

# Database connection
conn = sqlite3.connect("expenses.db")

# Create table if it doesn't exist
conn.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    date TEXT NOT NULL,
    description TEXT
)
""")
conn.commit()

# Dashboard heading
st.title("SpendSense AI")
st.subheader("Smart Personal Finance Analyzer")

st.write("Track your expenses and understand your spending habits.")

st.divider()

# Add expense section
st.header("Add New Expense")

with st.form("expense_form"):

    amount = st.number_input(
        "Expense Amount (₹)",
        min_value=1.0,
        step=10.0
    )

    category = st.selectbox(
        "Select Category",
        [
            "Food",
            "Travel",
            "Shopping",
            "Education",
            "Entertainment",
            "Bills",
            "Healthcare",
            "Other"
        ]
    )

    expense_date = st.date_input("Expense Date")

    description = st.text_input(
        "Description",
        placeholder="Example: Lunch at college"
    )

    submitted = st.form_submit_button("Add Expense")

    if submitted:

        conn.execute(
            """
            INSERT INTO expenses
            (amount, category, date, description)
            VALUES (?, ?, ?, ?)
            """,
            (
                amount,
                category,
                expense_date.isoformat(),
                description
            )
        )

        conn.commit()

        st.success("Expense added successfully!")
        st.rerun()

st.divider()

# Fetch expenses
df = pd.read_sql_query(
    "SELECT * FROM expenses ORDER BY date DESC, id DESC",
    conn
)

# Dashboard analytics
st.header("Expense Overview")

if not df.empty:

    total_expenses = df["amount"].sum()

    current_month = pd.Timestamp.today().strftime("%Y-%m")

    monthly_expenses = df[
        df["date"].str.startswith(current_month)
    ]["amount"].sum()

    total_transactions = len(df)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Expenses", f"₹{total_expenses:,.2f}")
    col2.metric("This Month", f"₹{monthly_expenses:,.2f}")
    col3.metric("Transactions", total_transactions)

    st.divider()

    st.header("Expense History")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No expenses added yet. Start by adding your first expense!")

conn.close()
