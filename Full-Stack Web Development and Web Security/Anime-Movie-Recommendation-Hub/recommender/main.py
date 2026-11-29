from fastapi import FastAPI, HTTPException
import joblib

model = joblib.load("model.joblib")
anime = model["anime"]
similarity = model["similarity"]

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok"} 


@app.get("/recommend/")
def recommend(title: str, limit: int = 10):
    matches = anime[anime["name"].str.lower() == title.lower()]
    if matches.empty:
        raise HTTPException(status_code=404, detail="Anime not found")

    idx = matches.index[0]

    scores= sorted(enumerate(similarity[idx]), key=lambda x: x[1], reverse=True)
    top = [s for s in scores if s[0] != idx][:limit]

    return {
        "title": anime.loc[idx, "name"],
        "recommendations": [
            {
                "title": anime.loc[i, "name"],
                "genre": anime.loc[i, "genre"],
                "score": round(float(score), 3),
            }
            for i, score in top
        ],
    } 