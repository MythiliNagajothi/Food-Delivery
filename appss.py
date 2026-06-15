import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

# MySQL Connection
engine = create_engine(
    "mysql+pymysql://root:Vehapraha%402010@localhost:3306/Online_Food_Delivery"
)

st.set_page_config(
    page_title="Food Delivery Analytics Dashboard",
    layout="wide"
)

st.title("🍔 Food Delivery Analytics Dashboard")
st.markdown("### Customer, Revenue & Delivery Performance Insights")

st.markdown("---")

# Load data
df = pd.read_sql("SELECT * FROM food_orders", engine)

# KPIs
total_orders = len(df)

total_revenue = df['Final_Amount'].sum()

avg_order_value = df['Order_Value'].mean()

avg_delivery_time = df['Delivery_Time_Min'].mean()

avg_delivery_rating = df['Delivery_Rating'].mean()

cancellation_rate = (
    (df['Order_Status'] == 'Cancelled').sum()
    / len(df)
) * 100

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📦 Total Orders", f"{total_orders:,}")

with col2:
    st.metric("💰 Total Revenue", f"₹{total_revenue:,.0f}")

with col3:
    st.metric("🛒 Avg Order Value", f"₹{avg_order_value:.2f}")

col4, col5, col6 = st.columns(3)

with col4:
    st.metric("🚚 Avg Delivery Time", f"{avg_delivery_time:.1f} Min")

with col5:
    st.metric("❌ Cancellation Rate", f"{cancellation_rate:.2f}%")

with col6:
    st.metric("⭐ Avg Delivery Rating", f"{avg_delivery_rating:.2f}")



   
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

orders_trend = (
    df.groupby(df['Order_Date'].dt.month_name())['Order_ID']
      .count()
      .reset_index(name='Total_Orders')
)

st.subheader("📦 Monthly Orders Trend")

fig, ax = plt.subplots(figsize=(8,4))

st.line_chart(
    orders_trend.set_index('Order_Date')
)

revenue_trend = (
    df.groupby(df['Order_Date'].dt.month_name())['Final_Amount']
      .sum()
      .reset_index()
)

st.subheader("💰 Monthly Revenue Trend")

fig, ax = plt.subplots(figsize=(4,2))

st.line_chart(
    revenue_trend.set_index('Order_Date')
)

avg_order = (
    df.groupby('Cuisine_Type')['Order_Value']
      .mean()
      .sort_values(ascending=False)
      .head(10)
)

st.subheader("🛒 Average Order Value by Cuisine")

fig, ax = plt.subplots(figsize=(4,2))

st.bar_chart(avg_order)

delivery_time = (
    df.groupby('City')['Delivery_Time_Min']
      .mean()
      .sort_values(ascending=False)
)

st.subheader("🚚 Average Delivery Time by City")

fig, ax = plt.subplots(figsize=(4,2))

st.bar_chart(delivery_time)

cancel_data = (
    df['Order_Status']
      .value_counts()
      .reset_index()
)

cancel_data.columns = ['Status', 'Count']

st.subheader("❌ Order Status Distribution")

fig, ax = plt.subplots(figsize=(4,2))

st.bar_chart(
    cancel_data.set_index('Status')
)

fig, ax = plt.subplots(figsize=(4,2))

sns.histplot(df['Delivery_Rating'], bins=5, ax=ax)

ax.tick_params(axis='both', labelsize=6)
ax.set_xlabel("Rating", fontsize=6)
ax.set_ylabel("Count", fontsize=6)
ax.set_title("Delivery Ratings", fontsize=8)

plt.tight_layout()

st.pyplot(fig)

