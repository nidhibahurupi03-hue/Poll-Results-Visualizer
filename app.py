import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Poll Results Visualizer", layout="wide")

st.title("📊 Poll Results Visualizer Dashboard")

# -----------------------------
# LOAD OR CREATE DATA
# -----------------------------

@st.cache_data
def load_data():
    try:
        df = pd.read_csv("data/poll_data.csv")
    except:
        np.random.seed(42)
        df = pd.DataFrame({
            "respondent_id": range(1, 201),
            "age_group": np.random.choice(["18-25", "26-35", "36-50"], 200),
            "region": np.random.choice(["North", "South", "East", "West"], 200),
            "question": "Favorite Product",
            "answer": np.random.choice(["Product A", "Product B", "Product C"], 200),
            "date": pd.date_range(start="2024-01-01", periods=200)
        })
    return df

df = load_data()

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------

st.sidebar.header("🔍 Filters")

region_filter = st.sidebar.multiselect(
    "Select Region",
    options=df["region"].unique(),
    default=df["region"].unique()
)

age_filter = st.sidebar.multiselect(
    "Select Age Group",
    options=df["age_group"].unique(),
    default=df["age_group"].unique()
)

filtered_df = df[
    (df["region"].isin(region_filter)) &
    (df["age_group"].isin(age_filter))
]

# -----------------------------
# DATA PREVIEW
# -----------------------------

st.subheader("📄 Dataset Preview")
st.dataframe(filtered_df.head())

# -----------------------------
# SUMMARY
# -----------------------------

st.subheader("📊 Vote Summary")

vote_counts = filtered_df["answer"].value_counts()
vote_percent = filtered_df["answer"].value_counts(normalize=True) * 100

summary_df = pd.DataFrame({
    "Votes": vote_counts,
    "Percentage": vote_percent
})

st.dataframe(summary_df)

# -----------------------------
# BAR CHART
# -----------------------------

st.subheader("📊 Vote Count (Bar Chart)")

fig1, ax1 = plt.subplots()
sns.countplot(x="answer", data=filtered_df, ax=ax1)
st.pyplot(fig1)

# -----------------------------
# PIE CHART
# -----------------------------

st.subheader("🥧 Vote Share (Pie Chart)")

fig2, ax2 = plt.subplots()
vote_counts.plot.pie(autopct="%1.1f%%", ax=ax2)
ax2.set_ylabel("")
st.pyplot(fig2)

# -----------------------------
# REGION ANALYSIS
# -----------------------------

st.subheader("🌍 Region-wise Analysis")

region_analysis = pd.crosstab(filtered_df["region"], filtered_df["answer"])

fig3, ax3 = plt.subplots()
region_analysis.plot(kind="bar", stacked=True, ax=ax3)
st.pyplot(fig3)

# -----------------------------
# INSIGHTS
# -----------------------------

st.subheader("🧠 Insights")

if not vote_counts.empty:
    winner = vote_counts.idxmax()
    st.success(f"🏆 Top Choice: {winner}")
else:
    st.warning("No data available for selected filters")