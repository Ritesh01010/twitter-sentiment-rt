import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import re
from collections import Counter
import datetime
import random

# ------------------------------
# PAGE CONFIG
# ------------------------------
st.set_page_config(page_title="Twitter Sentiment Dashboard",
                   layout="wide")

st.title("📊 Real-time Twitter Sentiment Analysis Dashboard")

# ------------------------------
# FAKE TWEETS GENERATOR (replace with API later)
# ------------------------------
def generate_fake_tweets(query, limit=100):
    sentiments = ["positive", "negative", "neutral"]
    emotions = ["joy", "anger", "sadness", "fear", "surprise"]
    emojis = ["😂", "🔥", "❤️", "😭", "🙏", "💯", "😡", "👍", "🎉"]
    hashtags = ["#AI", "#Tech", "#Love", "#India", "#Python", "#Coding"]

    data = []
    for i in range(limit):
        data.append({
            "date": datetime.datetime.now() - datetime.timedelta(minutes=i*5),
            "content": f"{query} tweet {i} {random.choice(emojis)} {random.choice(hashtags)}",
            "sentiment": random.choice(sentiments),
            "emotion": random.choice(emotions)
        })
    return pd.DataFrame(data)

# ------------------------------
# USER INPUT
# ------------------------------
query = st.text_input("🔎 Enter a keyword or hashtag:", value="India")
limit = st.slider("Number of tweets:", 50, 500, 100)

if st.button("Fetch Tweets"):
    df = generate_fake_tweets(query, limit)

    # ------------------------------
    # LAYOUT
    # ------------------------------
    st.subheader(f"Showing results for: {query}")

    # --- METRICS ---
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Tweets", len(df))
    col2.metric("Positive Tweets", len(df[df["sentiment"] == "positive"]))
    col3.metric("Negative Tweets", len(df[df["sentiment"] == "negative"]))

    # --- SENTIMENT PIE CHART ---
    st.subheader("📌 Sentiment Distribution")
    fig1, ax1 = plt.subplots()
    df["sentiment"].value_counts().plot.pie(autopct="%1.1f%%", ax=ax1)
    ax1.set_ylabel("")
    st.pyplot(fig1)

    # --- SENTIMENT BAR CHART ---
    st.subheader("📌 Sentiment Counts")
    fig2, ax2 = plt.subplots()
    df["sentiment"].value_counts().plot(kind="bar", ax=ax2, color=["green", "red", "gray"])
    st.pyplot(fig2)

    # --- TIME SERIES ---
    st.subheader("📌 Tweets Over Time")
    df_time = df.groupby(df["date"].dt.floor("h")).size()
    fig3, ax3 = plt.subplots()
    df_time.plot(ax=ax3)
    ax3.set_xlabel("Time")
    ax3.set_ylabel("Number of Tweets")
    st.pyplot(fig3)

    # --- WORD CLOUD ---
    st.subheader("📌 Word Cloud")
    text = " ".join(df["content"].tolist())
    wordcloud = WordCloud(width=800, height=400, background_color="black").generate(text)
    fig4, ax4 = plt.subplots()
    ax4.imshow(wordcloud, interpolation="bilinear")
    ax4.axis("off")
    st.pyplot(fig4)

    # --- EMOJI ANALYSIS ---
    st.subheader("📌 Emoji Analysis")
    all_emojis = re.findall(r"[^\w\s,]", text)
    emoji_counts = Counter(all_emojis)
    st.bar_chart(pd.DataFrame.from_dict(emoji_counts, orient="index"))

    # --- HASHTAG ANALYSIS ---
    st.subheader("📌 Hashtag Analysis")
    hashtags = re.findall(r"#\w+", text)
    hashtag_counts = Counter(hashtags)
    st.bar_chart(pd.DataFrame.from_dict(hashtag_counts, orient="index"))

    # --- EMOTION DETECTION ---
    st.subheader("📌 Emotion Detection")
    fig5, ax5 = plt.subplots()
    df["emotion"].value_counts().plot(kind="bar", ax=ax5, color="purple")
    st.pyplot(fig5)

    # --- RAW DATA ---
    st.subheader("📌 Sample Data")
    st.dataframe(df.head(20))
