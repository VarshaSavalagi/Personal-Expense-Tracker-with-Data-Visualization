import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import sys
import os

# =========================================================
# FIX PROJECT IMPORT PATH
# =========================================================
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from config import DATA_PATH

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💸",
    layout="centered"
)

# =========================================================
# CUSTOM CSS (REDUCE SIZE)
# =========================================================
st.markdown("""
<style>

.main {
    padding-top: 1rem;
    padding-bottom: 1rem;
}

.block-container {
    max-width: 900px;
    padding-top: 1rem;
    padding-bottom: 1rem;
}

h1 {
    font-size: 34px !important;
    text-align: center;
}

h2, h3 {
    font-size: 22px !important;
}

[data-testid="metric-container"] {
    padding: 10px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# TITLE
# =========================================================
st.title("💸 Personal Expense Tracker")

st.markdown("---")

# =========================================================
# LOAD DATA
# =========================================================
try:
    df = pd.read_csv(DATA_PATH)

    df["Date"] = pd.to_datetime(df["Date"])

    df["Month"] = df["Date"].dt.to_period("M").astype(str)

    st.success("✅ Expense Data Loaded Successfully")

except Exception as e:
    st.error(f"Error Loading Data: {e}")
    st.stop()

# =========================================================
# DATA PREVIEW
# =========================================================
st.subheader("📊 Dataset Preview")

st.dataframe(
    df.head(10),
    use_container_width=True,
    height=250
)

# =========================================================
# KPI SECTION
# =========================================================
total_expense = df["Amount"].sum()

highest_category = (
    df.groupby("Category")["Amount"]
    .sum()
    .idxmax()
)

avg_daily_spend = (
    df.groupby("Date")["Amount"]
    .sum()
    .mean()
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "💰 Total Expense",
    f"₹{total_expense:,.0f}"
)

col2.metric(
    "🔥 Top Category",
    highest_category
)

col3.metric(
    "📅 Avg Daily Spend",
    f"₹{avg_daily_spend:,.0f}"
)

st.markdown("---")

# =========================================================
# CATEGORY BAR CHART
# =========================================================
st.subheader("📌 Category Wise Spending")

category_data = (
    df.groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
)

fig1, ax1 = plt.subplots(figsize=(5, 2.5))

ax1.bar(
    category_data.index,
    category_data.values
)

ax1.set_title("Category Spending", fontsize=12)

ax1.set_xlabel("Category", fontsize=9)

ax1.set_ylabel("Amount", fontsize=9)

plt.xticks(rotation=25, fontsize=8)

plt.yticks(fontsize=8)

plt.tight_layout()

st.pyplot(fig1)

# =========================================================
# MONTHLY TREND
# =========================================================
st.subheader("📈 Monthly Spending Trend")

monthly_data = (
    df.groupby("Month")["Amount"]
    .sum()
    .reset_index()
)

fig2, ax2 = plt.subplots(figsize=(5, 2.5))

ax2.plot(
    monthly_data["Month"],
    monthly_data["Amount"],
    marker="o",
    linewidth=2
)

ax2.set_title("Monthly Trend", fontsize=12)

ax2.set_xlabel("Month", fontsize=9)

ax2.set_ylabel("Amount", fontsize=9)

plt.xticks(rotation=25, fontsize=8)

plt.yticks(fontsize=8)

plt.tight_layout()

st.pyplot(fig2)

# =========================================================
# PAYMENT METHOD PIE CHART
# =========================================================
st.subheader("💳 Payment Method Analysis")

payment_data = (
    df.groupby("Payment_Method")["Amount"]
    .sum()
)

fig3, ax3 = plt.subplots(figsize=(3.5, 3.5))

ax3.pie(
    payment_data.values,
    labels=payment_data.index,
    autopct="%1.1f%%",
    textprops={"fontsize": 8}
)

ax3.set_title("Payment Methods", fontsize=11)

plt.tight_layout()

st.pyplot(fig3)

# =========================================================
# DAILY SPENDING TREND
# =========================================================
st.subheader("📅 Last 30 Days Spending")

daily_data = (
    df.groupby("Date")["Amount"]
    .sum()
    .reset_index()
)

daily_data = daily_data.tail(30)

fig4, ax4 = plt.subplots(figsize=(5.5, 2.5))

ax4.plot(
    daily_data["Date"],
    daily_data["Amount"],
    marker="o",
    linewidth=1.5
)

ax4.set_title("Daily Trend", fontsize=12)

ax4.set_xlabel("Date", fontsize=9)

ax4.set_ylabel("Amount", fontsize=9)

plt.xticks(rotation=25, fontsize=7)

plt.yticks(fontsize=8)

plt.tight_layout()

st.pyplot(fig4)

# =========================================================
# FOOTER
# =========================================================
st.markdown("---")

st.caption(
    "✅ Personal Expense Tracker with Data Visualization"
)