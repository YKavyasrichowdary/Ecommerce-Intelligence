import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(page_title="E-Commerce Executive Intelligence",page_icon="📊",layout="wide")
st.markdown("""<style>
.stApp{background:#0b1020;color:#e8edf7}
[data-testid="stSidebar"]{background:#111a2e}
div[data-testid="metric-container"]{background:#151f35;border:1px solid #263550;padding:14px;border-radius:13px}
h1,h2,h3{color:#f3f6fc!important}
</style>""",unsafe_allow_html=True)
df=pd.read_csv("data/ecommerce_sales.csv",parse_dates=["Order_Date"])
st.title("📊 E-Commerce Executive Intelligence")
st.caption("Executive sales analytics | Synthetic portfolio dataset")

with st.sidebar:
    cities=st.multiselect("City",sorted(df.City.unique()),default=sorted(df.City.unique()))
    cats=st.multiselect("Category",sorted(df.Category.unique()),default=sorted(df.Category.unique()))
    channels=st.multiselect("Channel",sorted(df.Sales_Channel.unique()),default=sorted(df.Sales_Channel.unique()))
    dates=st.date_input("Date range",(df.Order_Date.min().date(),df.Order_Date.max().date()))
d=df[df.City.isin(cities)&df.Category.isin(cats)&df.Sales_Channel.isin(channels)&df.Order_Date.between(pd.Timestamp(dates[0]),pd.Timestamp(dates[1]))]
if d.empty: st.warning("No data for selected filters."); st.stop()
rev,profit,orders=d.Revenue.sum(),d.Profit.sum(),d.Order_ID.nunique()
a,b,c,e=st.columns(4); a.metric("Revenue",f"₹{rev:,.0f}"); b.metric("Profit",f"₹{profit:,.0f}"); c.metric("Orders",f"{orders:,}"); e.metric("Profit margin",f"{profit/rev:.1%}")
d=d.copy(); d["Month"]=d.Order_Date.dt.to_period("M").astype(str)
l,r=st.columns(2)
with l:
 st.subheader("Revenue and profit trend"); st.plotly_chart(px.line(d.groupby("Month",as_index=False)[["Revenue","Profit"]].sum(),x="Month",y=["Revenue","Profit"],markers=True,template="plotly_dark"),use_container_width=True)
with r:
 st.subheader("Revenue by category"); st.plotly_chart(px.bar(d.groupby("Category",as_index=False).Revenue.sum(),x="Category",y="Revenue",color="Revenue",template="plotly_dark"),use_container_width=True)
l,r=st.columns(2)
with l: st.subheader("City performance"); st.plotly_chart(px.bar(d.groupby("City",as_index=False).Revenue.sum(),x="City",y="Revenue",color="Revenue",template="plotly_dark"),use_container_width=True)
with r: st.subheader("Product mix"); st.plotly_chart(px.treemap(d.groupby("Product",as_index=False).Revenue.sum(),path=["Product"],values="Revenue",template="plotly_dark"),use_container_width=True)
st.subheader("Filtered transaction detail"); st.dataframe(d,use_container_width=True,hide_index=True)
st.download_button("Download filtered CSV",d.to_csv(index=False).encode(),"filtered_sales.csv")
