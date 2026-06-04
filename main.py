import pickle
import streamlit as st
import requests
import os
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from dotenv import load_dotenv

load_dotenv()

# Fetch poster from OMDb
def fetch_poster(movie_title):
    api_key = st.secrets["OMDB_API_KEY"]


    url = f"https://www.omdbapi.com/?t={movie_title}&apikey={api_key}"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        if data.get("Poster") and data["Poster"] != "N/A":
            return data["Poster"]

    except Exception:
        pass

    return None


# Recommendation function
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movie_names = []
    recommended_movie_posters = []

    for i in distances[1:6]:
        movie_name = movies.iloc[i[0]].title

        recommended_movie_names.append(movie_name)
        recommended_movie_posters.append(
            fetch_poster(movie_name)
        )

    return recommended_movie_names, recommended_movie_posters


# Page title
st.header('🎬 Movie Recommender System')


# Load data
movies = pickle.load(open('movie_list.pkl', 'rb'))

cv = CountVectorizer(max_features=5000, stop_words='english')

vectors = cv.fit_transform(movies['tags']).toarray()

similarity = cosine_similarity(vectors)


# Movie dropdown
movie_list = movies['title'].values

selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)


# Show recommendations
if st.button('Show Recommendation'):

    names, posters = recommend(selected_movie)

    cols = st.columns(5)

    for idx, col in enumerate(cols):

        with col:

            if posters[idx]:
                st.image(posters[idx])

            st.write(names[idx])