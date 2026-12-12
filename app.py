import streamlit as st
import pandas as pd
import seaborn as sns


st.set_page_config(page_title="Superstore", page_icon=":bar_chart:", layout="wide")

st.title(":bar_chart: Sample Superstore EDA")

# Read data from csv file
data = pd.read_csv("./data/Sample-Superstore.csv")
data["Order Date"] = pd.to_datetime(data["Order Date"])

# Create side bar
st.sidebar.header("Choose your filter: ")

# Create your Region
region = st.sidebar.multiselect("Pick your Region", data["Region"].unique())

if not region:
    data2 = data.copy()
else:
    # Create separate dataset for region
    data2 = data[data["Region"].isin(region)]

state = st.sidebar.multiselect("Pick the State", data2["State"].unique())

if state:
    data2 = data2[data2["State"].isin(state)]

city = st.sidebar.multiselect("Pick the city", data2["City"].unique())

# Filter the data based on Region, State, and City
# if not region and not state and not city:
#     filtered_data = data
# elif not state and not city:
#     filtered_data = data[data["Region"]]

if city:
    data2 = data2[data2["City"].isin(city)]

col1, col2 = st.columns((2))

# Column chart
with col1:
    st.subheader("Category-wise Sales")
    category_df = data2.groupby(by=["Category"], as_index=False)["Sales"].sum()
    chart = sns.catplot(data=category_df, x="Category", y="Sales", kind="bar")
    chart.set(title="Category-wise Sales")
    st.pyplot(chart.figure)

with col2:
    st.subheader("Region-wise Sales")
    region_sales = data2.groupby(by="Region", as_index=False)["Sales"].sum()
    chart = sns.catplot(data=region_sales, x="Region", y="Sales", kind="bar")
    chart.set(title="Region-wise Sales")
    st.pyplot(chart.figure)


data2["month_year"] = data2["Order Date"].dt.to_period("M")
linechart = pd.DataFrame(data2.groupby(data2["month_year"].dt.strftime("%Y-%b"))["Sales"].sum()).reset_index()
st.subheader("Time Series Analysis")
chart = sns.relplot(data=linechart, x="month_year", y="Sales", kind="line", height=6, aspect=10 / 6)
chart.set(title="Sales Over Time")
chart.set_xticklabels(rotation=45)
st.pyplot(chart.figure)

st.subheader("Hierachical View of Sales")
treemap_data = data2.groupby(["Region", "Category"])["Sales"].sum().unstack()
st.dataframe(treemap_data.style.background_gradient(cmap="viridis"))

st.subheader("Sales vs Profit")
chart = sns.relplot(data=data2, x="Sales", y="Profit", size="Quantity", sizes=(20, 200), kind="scatter")
chart.set(title="Sales vs Profit")
st.pyplot(chart.figure)

csv = data2.to_csv(index=False).encode('utf-8')
st.download_button('Download Data', data=csv, file_name="Data.csv", mime="text/csv")
