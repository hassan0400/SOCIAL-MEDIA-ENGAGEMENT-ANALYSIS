# Social Media Engagement Analysis of Internee.pk

## Overview

This project analyzes social media engagement trends across Instagram, LinkedIn, and Facebook using publicly available engagement metrics. The goal is to identify platform performance, measure audience interaction, and provide recommendations to improve future content strategies.

The project was developed using Python, Pandas, Plotly, and Streamlit as part of a Data Science internship task.

---

## Objective

* Measure engagement trends across multiple social media platforms.
* Analyze likes, comments, and shares/reposts.
* Identify top-performing content.
* Compare platform performance.
* Generate insights to optimize future content strategies.

---

## Dataset

The dataset was manually collected from publicly visible Internee.pk social media posts.

### Platforms Analyzed

* Instagram
* LinkedIn
* Facebook

### Dataset Summary

| Platform  | Posts |
| --------- | ----: |
| Instagram |    82 |
| LinkedIn  |    44 |
| Facebook  |    35 |
| Total     |   161 |

### Features

* Date
* Platform
* Likes
* Comments
* Shares/Reposts
* Engagement Score

### Engagement Formula

```python
engagement = likes + comments + shares
```

---

## Technologies Used

* Python
* Pandas
* NumPy
* Plotly
* Streamlit
* Matplotlib

---

## Project Structure

```text
SOCIAL-MEDIA-ENGAGEMENT-ANALYSIS/
│
├── data/
│   ├── instagram.csv
│   ├── linkedin.csv
│   └── facebook.csv
│
├── analysis.py
├── app.py
├── requirements.txt
├── README.md
│
└── screenshots/
```

---

## Analysis Results

### Posts by Platform

| Platform  | Posts |
| --------- | ----: |
| Facebook  |    35 |
| Instagram |    82 |
| LinkedIn  |    44 |

### Average Engagement

| Platform  | Average Engagement |
| --------- | -----------------: |
| LinkedIn  |              45.98 |
| Instagram |              23.78 |
| Facebook  |               4.26 |

---

## Top Performing Posts

| Platform  | Date       | Engagement |
| --------- | ---------- | ---------: |
| Instagram | 2026-02-08 |        314 |
| LinkedIn  | 6 days ago |        184 |
| LinkedIn  | 1 week ago |        120 |
| Instagram | 2026-01-20 |        104 |
| LinkedIn  | 1 week ago |        102 |

---

## Key Findings

### LinkedIn Generated the Highest Engagement

LinkedIn achieved the highest average engagement score, indicating strong interaction from a professional audience.

### Instagram Produced the Most Content

Instagram contributed the largest number of posts and generated the highest individual post engagement.

### Facebook Recorded Lower Engagement

Facebook showed lower audience interaction compared to Instagram and LinkedIn.

### High-Performing Posts Drive Overall Results

A small number of highly engaging posts contributed significantly to total engagement, highlighting the importance of identifying successful content patterns.

---

## Dashboard Features

* Total Posts KPI
* Total Likes KPI
* Total Comments KPI
* Total Engagement KPI
* Platform Comparison Charts
* Posts Distribution Visualization
* Top Performing Posts Table
* Interactive Dataset Viewer

---

## Recommendations

* Increase content publishing frequency on LinkedIn.
* Replicate themes and formats used in high-performing Instagram posts.
* Improve Facebook content strategy through more visual and engaging content.
* Focus on content categories that generate high engagement rates.

---

## Limitations

Due to API access restrictions and the absence of administrative permissions for social media accounts, the analysis was performed using publicly visible engagement metrics only. Reach and impression data were not publicly accessible.

---

## Future Improvements

* Integration with official social media APIs.
* Real-time dashboard updates.
* Sentiment analysis of comments.
* Content category classification.
* Engagement forecasting using Machine Learning.

---

## Author

Hassan Tarique

Data Science Internship Project
