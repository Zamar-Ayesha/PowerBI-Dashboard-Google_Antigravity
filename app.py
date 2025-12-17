import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff

# Page Config
st.set_page_config(page_title="Employee Data Dashboard", layout="wide")

st.title("📊 Employee Data Analysis Dashboard")

# Load Data
@st.cache_data
def load_data():
    try:
        df = pd.read_csv('employees_clean.csv')
        return df
    except FileNotFoundError:
        return None

df = load_data()

# Custom CSS for Gradient Background
st.markdown("""
<style>
    /* Gradient Background */
    .stApp {
        background: rgb(2,0,36);
        background: linear-gradient(135deg, rgba(2,0,36,1) 0%, rgba(9,9,121,1) 35%, rgba(0,212,255,1) 100%);
        background-attachment: fixed;
    }
    
    /* Card/Metric Styling - HIGH VISIBILITY */
    div[data-testid="stMetric"] {
        background-color: rgba(0, 0, 0, 0.6); /* Darker semi-transparent bg */
        padding: 15px;
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    
    div[data-testid="stMetricLabel"] {
        color: #00D4FF !important; /* Bright Cyan for labels */
        font-weight: bold !important;
        font-size: 1.1rem !important;
    }

    div[data-testid="stMetricValue"] {
        color: #FFFFFF !important; /* Pure White for values */
        font-weight: bold !important;
        font-size: 2rem !important;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #FFFFFF !important;
        text-shadow: 2px 2px 4px #000000;
        font-weight: 800 !important;
    }
    
    /* General Text */
    p, .stMarkdown, label, .stSelectbox {
        color: #FFFFFF !important;
        font-weight: 500;
    }
    
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: rgba(0, 0, 0, 0.4);
    }
</style>
""", unsafe_allow_html=True)

if df is not None:
    # Sidebar Filters
    st.sidebar.header("Filters")
    dept_filter = st.sidebar.multiselect(
        "Select Department",
        options=df['Department'].unique(),
        default=df['Department'].unique()
    )
    
    # Filter DataFrame
    df_filtered = df[df['Department'].isin(dept_filter)]
    
    # Top Level Metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Employees", len(df_filtered))
    col2.metric("Average Salary", f"${df_filtered['Salary'].mean():,.0f}")
    col3.metric("Avg Tenure (Years)", f"{df_filtered['TenureYears'].mean():.1f}")
    
    st.markdown("---")
    
    # Visualizations
    col_chart1, col_chart2 = st.columns(2)
    
    # Common Plotly Template
    plotly_template = "plotly_dark"
    font_style = dict(color="white", size=14)

    with col_chart1:
        st.subheader("Department Headcount")
        dept_counts = df_filtered['Department'].value_counts().reset_index()
        dept_counts.columns = ['Department', 'Count']
        fig_dept = px.bar(dept_counts, x='Department', y='Count', title="Headcount by Department", 
                          color='Department', template=plotly_template, color_discrete_sequence=px.colors.qualitative.Bold)
        fig_dept.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=font_style)
        st.plotly_chart(fig_dept, use_container_width=True)
        
    with col_chart2:
        st.subheader("Salary Distribution")
        fig_sal = px.histogram(df_filtered, x="Salary", nbins=30, title="Salary Distribution", 
                               color="Department", template=plotly_template, color_discrete_sequence=px.colors.qualitative.Bold)
        fig_sal.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=font_style)
        st.plotly_chart(fig_sal, use_container_width=True)
        
    st.markdown("---")
    
    col_chart3, col_chart4 = st.columns(2)
    
    with col_chart3:
        st.subheader("Performance vs Salary")
        fig_perf = px.box(df_filtered, x="PerformanceScore", y="Salary", title="Salary vs Performance Score", 
                          color="PerformanceScore", template=plotly_template, color_discrete_sequence=px.colors.qualitative.Prism)
        fig_perf.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=font_style)
        st.plotly_chart(fig_perf, use_container_width=True)

    with col_chart4:
        st.subheader("Tenure Distribution")
        fig_tenure = px.histogram(df_filtered, x="TenureYears", nbins=20, title="Tenure Distribution", 
                                  template=plotly_template, color_discrete_sequence=['#00ADB5'])
        fig_tenure.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=font_style)
        st.plotly_chart(fig_tenure, use_container_width=True)

    # Raw Data View
    st.markdown("---")
    if st.checkbox("Show Raw Data"):
        st.subheader("Raw Employee Data")
        st.dataframe(df_filtered)

else:
    st.error("Data file 'employees_clean.csv' not found. Please run the ETL script first.")

