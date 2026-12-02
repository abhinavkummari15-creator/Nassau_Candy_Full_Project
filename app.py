import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Nassau Candy | Profitability", page_icon="🍬", layout="wide")
st.title("🍬 Nassau Candy Distributor")
st.subheader("Product Profitability Analysis")
st.caption("Business Analyst Internship Project | Interactive sales, cost and gross-profit analysis")

DEFAULT_FILE = Path(__file__).parent / "data" / "Nassau_Candy_Cleaned.csv"
uploaded = st.sidebar.file_uploader("Upload a CSV (optional)", type=["csv"])
if uploaded is not None:
    df = pd.read_csv(uploaded)
elif DEFAULT_FILE.exists():
    df = pd.read_csv(DEFAULT_FILE)
else:
    st.error("Dataset not found. Place Nassau_Candy_Cleaned.csv in the data folder.")
    st.stop()

required = ["Order Date","Division","Product Name","Sales","Cost","Gross Profit","Units"]
missing = [c for c in required if c not in df.columns]
if missing:
    st.error(f"Missing required columns: {', '.join(missing)}")
    st.stop()

df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
for c in ["Sales","Cost","Gross Profit","Units"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")
df = df.dropna(subset=["Order Date","Division","Product Name","Sales","Cost","Gross Profit","Units"])
df["Gross Margin %"] = df["Gross Profit"].div(df["Sales"].replace(0, pd.NA))*100
df["Profit per Unit"] = df["Gross Profit"].div(df["Units"].replace(0, pd.NA))
date_min, date_max = df["Order Date"].min().date(), df["Order Date"].max().date()
st.sidebar.header("Filters")
date_range = st.sidebar.date_input("Order date range", value=(date_min,date_max), min_value=date_min, max_value=date_max)
divisions = sorted(df["Division"].dropna().unique())
selected_divisions = st.sidebar.multiselect("Division", divisions, default=divisions)
search = st.sidebar.text_input("Search product")
min_margin = st.sidebar.slider("Minimum gross margin (%)", 0, 100, 0)
mask = df["Division"].isin(selected_divisions)
if isinstance(date_range, tuple) and len(date_range)==2:
    mask &= df["Order Date"].dt.date.between(date_range[0],date_range[1])
if search:
    mask &= df["Product Name"].str.contains(search, case=False, na=False)
f = df.loc[mask].copy()
if f.empty:
    st.warning("No records match the selected filters.")
    st.stop()

sales, cost, profit, units = f["Sales"].sum(), f["Cost"].sum(), f["Gross Profit"].sum(), f["Units"].sum()
margin = profit/sales*100 if sales else 0
a,b,c,d = st.columns(4)
a.metric("Total Sales",f"${sales:,.2f}")
b.metric("Total Cost",f"${cost:,.2f}")
c.metric("Gross Profit",f"${profit:,.2f}")
d.metric("Gross Margin",f"{margin:.2f}%")
st.metric("Units Sold",f"{units:,.0f}")

p = f.groupby(["Division","Product Name"],as_index=False).agg(Sales=("Sales","sum"),Cost=("Cost","sum"),Gross_Profit=("Gross Profit","sum"),Units=("Units","sum"))
p["Gross_Margin_%"] = p["Gross_Profit"]/p["Sales"]*100
p["Profit_per_Unit"] = p["Gross_Profit"]/p["Units"].replace(0,pd.NA)
p_view = p[p["Gross_Margin_%"] >= min_margin].copy()
st.subheader("Product profitability leaderboard")
st.dataframe(p_view.sort_values("Gross_Profit",ascending=False),use_container_width=True,hide_index=True)
left,right=st.columns(2)
left.plotly_chart(px.bar(p_view.nlargest(10,"Gross_Profit"),x="Product Name",y="Gross_Profit",color="Division",title="Top products by gross profit"),use_container_width=True)
right.plotly_chart(px.bar(p_view.nlargest(10,"Gross_Margin_%"),x="Product Name",y="Gross_Margin_%",color="Division",title="Highest gross margins"),use_container_width=True)
dv=f.groupby("Division",as_index=False).agg(Sales=("Sales","sum"),Gross_Profit=("Gross Profit","sum"),Cost=("Cost","sum"))
dv["Gross_Margin_%"]=dv["Gross_Profit"]/dv["Sales"]*100
st.subheader("Division performance")
st.plotly_chart(px.bar(dv,x="Division",y=["Sales","Gross_Profit"],barmode="group"),use_container_width=True)
st.plotly_chart(px.bar(dv,x="Division",y="Gross_Margin_%",title="Gross margin by division"),use_container_width=True)
st.subheader("Cost and margin diagnostics")
st.plotly_chart(px.scatter(p_view,x="Sales",y="Gross_Margin_%",size="Gross_Profit",color="Division",hover_name="Product Name"),use_container_width=True)
st.subheader("Profit concentration")
pareto=p_view.sort_values("Gross_Profit",ascending=False).copy()
if pareto["Gross_Profit"].sum():
    pareto["Cumulative Profit %"]=pareto["Gross_Profit"].cumsum()/pareto["Gross_Profit"].sum()*100
    st.plotly_chart(px.line(pareto,x="Product Name",y="Cumulative Profit %",markers=True),use_container_width=True)
st.subheader("Monthly trend")
f["Month"]=f["Order Date"].dt.to_period("M").astype(str)
monthly=f.groupby("Month",as_index=False).agg(Sales=("Sales","sum"),Gross_Profit=("Gross Profit","sum"))
st.plotly_chart(px.line(monthly,x="Month",y=["Sales","Gross_Profit"],markers=True),use_container_width=True)
st.caption("Interpretation note: margin is calculated as gross profit divided by sales. Validate unusual shipping dates before using this dataset for delivery or logistics conclusions.")
