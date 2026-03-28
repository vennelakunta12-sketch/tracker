import streamlit as st
from datetime import date

st.set_page_config(page_title="Expense Tracker", layout="wide")
st.title("💰 Personal Expense Tracker")

# ---------------- SESSION STATE ---------------- #
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# ---------------- DARK MODE ---------------- #
dark_mode = st.toggle("🌙 Dark Mode")

if dark_mode:
    st.markdown("""
        <style>
        body { background-color: #0E1117; color: white; }
        </style>
    """, unsafe_allow_html=True)

# ---------------- BUDGET INPUT ---------------- #
budget = st.number_input("💳 Set Your Budget", min_value=0, value=1000)

# ---------------- LAYOUT ---------------- #
col1, col2 = st.columns(2)

# ---------------- FORM ---------------- #
with col1:
    st.subheader("➕ Add Expense")
    with st.form("expense_form"):
        title = st.text_input("Expense Title")
        amount = st.number_input("Amount", min_value=0)
        category = st.selectbox("Category", ["Food", "Travel", "Shopping", "Bills"])
        expense_date = st.date_input("Date", value=date.today())

        add = st.form_submit_button("Add Expense")

        if add:
            st.session_state.expenses.append({
                "title": title,
                "amount": amount,
                "category": category,
                "date": expense_date
            })
            st.success("Expense Added!")

# ---------------- DISPLAY ---------------- #
with col2:
    st.subheader("📊 Expense Summary")

    if st.session_state.expenses:
        total = sum(item["amount"] for item in st.session_state.expenses)
        st.write(f"💵 Total Expense: ₹{total}")

        # Budget check
        if total > budget:
            st.error("⚠️ Budget Exceeded!")
        else:
            st.success("✅ Within Budget")

        # Toggle details
        show_details = st.toggle("Show Detailed Expenses")

        if show_details:
            for item in st.session_state.expenses:
                st.write(
                    f"{item['date']} - {item['title']} - ₹{item['amount']} ({item['category']})"
                )

        # Filter
        category_filter = st.selectbox(
            "Filter by Category",
            ["All", "Food", "Travel", "Shopping", "Bills"]
        )

        if category_filter != "All":
            filtered = [
                e for e in st.session_state.expenses
                if e["category"] == category_filter
            ]

            st.write("Filtered Results:")
            for item in filtered:
                st.write(
                    f"{item['date']} - {item['title']} - ₹{item['amount']}"
                )
app.py> streamlit run app.py
    else:
        st.warning("No expenses added yet!")