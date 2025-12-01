import streamlit as st
from streamlit_option_menu import option_menu
import base64 #background image
from streamlit_lottie import st_lottie  
import requests  
import pandas as pd
import plotly.express as px
#import matplotlib.pyplot as plt
#import seaborn as sns

st.set_page_config(layout="centered",page_title="MediStat",page_icon="🏥")

import streamlit as st

# ------------------ Stylish Sidebar ------------------
import streamlit as st

# ------------------ Initialize Page ------------------
if "page" not in st.session_state:
    st.session_state.page = "🏠 Home"  # default page

# ------------------ Stylish Sidebar ------------------
st.markdown("""
    <style>
        /* Sidebar Background */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #1e2a47 0%, #111827 100%);
            padding-top: 20px;
            border-right: 2px solid #22304d;
        }

        /* Sidebar Title */
        .sidebar-title {
            font-size: 28px;
            font-weight: 800;
            color: #ffffff;
            text-align: center;
            margin-bottom: 10px;
        }

        /* Sidebar Header */
        .sidebar-header {
            font-size: 20px;
            color: #d6d8e1;
            text-align: center;
            margin-bottom: 15px;
        }

        /* Navigation Buttons */
        .nav-btn {
            width: 100%;
            padding: 12px 15px;
            border-radius: 12px;
            background: rgba(255, 255, 255, 0.08);
            color: #e6e8f1;
            font-size: 16px;
            font-weight: 600;
            border: 1px solid rgba(255, 255, 255, 0.15);
            margin-bottom: 10px;
            text-align: left;
            cursor: pointer;
            transition: 0.3s;
        }

        .nav-btn:hover {
            background: rgba(76, 201, 240, 0.2);
            border-color: #4cc9f0;
            transform: translateX(5px);
            box-shadow: 0px 0px 10px #4cc9f0;
        }
        
            .image{
            display: block;
            margin-left: auto;
            margin-right: auto;
            margin-top: 20px;
            width: 80%;
            border-radius: 12px;
            border: 1px solid #4cc9f0;
            filter: drop-shadow(0 0 8px #4cc9f0);
        }

        hr {
            border-top: 2px solid #2d3b55;
            margin: 15px 0;
        }
    </style>
""", unsafe_allow_html=True)

# ------------------ Sidebar Content ------------------

with st.sidebar:
    st.markdown("""
    <p class='sidebar-title' style='
        font-size: 33px;       /* increase size */
        font-weight: 900;      /* bold */
        letter-spacing: 2px;   /* space between letters */
        line-height: 1.5;      /* height of the letters */
        color: #ffffff;
        text-align: center;
    '>🏥 MediStat</p>
""", unsafe_allow_html=True)
    
    st.markdown("""
    <p class='sidebar-title' style='
        font-size: 18px;       /* increase size */
        font-weight: 900;      /* bold */
        letter-spacing: 2px;   /* space between letters */
        line-height: 1.5;      /* height of the letters */
        color: #ffffff;
        text-align: center;
    '>📂 Navigation</p>
""", unsafe_allow_html=True)

    # Navigation buttons (update session_state)
    if st.button("🏠 Home", key="home"):
        st.session_state.page = "🏠 Home"
    if st.button("🔍 Data Analysis", key="analysis"):
        st.session_state.page = "🔍 Data Analysis"
    if st.button("⏳ Filter Option", key="filter"):
        st.session_state.page = "⏳ Filter Option"
    if st.button("📊 Data Visualization", key="visual"):
        st.session_state.page = "📊 Data Visualization"

    st.markdown("<hr>", unsafe_allow_html=True)
    
    # Sidebar Image
    st.image("sidebarimg.png")

# ------------------ Use the Page ------------------
page = st.session_state.page

    #st.info("Developed by Manisha\n\n🔬 Data Science Project\n📅 2025")


if page=="🏠 Home":
    
    st.title("🏥MediStat(Health Care Analysis)")
    st.header("📋 Project Overview:")
    st.markdown(""" 
    This platform provides insights into **health issues across different continents**, 
    helping to analyze global health trends and challenges.
                 """)
    
    st.subheader(" 📊 Features")
    st.error("""
    - Explore datasets continent by continent (Africa, Asia, Europe, America, Oceania).
    - Visualize data through interactive charts and graphs.
    - Compare disease prevalence globally.
    - Gain insights for research, healthcare, and awareness.

    """)

    st.subheader("🎯 Purpose")
    st.warning("""
    - To analyze continent-wise health and disease data.
    - To provide comparative insights into global health.
    - To support research, awareness, and decision-making.
    """)

    st.subheader("🌍 Importance")
    st.success("""
    - Enables global health monitoring and early prevention.
    - Supports policy-making and resource allocation.
    - Highlights regional disease patterns and inequalities.
    - Educates and spreads awareness about health challenges.
    """)

    st.subheader("🛠️ Technologies Used:")
    st.info("""
    - **Python**: For core data processing  
    - **Pandas**: For data manipulation  
    - **Matplotlib / Seaborn**: For static plots  
    - **Plotly**: For interactive charts  
    - **Streamlit**: For creating the dashboard interface  
    """)
