# # app/utils.py
# import random
# import re
# from datetime import datetime, timedelta
# import pandas as pd
# from collections import Counter
# from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
# from wordcloud import WordCloud
# import matplotlib.pyplot as plt

# analyzer = SentimentIntensityAnalyzer()

# # ---------------------------
# # Text helpers
# # ---------------------------
# def clean_text(text: str) -> str:
#     if not isinstance(text, str):
#         return ""
#     text = re.sub(r"http\S+", "", text)
#     text = re.sub(r"@\w+", "", text)
#     text = re.sub(r"\s+", " ", text).strip()
#     return text

# def extract_hashtags_from_text(text: str):
#     return re.findall(r"#\w+", text)

# # ---------------------------
# # Fake tweets generator (with timestamps & hashtags)
# # ---------------------------
# def get_fake_tweets(keyword: str, count: int = 50):
#     """
#     Returns a DataFrame with columns:
#       - tweet (str)
#       - created_at (datetime)
#     """
#     base_templates = [
#         f"{keyword} is awesome! Love it ❤️",
#         f"Not a fan of {keyword}, could be better 😒",
#         f"Big fan of {keyword}, it’s amazing 🔥 #love #{keyword}",
#         f"{keyword} is terrible, hate it 💔 #fail",
#         f"I’m neutral about {keyword}, nothing special 🤷",
#         f"Excited for the {keyword} launch 🚀 #launch #{keyword}",
#         f"Why is {keyword} trending? Mixed reactions all around.",
#         f"{keyword} made my day today! So happy 😊 #happy",
#         f"Disappointed with {keyword} update, expected more.",
#         f"Just tried {keyword} — interesting experience. #review"
#     ]
#     tweets = []
#     now = datetime.utcnow()
#     for i in range(count):
#         t = random.choice(base_templates)
#         # small random time offset within last 24 hours
#         offset = timedelta(seconds=random.randint(0, 24 * 3600))
#         ts = now - offset
#         tweets.append({"tweet": t, "created_at": ts})
#     df = pd.DataFrame(tweets)
#     df["tweet"] = df["tweet"].apply(clean_text)
#     # extract hashtags list (may be empty)
#     df["hashtags"] = df["tweet"].apply(extract_hashtags_from_text)
#     return df

# # ---------------------------
# # Sentiment analysis (VADER)
# # ---------------------------
# def add_vader_sentiment(df: pd.DataFrame, text_col: str = "tweet") -> pd.DataFrame:
#     df = df.copy()
#     compounds = []
#     labels = []
#     for t in df[text_col].fillna(""):
#         s = analyzer.polarity_scores(t)
#         c = s.get("compound", 0.0)
#         compounds.append(c)
#         if c >= 0.05:
#             labels.append("Positive")
#         elif c <= -0.05:
#             labels.append("Negative")
#         else:
#             labels.append("Neutral")
#     df["compound"] = compounds
#     df["sentiment"] = labels
#     return df

# # ---------------------------
# # Hashtag / word helpers
# # ---------------------------
# def top_hashtags(df: pd.DataFrame, top_n: int = 10):
#     all_tags = [h for sub in df["hashtags"].tolist() for h in sub]
#     cnt = Counter(all_tags)
#     items = cnt.most_common(top_n)
#     return pd.DataFrame(items, columns=["hashtag", "count"])

# def top_terms(df: pd.DataFrame, text_col: str = "tweet", top_n: int = 25):
#     toks_series = df[text_col].str.lower().str.replace(r"[^a-z#\s]", " ", regex=True).str.split()
#     freq = Counter()
#     for toks in toks_series.dropna():
#         for w in toks:
#             if len(w) > 2 and not w.startswith("#"):
#                 freq[w] += 1
#     items = freq.most_common(top_n)
#     return pd.DataFrame(items, columns=["term", "count"])

# # ---------------------------
# # WordCloud generation
# # ---------------------------
# def generate_wordcloud_figure(df: pd.DataFrame, text_col: str = "tweet", max_words: int = 100):
#     text = " ".join(df[text_col].dropna().tolist())
#     if not text.strip():
#         # empty figure fallback
#         fig, ax = plt.subplots(figsize=(10,4))
#         ax.text(0.5, 0.5, "No text to generate wordcloud", ha="center", va="center")
#         ax.axis("off")
#         return fig
#     wc = WordCloud(width=800, height=400, max_words=max_words, background_color="white").generate(text)
#     fig, ax = plt.subplots(figsize=(12,6))
#     ax.imshow(wc, interpolation="bilinear")
#     ax.axis("off")
#     plt.tight_layout()
#     return fig


import random

# Fake tweet generator
def fake_tweets(query, limit=50):
    sample = [
        f"I love {query}! It's amazing ❤️ #happy",
        f"I hate {query} so much 😡",
        f"Totally neutral about {query}.",
        f"{query} is the future! 🚀 #innovation",
        f"{query} makes me sad 😢",
        f"What a boring day with {query}..."
    ]
    return [random.choice(sample) for _ in range(limit)]

# Sentiment analyzer (basic)
def analyze_sentiment(text):
    text = text.lower()
    if any(w in text for w in ["love", "amazing", "future", "happy"]):
        return "Positive"
    elif any(w in text for w in ["hate", "angry", "boring", "sad"]):
        return "Negative"
    else:
        return "Neutral"

# Emotion analyzer (basic with NRC style)
def analyze_emotion(text):
    emotions = {
        "joy": ["love", "happy", "amazing"],
        "anger": ["hate", "angry"],
        "sadness": ["sad", "boring"],
        "fear": ["scared", "fear"],
    }
    text = text.lower()
    for emo, words in emotions.items():
        if any(w in text for w in words):
            return emo.capitalize()
    return "Neutral"
