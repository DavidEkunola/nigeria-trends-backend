from flask import Flask, jsonify
from flask_cors import CORS
from pytrends.request import TrendReq
import feedparser

# Create Flask app
app = Flask(__name__)
CORS(app)  # Allow frontend (GitHub Pages / Netlify) to access this API

# Connect to Google Trends (Nigeria)
pytrends = TrendReq(hl='en-NG', tz=360)

@app.route("/")
def home():
    return "Nigeria Trends API is running"

@app.route("/trends")
def trends():
    # Get top trending searches in Nigeria
    df = pytrends.trending_searches(pn="nigeria")

    # Convert first 20 trends to list
    keywords = df[0].head(20).tolist()

    return jsonify(keywords)

@app.route("/news")
def news():
    # Get Nigeria trending news headlines
    feed = feedparser.parse(
        "https://news.google.com/rss?hl=en-NG&gl=NG&ceid=NG:en"
    )

    headlines = [entry.title for entr]()