#---------------------------------------DATA ANALYSIS-----------------------------------
elif page == "🔍 Data Analysis":
    st.title("📈 Data Analysis")
    st.info("""
    This section provides **in-depth analysis** of the diseases dataset.  
    We uncover trends, patterns, and insights hidden within the data.  

    🔎 Key Highlights:  
    - Summary statistics of disease occurrence.  
    - Continent-wise comparisons and correlations.  
    - Insights to support research and awareness.  

    Our goal is to **transform raw data into knowledge** that can help in better 
    decision-making for global health improvements.  
    """)
    st.header("Dataset of African Continent")
    df1 = pd.read_csv('african.csv')
    df1
    st.header("Dataset of American Continent")
    df2 = pd.read_csv('american.csv')
    df2
    st.header("Dataset of Asia Continent")
    df3 = pd.read_csv('asia.csv')
    df3
    st.header("Dataset of Europe Continent")
    df4 = pd.read_csv('europe.csv')
    df4
    st.header("Dataset of Globe")
    df5 = pd.read_csv('globe.csv')
    df5
    st.header("Dataset of ocean ")
    df6 = pd.read_csv('ocean.csv')
    df6
#-------------------------------------filter data--------------------------------------------------
elif page=="⏳ Filter Option":
    st.title("⏳ Filtered Data")
    st.info("""
Select your filter options below to refine the dataset.  
Filtered results will appear in the table and charts automatically.  
Use multiple filters together to narrow down your analysis.
""")    
    df1 = pd.read_csv('african.csv')
    df2 = pd.read_csv('american.csv')
    df3 = pd.read_csv('asia.csv')
    df4 = pd.read_csv('europe.csv')
    df5 = pd.read_csv('globe.csv')
    df6 = pd.read_csv('ocean.csv')
#------------------------
    st.header("Africa")
    col1,col2,col3=st.columns(3)
    africa_country=col1.multiselect(
         "Select Country/Territory",
         options=df1["Country/Territory"].unique(),
         default=df1["Country/Territory"].unique()
    )
    
    africa_year=col2.multiselect(
        "Select Year",
        options=df1["Year"].unique(),
        default=df1["Year"].unique()
    )

    exclude_cols = ["Unnamed: 0","Country/Territory","Code","Year"]
    available_cols = [col for col in df1.columns if col not in exclude_cols]
    africa_selected_columns = st.multiselect(
    "Select the columns you want to display:",
    options=available_cols,  # show all column names
    default=available_cols,  # default selects all
)  

# ✅ Apply filters
    filtered_africa = df1[
    (df1["Country/Territory"].isin(africa_country)) &
    (df1["Year"].isin(africa_year))
][["Country/Territory", "Year"] + africa_selected_columns]

    new_africa=st.dataframe(filtered_africa)    

#--------------------------------------------------
    st.header("American")  
    col1,col2,col3=st.columns(3)
    america_country=col1.multiselect(
         "Select Country/Territory",
         options=df2["Country/Territory"].unique(),
         default=df2["Country/Territory"].unique()
    )

    america_year=col2.multiselect(
        "Select Years",
        options=df2["Year"].unique(),
        default=df2["Year"].unique()
    )

    exclude_cols1 = ["Unnamed: 0","Country/Territory","Code","Year"]
    available_cols1 = [col for col in df2.columns if col not in exclude_cols1]
    america_selected_column = st.multiselect(
    "Select the column1 you want to display:",
    options=available_cols1,  # show all column names
    default=available_cols1,  # default selects all
)
    # ✅ Apply filters
    filtered_america = df2[
    (df2["Country/Territory"].isin(america_country)) &
    (df2["Year"].isin(america_year))
][["Country/Territory", "Year"] + america_selected_column]

    new_america=st.dataframe(filtered_america)  

