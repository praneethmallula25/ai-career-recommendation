import pandas as pd
import os
from sklearn.neighbors import NearestNeighbors

# Get the directory of this file (career_model.py)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Build absolute path to data/careers.csv
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "careers.csv")

# Load dataset
data = pd.read_csv(DATA_PATH)

X = data.drop("career", axis=1)
y = data["career"]

# Train KNN model
model = NearestNeighbors(n_neighbors=3, metric="cosine")
model.fit(X)

def recommend_career(user_skills):
    distances, indices = model.kneighbors([user_skills])
    return y.iloc[indices[0]].tolist()
