import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.corpus import stopwords
import re

nlp = spacy.load("en_core_web_sm")
nltk.download("stopwords")

def clean_text(text):
    text = re.sub(r'\W+', ' ', text)
    text = text.lower()
    tokens = text.split()
    stop_words = set(stopwords.words("english"))
    return " ".join([word for word in tokens if word not in stop_words])

def extract_keywords(text):
    doc = nlp(text)
    return [token.lemma_ for token in doc if token.pos_ in ["NOUN", "VERB", "PROPN", "ADJ"]]

def compute_similarity(text1, text2):
    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform([text1, text2])
    similarity = cosine_similarity(tfidf[0:1], tfidf[1:2])
    return round(float(similarity[0][0]) * 100, 2)  # Return % match
