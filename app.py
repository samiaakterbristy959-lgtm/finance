
import streamlit as st
import pandas as pd
import plotly.express as px

# Configure page layouts
st.set_page_config(page_title="Financial Management Behaviour Dashboard", layout="wide")

st.title("📊 Financial Management Behaviour (FMB) Dashboard")
st.markdown("This interactive dashboard explores students' financial management behaviors and demographic correlations.")

# Load preprocessed dataset
@st.cache_data
def load_data():
    df = pd.read_csv('cleaned_financial_management_behaviour.csv')
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Filter Options")
gender_filter = st.sidebar.multiselect("Select Gender:", options=df['Gender'].unique(), default=df['Gender'].unique())
study_year_filter = st.sidebar.multiselect("Select Study Year:", options=df['Study_Year'].unique(), default=df['Study_Year'].unique())
level_filter = st.sidebar.multiselect("Select FMB Level:", options=df['FMB_Level'].unique(), default=df['FMB_Level'].unique())

# Apply filters
filtered_df = df[
    (df['Gender'].isin(gender_filter)) &
    (df['Study_Year'].isin(study_year_filter)) &
    (df['FMB_Level'].isin(level_filter))
]

# Key Performance Metrics (KPIs)
kpi1, kpi2, kpi3 = st.columns(3)
with kpi1:
    st.metric(label="Total Respondents", value=len(filtered_df))
with kpi2:
    st.metric(label="Average FMB Total Score", value=f"{filtered_df['FMB_Total_Score'].mean():.2f}")
with kpi3:
    st.metric(label="Average FMB Mean Score", value=f"{filtered_df['FMB_Mean_Score'].mean():.2f}")

st.markdown("---")

# Layout columns for Plotly charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Distribution of Financial Management Behaviour (FMB) Levels")
    fig1 = px.pie(filtered_df, names='FMB_Level', hole=0.4, color_discrete_sequence=px.colors.sequential.RdBu)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("FMB Score Distribution by Age & Gender")
    fig2 = px.box(filtered_df, x='Gender', y='FMB_Total_Score', color='Gender', points="all")
    st.plotly_chart(fig2, use_container_width=True)

# Breakdown of single FMB metrics
st.markdown("---")
st.subheader("FMB Questionnaire Component Heatmap (Average Rating per Item)")
fmb_cols = [f'FMB{i}' for i in range(1, 11)]
fmb_columns_expanded = [
    'FMB1_Budgeting', 'FMB2_Tracking_Expenses', 'FMB3_Needs_Before_Wants',
    'FMB4_Regular_Saving', 'FMB5_Emergency_Savings', 'FMB6_Avoid_Impulse_Buying',
    'FMB7_Compare_Prices', 'FMB8_Pay_Dues_On_Time', 'FMB9_Financial_Goals',
    'FMB10_Control_Daily_Spending'
]
avg_fmb_ratings = filtered_df[fmb_columns_expanded].mean().reset_index()
avg_fmb_ratings.columns = ['Behaviour Component', 'Average Score']

fig3 = px.bar(avg_fmb_ratings, x='Average Score', y='Behaviour Component', orientation='h',
             title="Average Score per Behaviour Category (Scale 1-5)",
             color='Average Score', color_continuous_scale='Bluered_r')
st.plotly_chart(fig3, use_container_width=True)
st.markdown("---")
st.subheader("Additional Financial Behaviour Analysis")

col_a, col_b = st.columns(2)

# গ্রাফ ৪: Study Year অনুযায়ী গড় FMB Score
with col_a:
    year_avg = filtered_df.groupby("Study_Year", as_index=False)["FMB_Mean_Score"].mean()
    fig4 = px.bar(
        year_avg,
        x="Study_Year",
        y="FMB_Mean_Score",
        color="Study_Year",
        title="Average FMB Score by Study Year",
        text_auto=".2f"
    )
    st.plotly_chart(fig4, use_container_width=True)

# গ্রাফ ৫: Monthly Allowance অনুযায়ী FMB Level বণ্টন
with col_b:
    fig5 = px.histogram(
        filtered_df,
        x="Monthly_Allowance",
        color="FMB_Level",
        barmode="group",
        title="FMB Level Distribution by Monthly Allowance"
    )
    st.plotly_chart(fig5, use_container_width=True)

# গ্রাফ ৬: Income Source অনুযায়ী গড় টোটাল স্কোর
income_avg = filtered_df.groupby("Income_Source", as_index=False)["FMB_Total_Score"].mean().sort_values("FMB_Total_Score")
fig6 = px.bar(
    income_avg,
    x="FMB_Total_Score",
    y="Income_Source",
    orientation="h",
    title="Average Total FMB Score by Income Source",
    text_auto=".1f",
    color="FMB_Total_Score",
    color_continuous_scale="Teal"
)
st.plotly_chart(fig6, use_container_width=True)
# =====================================
# GRAPH 7: Gender Distribution
# =====================================

st.markdown("---")
st.subheader("Gender Distribution of Respondents")

gender_data = filtered_df["Gender"].value_counts().reset_index()
gender_data.columns = ["Gender", "Number of Respondents"]

fig7 = px.bar(
    gender_data,
    x="Gender",
    y="Number of Respondents",
    color="Gender",
    title="Gender Distribution of Respondents",
    text="Number of Respondents"
)

st.plotly_chart(fig7, use_container_width=True)


# =====================================
# GRAPH 8: Age Distribution
# =====================================

st.markdown("---")
st.subheader("Age Distribution of Respondents")

fig8 = px.histogram(
    filtered_df,
    x="Age",
    nbins=15,
    title="Age Distribution of Respondents",
    labels={
        "Age": "Age",
        "count": "Number of Respondents"
    }
)

st.plotly_chart(fig8, use_container_width=True)
