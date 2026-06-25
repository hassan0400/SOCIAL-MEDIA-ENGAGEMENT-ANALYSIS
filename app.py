import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Internee.pk Social Media Analytics",
    page_icon="📊",
    layout="wide"
)

# Load datasets
instagram = pd.read_csv("data/instagram.csv")
linkedin = pd.read_csv("data/linkedin.csv")
facebook = pd.read_csv("data/facebook.csv")

# Combine
df = pd.concat(
    [instagram, linkedin, facebook],
    ignore_index=True
)

# Engagement
df["engagement"] = (
    df["likes"] +
    df["comments"] +
    df["shares"]
)

# Header
st.title("📊 Internee.pk Social Media Engagement Analysis")
st.markdown("Analysis of Instagram, LinkedIn, and Facebook engagement metrics.")

# KPIs
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Posts", len(df))
col2.metric("Total Likes", int(df["likes"].sum()))
col3.metric("Total Comments", int(df["comments"].sum()))
col4.metric("Total Engagement", int(df["engagement"].sum()))

st.divider()

# Platform Statistics
platform_stats = (
    df.groupby("platform")
      .agg({
          "likes":"sum",
          "comments":"sum",
          "shares":"sum",
          "engagement":"mean"
      })
      .reset_index()
)

st.subheader("Platform Comparison")

fig1 = px.bar(
    platform_stats,
    x="platform",
    y="engagement",
    title="Average Engagement by Platform"
)

st.plotly_chart(fig1, use_container_width=True)

# Likes Comparison
fig2 = px.bar(
    platform_stats,
    x="platform",
    y="likes",
    title="Total Likes by Platform"
)

st.plotly_chart(fig2, use_container_width=True)

# Top Posts
st.subheader("Top 10 Performing Posts")

top_posts = (
    df.sort_values(
        "engagement",
        ascending=False
    )
    .head(10)
)

st.dataframe(
    top_posts,
    use_container_width=True
)

# Platform Distribution
st.subheader("Posts Distribution")

post_count = (
    df.groupby("platform")
      .size()
      .reset_index(name="posts")
)

fig3 = px.pie(
    post_count,
    names="platform",
    values="posts",
    title="Posts by Platform"
)

st.plotly_chart(fig3, use_container_width=True)

# Dataset Viewer
st.subheader("Dataset")

st.dataframe(
    df,
    use_container_width=True
)