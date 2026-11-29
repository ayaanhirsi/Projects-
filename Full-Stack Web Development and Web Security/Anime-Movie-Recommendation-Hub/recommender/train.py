import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Loads and the cleans the data
anime = pd.read_csv('anime.csv')
anime = anime.dropna(subset=['genre'])
anime = anime[anime["members"] > 1000].reset_index(drop=True)   


# Turns each anime's genre + type into a feature vector
features = anime ["genre"] + " " + anime["type"].fillna("")
vectorizer = TfidfVectorizer(token_pattern=r"[^,\s][^,]*")
matrix = vectorizer.fit_transform(features)

#Compare every anime to every othrre anime
similarity = cosine_similarity(matrix)

#Save what the API needs
joblib.dump({"anime": anime, "similarity": similarity}, "model.joblib")
print(f"Trained model with {len(anime)} anime and saved to model.joblib")