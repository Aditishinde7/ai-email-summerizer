import re
import spacy
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Fix path
nltk.data.path.append('C:/Users/ketan/nltk_data')

# Download if missing
try:
    sia = SentimentIntensityAnalyzer()
except:
    nltk.download('vader_lexicon')
    sia = SentimentIntensityAnalyzer()

nlp = spacy.load("en_core_web_sm")

def clean_email(text):
    text = re.sub(r"(--.*?$)", "", text, flags=re.MULTILINE)
    text = re.sub(r"(Thanks.*?$)", "", text, flags=re.MULTILINE)
    return text.strip()

def sentiment_analysis(text):
    return sia.polarity_scores(text)