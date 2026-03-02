import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from bs4 import BeautifulSoup
import pickle

# Load dữ liệu
df = pd.read_excel("Book1.xlsx")


def clean_html(text):
    if pd.isna(text):
        return ""
    return BeautifulSoup(text, "html.parser").get_text()


df["text"] = df["Name"] + " " + df["Description"].apply(clean_html) + " " + df["Content"].apply(clean_html)

# Vector hóa TF-IDF
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(df["text"])


cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)


with open("recommendation_model.pkl", "wb") as f:
    pickle.dump({
        "products": df,
        "cosine_sim": cosine_sim
    }, f)


