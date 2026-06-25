import pandas as pd

instagram = pd.read_csv("data/instagram.csv")
linkedin = pd.read_csv("data/linkedin.csv")
facebook = pd.read_csv("data/facebook.csv")

df = pd.concat([instagram, linkedin, facebook], ignore_index=True)

df["engagement"] = (
    df["likes"] +
    df["comments"] +
    df["shares"]
)

print("\nPosts by Platform")
print(df.groupby("platform").size())

print("\nAverage Engagement")
print(df.groupby("platform")["engagement"].mean())

print("\nTop 10 Posts")
print(
    df.sort_values("engagement", ascending=False)
      [["platform","date","engagement"]]
      .head(10)
)