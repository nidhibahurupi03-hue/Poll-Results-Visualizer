import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# STEP 1: CREATE SYNTHETIC DATA
# -----------------------------

np.random.seed(42)

data = pd.DataFrame({
    "respondent_id": range(1, 201),
    "age_group": np.random.choice(["18-25", "26-35", "36-50"], 200),
    "region": np.random.choice(["North", "South", "East", "West"], 200),
    "question": "Favorite Product",
    "answer": np.random.choice(["Product A", "Product B", "Product C"], 200),
    "date": pd.date_range(start="2024-01-01", periods=200)
})

# Save dataset
data.to_csv("data/poll_data.csv", index=False)

print("Dataset Created!\n", data.head())

# -----------------------------
# STEP 2: LOAD DATA
# -----------------------------

df = pd.read_csv("data/poll_data.csv")

# -----------------------------
# STEP 3: CLEAN DATA
# -----------------------------

df.dropna(inplace=True)

# -----------------------------
# STEP 4: ANALYSIS
# -----------------------------

# Count votes
vote_counts = df["answer"].value_counts()

# Percentage
vote_percent = df["answer"].value_counts(normalize=True) * 100

summary = pd.DataFrame({
    "Votes": vote_counts,
    "Percentage": vote_percent
})

print("\nSummary:\n", summary)

# -----------------------------
# STEP 5: REGION ANALYSIS
# -----------------------------

region_analysis = pd.crosstab(df["region"], df["answer"])
print("\nRegion Analysis:\n", region_analysis)

# -----------------------------
# STEP 6: VISUALIZATION
# -----------------------------

# Bar Chart
plt.figure()
sns.countplot(x="answer", data=df)
plt.title("Vote Count")
plt.savefig("outputs/bar_chart.png")
plt.close()

# Pie Chart
plt.figure()
vote_counts.plot.pie(autopct="%1.1f%%")
plt.title("Vote Share")
plt.ylabel("")
plt.savefig("outputs/pie_chart.png")
plt.close()

# Stacked Chart
region_analysis.plot(kind="bar", stacked=True)
plt.title("Region-wise Votes")
plt.savefig("outputs/region_chart.png")
plt.close()

# -----------------------------
# STEP 7: INSIGHTS
# -----------------------------

winner = vote_counts.idxmax()

print(f"\nTop Choice: {winner}")