#------------------------------------------------------------
    st.header("Asia")
    col1,col2,col3=st.columns(3)
    asia_country=col1.multiselect(
         "Select Country/Territory",
         options=df3["Country/Territory"].unique(),
         default=df3["Country/Territory"].unique()
    ) 

    asia_year=col2.multiselect(
        "Select century",
        options=df3["Year"].unique(),
        default=df3["Year"].unique()
    )  

    exclude_cols2 = ["Unnamed: 0","Country/Territory","Code","Year"]
    available_cols2 = [col for col in df3.columns if col not in exclude_cols2]
    asia_selected_column = st.multiselect(
    "Select the column2 you want to display:",
    options=available_cols2,  # show all column names
    default=available_cols2,  # default selects all
)
# ✅ Apply filters
    filtered_asia = df3[
    (df3["Country/Territory"].isin(asia_country)) &
    (df3["Year"].isin(asia_year))
][["Country/Territory", "Year"] + asia_selected_column]

    new_asia=st.dataframe(filtered_asia)  
#-----------------------------------------------------------------
    st.header("Europe")  
    col1,col2,col3=st.columns(3)
    europe_country=col1.multiselect(
         "Select Country",
         options=df4["Country/Territory"].unique(),
         default=df4["Country/Territory"].unique()
    ) 

    europe_year=col2.multiselect(
        "Select era",
        options=df4["Year"].unique(),
        default=df4["Year"].unique()
    )   

    exclude_cols3 = ["Unnamed: 0","Country/Territory","Code","Year"]
    available_cols3 = [col for col in df4.columns if col not in exclude_cols3]
    europe_selected_column = st.multiselect(
    "Select the column3 you want to display:",
    options=available_cols3,  # show all column names
    default=available_cols3,  # default selects all
)
    # ✅ Apply filters
    filtered_europe = df4[
    (df4["Country/Territory"].isin(europe_country)) &
    (df4["Year"].isin(europe_year))
][["Country/Territory", "Year"] + europe_selected_column]

    new_europe=st.dataframe(filtered_europe)  

#-------------------------------------------------------------------
    st.header("Globe")
    col1,col2,col3=st.columns(3)
    globe_country=col1.multiselect(
         "Select Territory",
         options=df5["Country/Territory"].unique(),
         default=df5["Country/Territory"].unique()
    ) 

    globe_year=col2.multiselect(
        "Select duration",
        options=df5["Year"].unique(),
        default=df5["Year"].unique()
    )       

    exclude_cols4 = ["Unnamed: 0","Country/Territory","Code","Year"]
    available_cols4 = [col for col in df5.columns if col not in exclude_cols4]
    globe_selected_column = st.multiselect(
    "Select the column4 you want to display:",
    options=available_cols4,  # show all column names
    default=available_cols4,  # default selects all
)
# ✅ Apply filters
    filtered_globe = df5[
    (df5["Country/Territory"].isin(globe_country)) &
    (df5["Year"].isin(globe_year))
][["Country/Territory", "Year"] + globe_selected_column]

    new_globe=st.dataframe(filtered_globe)  
#-------------------------------------------------------------------------
    st.header("Ocean")
    col1,col2,col3=st.columns(3)
    ocean_country=col1.multiselect(
         "Select Area",
         options=df6["Country/Territory"].unique(),
         default=df6["Country/Territory"].unique()
    ) 

    ocean_year=col2.multiselect(
        "Select Span",
        options=df6["Year"].unique(),
        default=df6["Year"].unique()
    )       

    exclude_cols5 = ["Unnamed: 0","Country/Territory","Code","Year"]
    available_cols5 = [col for col in df6.columns if col not in exclude_cols5]
    ocean_selected_column = st.multiselect(
    "Select the column5 you want to display:",
    options=available_cols5,  # show all column names
    default=available_cols5,  # default selects all
)
# ✅ Apply filters
    filtered_ocean = df6[
    (df6["Country/Territory"].isin(ocean_country)) &
    (df6["Year"].isin(ocean_year))
][["Country/Territory", "Year"] + ocean_selected_column]

    new_ocean=st.dataframe(filtered_ocean)    
    
#----------------------------------DATA VISUALIZATION----------------------------------    
elif page == "📊 Data Visualization":
    st.title("📊 Data Visualization")
    st.info("""
    Welcome to the **Data Visualization Section**!  
    Here, you can explore **interactive charts and graphs** that represent 
    continent-wise diseases data in a clear and meaningful way.  

    🔹 Compare disease trends across continents.  
    🔹 Visualize categorical and numerical data.  
    🔹 Understand global health patterns at a glance.  
    """)
    df1 = pd.read_csv('african.csv')
    df2 = pd.read_csv('american.csv')
    df3 = pd.read_csv('asia.csv')
    df4 = pd.read_csv('europe.csv')
    df5 = pd.read_csv('globe.csv')
    df6 = pd.read_csv('ocean.csv')

    exclude_cols = ["Unnamed: 0", "Country/Territory", "Code", "Year"]
    disease_cols = [c for c in df3.columns if c not in exclude_cols]

# User selects disease
    selected_disease = st.selectbox("Select Disease:", disease_cols)

