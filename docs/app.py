import streamlit as st
import requests
from decimal import Decimal

API_BASE_URL = "https://<your-render-app>.onrender.com"

st.set_page_config(page_title="Expense Tracker", layout="centered")

st.title("💰 Expense Tracker")

# ---------------------------
# Add Expense Form
# ---------------------------
st.header("Add Expense")

with st.form("expense_form"):
    amount = st.number_input("Amount", min_value=0.0, format="%.2f")
    category = st.text_input("Category")
    description = st.text_input("Description")
    date = st.date_input("Date")

    submitted = st.form_submit_button("Add Expense")

    if submitted:
        try:
            response = requests.post(
                f"{API_BASE_URL}/expenses",
                headers={
                    "Content-Type": "application/json",
                    "Idempotency-Key": st.session_state.get(
                        "idempotency_key", str(st.session_state.setdefault("id", st.session_state.get("id", None)))
                    ) or str(__import__("uuid").uuid4())
                },
                json={
                    "amount": str(Decimal(str(amount))),
                    "category": category,
                    "description": description,
                    "date": str(date),
                },
                timeout=10,
            )
            response.raise_for_status()
            st.success("Expense added successfully!")
        except Exception as e:
            st.error(f"Failed to add expense: {e}")

# ---------------------------
# Filters
# ---------------------------
st.header("Expenses")

category_filter = st.text_input("Filter by category")
sort = st.selectbox("Sort", ["None", "Newest first"])

params = {}
if category_filter:
    params["category"] = category_filter
if sort == "Newest first":
    params["sort"] = "date_desc"

# ---------------------------
# Fetch Expenses
# ---------------------------
try:
    response = requests.get(
        f"{API_BASE_URL}/expenses",
        params=params,
        timeout=10,
    )
    response.raise_for_status()
    expenses = response.json()
except Exception as e:
    st.error(f"Failed to load expenses: {e}")
    expenses = []

# ---------------------------
# Display Table + Total
# ---------------------------
if expenses:
    total = sum(Decimal(str(e["amount"])) for e in expenses)

    st.table(
        [
            {
                "Date": e["date"],
                "Category": e["category"],
                "Description": e["description"],
                "Amount": f"₹{e['amount']}",
            }
            for e in expenses
        ]
    )

    st.subheader(f"Total: ₹{total:.2f}")
else:
    st.info("No expenses found.")
