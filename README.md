

---

## 📄 Twitter-Sentiment-Analysis

```markdown
# 📊 Real-time Twitter Sentiment & Emotion Analysis

A real-time sentiment and emotion analysis dashboard built with **Python, Streamlit, and Twitter API (snscrape)**.  
This project fetches live tweets based on a keyword/hashtag, cleans the text, and performs **sentiment analysis (Positive / Negative / Neutral)** as well as **emotion detection (Joy, Sadness, Anger, Fear, Trust, Disgust, Surprise, Anticipation)** using the **NRC Emotion Lexicon**.

🚀 Perfect for showcasing **Data Analytics + NLP skills** on your resume.

---

## ✨ Features
- 🔎 Fetch real-time tweets without official Twitter API (using `snscrape`)
- 🧹 Automatic text cleaning (remove links, mentions, hashtags)
- 📈 Sentiment Analysis with VADER
- 🎭 Emotion Analysis with NRC Lexicon
- 📊 Interactive visualizations using Plotly
- 🌐 Deployable on **Streamlit Cloud / Heroku / Render**
- 💾 Save tweet data locally for further analysis

---

## 📂 Project Structure
```

twitter-sentiment-rt/
├─ app/
│  ├─ app.py              # Streamlit app
│  ├─ utils.py            # helper functions (scraping, sentiment, emotions)
│  ├─ nrc\_emotions.csv    # emotion lexicon
│  └─ requirements.txt    # dependencies
├─ data/                  # cached data (ignored in git)
├─ README.md
└─ .gitignore

````

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repo
```bash
git clone https://github.com/your-username/twitter-sentiment-rt.git
cd twitter-sentiment-rt
````

### 2️⃣ Create a virtual environment

```bash
python -m venv venv
```

### 3️⃣ Activate venv

* Windows:

  ```bash
  venv\Scripts\activate
  ```
* Mac/Linux:

  ```bash
  source venv/bin/activate
  ```

### 4️⃣ Install dependencies

```bash
pip install -r app/requirements.txt
```

### 5️⃣ Run Streamlit app

```bash
streamlit run app/app.py
```

---

## 📸 Screenshots

### Sentiment Distribution

![Sentiment Chart](https://via.placeholder.com/600x300.png?text=Sentiment+Chart)

### Emotion Distribution

![Emotion Chart](https://via.placeholder.com/600x300.png?text=Emotion+Chart)

---

## 🚀 Deployment

You can deploy this project easily on:

* **Streamlit Cloud** → Free, 1-click deploy
* **Render / Railway / Heroku** → For production hosting

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Pandas
* VADER Sentiment
* NRC Emotion Lexicon
* Plotly
* snscrape

---

## 📌 Use Case

* 📢 Social Media Listening
* 📰 Political / Election Sentiment Monitoring
* 📺 Brand Reputation Tracking
* 🎭 Emotion Analysis in Public Reactions

---

## 🤝 Contributing

Pull requests are welcome!
For major changes, please open an issue first to discuss what you’d like to change.

---

## 📜 License

MIT License © 2025 \Ritesh Yadav

---


