import streamlit as st
import pandas as pd
from datetime import date
import os

FILE_NAME = "transactions.csv"


def load_transactions():
    if os.path.exists(FILE_NAME):
        return pd.read_csv(FILE_NAME).fillna("").to_dict("records")
    return []


def save_transactions():
    pd.DataFrame(st.session_state.transactions).to_csv(FILE_NAME, index=False)

# Page Config
st.set_page_config(page_title="Personal Expense Tracker", layout="wide")

# Session State
if "transactions" not in st.session_state:
       st.session_state.transactions = load_transactions()

# Sidebar Navigation
menu = st.sidebar.selectbox(
    "Navigation",
    ["Home", "Add Transaction", "View Transactions", "Summary"]
)

# Home Page
if menu == "Home":
    st.title("Personal Expense Tracker")
    st.write("This app helps you record income and expenses and see where your money goes.")

# Add Transaction Page
elif menu == "Add Transaction":
    st.title("Add Transaction")

    transaction_type = st.selectbox("Select Type", ["Income", "Expense"])

    if transaction_type == "Income":
        category = st.text_input("Income Source")
    else:
        category = st.selectbox(
            "Expense Category",
            ["Food", "Travel", "Shopping", "Bills", "Education", "Medical", "Others"]
        )

    amount = st.number_input("Enter Amount", min_value=0.0)
    transaction_date = st.date_input("Select Date", date.today())
    description = st.text_area("Description")

    if st.button("Add Transaction"):

        if category.strip() == "":
            st.error("Please enter the income source.")

        elif amount <= 0:
            st.error("Amount must be greater than 0.")

        else:
            transaction = {
                "Type": transaction_type,
                "Category": category,
                "Amount": amount,
                "Date": transaction_date,
                "Description": description
            }

            st.session_state.transactions.append(transaction)
            save_transactions()
            st.success("Transaction Added Successfully!")

            # View Transactions Page
elif menu == "View Transactions":
    st.title("Transaction History")

    if st.session_state.transactions:
        df = pd.DataFrame(st.session_state.transactions)
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("No Transactions Available")

# Summary Page
elif menu == "Summary":
    st.title("Financial Summary")

    if st.session_state.transactions:
        df = pd.DataFrame(st.session_state.transactions)

        income_df = df[df["Type"] == "Income"]
        expense_df = df[df["Type"] == "Expense"]

        total_income = income_df["Amount"].sum()
        total_expense = expense_df["Amount"].sum()
        balance = total_income - total_expense

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Income", f"₹ {total_income}")
        col2.metric("Total Expense", f"₹ {total_expense}")
        col3.metric("Balance", f"₹ {balance}")

        st.subheader("Category-wise Expense Summary")

        if not expense_df.empty:
            category_summary = expense_df.groupby("Category")["Amount"].sum()
            st.bar_chart(category_summary)
            st.dataframe(category_summary)
        else:
            st.info("No Expense Data Available")

    else:
        st.warning("No Transactions Available")        