# Optional: filter by year
    years = sorted(df3["Year"].unique())
    selected_years = st.multiselect("Filter by Year (optional):", years, default=years)

# Filter dataframe for selected years
    df_filtered = df3[df3["Year"].isin(selected_years)] if selected_years else df3.copy()

#-------------------------------------------------------------------------------------------------------
    st.subheader("📊 Bar Chart")
    top10_bar = df_filtered.groupby("Country/Territory")[selected_disease].sum().reset_index().sort_values(by=selected_disease, ascending=False).head(10)
    fig_bar = px.bar(top10_bar, x="Country/Territory", y=selected_disease, color="Country/Territory", title=f"Top 10 Countries by {selected_disease}")
    st.plotly_chart(fig_bar, use_container_width=True)
#----------line-----------------------------------------------------------------
    st.subheader("📈 Line Chart")
# Top 10 countries over years
    top10_countries = top10_bar["Country/Territory"].tolist()
    df_line = df_filtered[df_filtered["Country/Territory"].isin(top10_countries)]
    fig_line = px.line(df_line, x="Year", y=selected_disease, color="Country/Territory", markers=True, title=f"{selected_disease} Trend for Top 10 Countries")
    st.plotly_chart(fig_line, use_container_width=True)
# ---------------- Scatter Plot ----------------
    st.subheader("🔹 Scatter Plot")
    fig_scatter = px.scatter(df_line, x="Year", y=selected_disease, color="Country/Territory", size=selected_disease, hover_name="Country/Territory", title=f"Scatter of {selected_disease} for Top 10 Countries")
    st.plotly_chart(fig_scatter, use_container_width=True)

# ---------------- Pie Chart ----------------
    st.subheader("🥧 Pie Chart")
    fig_pie = px.pie(top10_bar, names="Country/Territory", values=selected_disease, title=f"Proportion of {selected_disease} Cases - Top 10 Countries")
    st.plotly_chart(fig_pie, use_container_width=True)

# ---------------- Donut Chart ----------------
    st.subheader("🍩 Donut Chart")
    fig_donut = px.pie(top10_bar, names="Country/Territory", values=selected_disease, hole=0.5, title=f"Top 10 Countries by {selected_disease} (Donut Chart)")
    st.plotly_chart(fig_donut, use_container_width=True)

# ---------------- Box Plot ----------------
    st.subheader("📦 Box Plot")
    fig_box = px.box(df_line, x="Country/Territory", y=selected_disease, color="Country/Territory", title=f"Distribution of {selected_disease} Cases")
    st.plotly_chart(fig_box, use_container_width=True)

# ---------------- Violin Plot ----------------
    st.subheader("🎻 Violin Plot")
    fig_violin = px.violin(df_line, x="Country/Territory", y=selected_disease, color="Country/Territory", box=True, points="all", title=f"Violin Plot of {selected_disease} Cases")
    st.plotly_chart(fig_violin, use_container_width=True)

#---------------------------------------------------------------------------------------------------

    st.header("🌍 Map & 3D Visualization")
    exclude_cols1 = ["Unnamed: 0", "Country/Territory", "Code", "Year"]
    disease_cols1 = [c for c in df3.columns if c not in exclude_cols1]
    selected_disease1 = st.selectbox("Select Disease1:", disease_cols1)

# Optional: select year
    years1 = sorted(df3["Year"].unique())
    selected_year1 = st.selectbox("Select Year1:", years)

# Filter dataset for selected year
    df_year1 = df3[df3["Year"] == selected_year1]
# ---------------- Choropleth Map ----------------
# Note: use ISO country codes if available; otherwise Plotly tries to match by country name
    fig_map = px.choropleth(
        df_year1,
        locations="Country/Territory",       # country names
        locationmode="country names",        # use "ISO-3" if you have codes
        color=selected_disease,
        hover_name="Country/Territory",
        color_continuous_scale="Reds",
        title=f"{selected_disease} Cases in {selected_year1}"
    )
    st.plotly_chart(fig_map, use_container_width=True)

# ---------------- 3D Scatter Plot ----------------
    st.subheader("🟣 3D Scatter Plot")
# Encode countries numerically for z-axis
    country_codes = {c: i for i, c in enumerate(df_year1["Country/Territory"].unique())}
    df_year1["Country_Code"] = df_year1["Country/Territory"].map(country_codes)

    fig_3d = px.scatter_3d(
    df_year1,
    x="Year",
    y=selected_disease,
    z="Country_Code",
    color="Country/Territory",
    size=selected_disease,
    hover_name="Country/Territory",
    title=f"3D Scatter of {selected_disease} in {selected_year1}"
    )
    st.plotly_chart(fig_3d, use_container_width=True)


