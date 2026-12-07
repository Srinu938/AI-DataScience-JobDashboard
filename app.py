
import streamlit as st
import pandas as pd
import plotly.express as px
import json
from pathlib import Path
from collections import Counter

# Page configuration
st.set_page_config(
    page_title="AI & Data Science Job Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
BASE_DIR = Path(__file__).parent

@st.cache_data
def load_data():
    df = pd.read_csv(BASE_DIR / "jobs.csv")
    df["skills"] = df["skills"].apply(json.loads)
    return df

jobs = load_data()

# Dashboard title
st.title("📊 AI & Data Science Job Market Dashboard")

st.markdown(
    "Explore job postings, compare career roles "
    "and identify frequently mentioned technical skills."
)

st.caption(
    "Data sources: Arbeitnow and Remotive | "
    "Collected job-posting snapshot"
)

# Sidebar filters
st.sidebar.header("🔍 Dashboard Filters")

roles = sorted(jobs["role"].dropna().unique())
locations = sorted(jobs["location"].dropna().unique())
sources = sorted(jobs["source"].dropna().unique())

selected_roles = st.sidebar.multiselect(
    "Select Job Roles",
    roles,
    default=roles
)

selected_locations = st.sidebar.multiselect(
    "Select Locations",
    locations,
    default=locations
)

selected_sources = st.sidebar.multiselect(
    "Select Data Sources",
    sources,
    default=sources
)

search = st.sidebar.text_input(
    "Search Job Title or Company"
)

# Filter dataset
filtered_jobs = jobs[
    jobs["role"].isin(selected_roles) &
    jobs["location"].isin(selected_locations) &
    jobs["source"].isin(selected_sources)
].copy()

if search:
    filtered_jobs = filtered_jobs[
        filtered_jobs["title"].str.contains(
            search, case=False, na=False, regex=False
        ) |
        filtered_jobs["company"].str.contains(
            search, case=False, na=False, regex=False
        )
    ]

# Summary metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Job Postings", len(filtered_jobs))
col2.metric("Job Roles", filtered_jobs["role"].nunique())
col3.metric("Companies", filtered_jobs["company"].nunique())
col4.metric("Data Sources", filtered_jobs["source"].nunique())

st.divider()

if filtered_jobs.empty:
    st.warning("No jobs match the selected filters.")
    st.stop()

# Job count comparison
st.header("Job Market Overview")

role_counts = (
    filtered_jobs["role"]
    .value_counts()
    .reset_index()
)

role_counts.columns = ["Role", "Job Count"]

col1, col2 = st.columns(2)

with col1:

    fig_bar = px.bar(
        role_counts,
        x="Role",
        y="Job Count",
        color="Role",
        text="Job Count",
        title="Job Postings by Role"
    )

    fig_bar.update_layout(showlegend=False)

    st.plotly_chart(
        fig_bar,
        use_container_width=True
    )

with col2:

    fig_pie = px.pie(
        role_counts,
        names="Role",
        values="Job Count",
        hole=0.45,
        title="Job Role Distribution"
    )

    st.plotly_chart(
        fig_pie,
        use_container_width=True
    )

# Calculate top skills dynamically
st.header("Top 3 Technical Skills by Job Role")

skill_records = []

for role in filtered_jobs["role"].unique():

    role_jobs = filtered_jobs[
        filtered_jobs["role"] == role
    ]

    counter = Counter()

    for skills in role_jobs["skills"]:
        counter.update(set(skills))

    for rank, (skill, count) in enumerate(
        counter.most_common(3), start=1
    ):

        skill_records.append({
            "Role": role,
            "Rank": rank,
            "Skill": skill,
            "Job Count": count,
            "Total Role Jobs": len(role_jobs),
            "Percentage": round(
                count / len(role_jobs) * 100, 2
            )
        })

skill_df = pd.DataFrame(skill_records)

if not skill_df.empty:

    fig_skills = px.bar(
        skill_df,
        x="Skill",
        y="Percentage",
        color="Role",
        barmode="group",
        title="Top Technical Skills by Posting Frequency",
        hover_data=["Job Count", "Total Role Jobs"]
    )

    fig_skills.update_yaxes(
        title="Percentage of Job Postings",
        range=[0, 100]
    )

    st.plotly_chart(
        fig_skills,
        use_container_width=True
    )

    st.dataframe(
        skill_df,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No technical skills detected.")

# Small sample warning
small_samples = role_counts[
    role_counts["Job Count"] < 5
]

if not small_samples.empty:
    st.warning(
        "Some roles have fewer than five postings. "
        "Their skill rankings may not be representative."
    )

# Role-wise comparison
st.header("Role Comparison")

comparison = []

for role in role_counts["Role"]:

    count = len(
        filtered_jobs[filtered_jobs["role"] == role]
    )

    if not skill_df.empty:
        skills = skill_df[
            skill_df["Role"] == role
        ]["Skill"].tolist()
    else:
        skills = []

    comparison.append({
        "Job Role": role,
        "Total Postings": count,
        "Top Skill 1": skills[0] if len(skills) > 0 else "N/A",
        "Top Skill 2": skills[1] if len(skills) > 1 else "N/A",
        "Top Skill 3": skills[2] if len(skills) > 2 else "N/A"
    })

st.dataframe(
    pd.DataFrame(comparison),
    use_container_width=True,
    hide_index=True
)

# Job listings
st.header("Available Job Listings")

display_jobs = filtered_jobs[
    [
        "title",
        "role",
        "company",
        "location",
        "posting_date",
        "status",
        "source",
        "url"
    ]
].copy()

display_jobs.columns = [
    "Job Title",
    "Role",
    "Company",
    "Location",
    "Posting Date",
    "Status",
    "Source",
    "Job Link"
]

st.dataframe(
    display_jobs,
    column_config={
        "Job Link": st.column_config.LinkColumn(
            "Job Link",
            display_text="View Job"
        )
    },
    use_container_width=True,
    hide_index=True
)

# Download functionality
st.download_button(
    label="Download Filtered Job Data",
    data=filtered_jobs.to_csv(index=False),
    file_name="filtered_jobs.csv",
    mime="text/csv"
)

# Methodology
st.divider()

st.subheader("Data Sources & Limitations")

st.markdown("""
- Job postings collected from Arbeitnow and Remotive.
- Job roles classified using title-based keyword matching.
- Skills extracted using a predefined technical skills dictionary.
- Skill percentages represent postings mentioning each skill.
- Job availability has not been independently verified.
- Results represent collected listings, not the entire job market.
- Small sample sizes may produce unreliable skill rankings.
- The dataset is a snapshot, not a continuously updated live feed.
""")

st.caption("AI & Data Science Job Market Analysis Project")
