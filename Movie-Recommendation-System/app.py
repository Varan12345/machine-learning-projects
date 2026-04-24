import streamlit as st
import pandas as pd
import pickle
import requests

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="Netflix Recommender", layout="wide")

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>
body {
    background-color: #0e1117;
}

.title {
    text-align: center;
    font-size: 50px;
    font-weight: bold;
    color: #E50914;
}

.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 30px;
}

.stButton>button {
    background-color: #E50914;
    color: white;
    border-radius: 8px;
    height: 45px;
    width: 200px;
    font-size: 18px;
}

img {
    border-radius: 10px;
    transition: transform 0.3s;
}

img:hover {
    transform: scale(1.1);
}

.movie-title {
    text-align: center;
    font-size: 14px;
    margin-top: 5px;
}
</style>
""", unsafe_allow_html=True)

# -------------------- LOAD DATA --------------------
similarity_df = pickle.load(open('similarity.pkl', 'rb'))

# -------------------- TMDB API --------------------
API_KEY = "3b10997d96818f7d936d74b0be6c8139"

# -------------------- FUNCTIONS --------------------

def fetch_poster(movie_name):
    try:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_name}"
        response = requests.get(url, timeout=5)
        data = response.json()

        if data.get("results"):
            poster_path = data['results'][0].get('poster_path')
            if poster_path:
                return "https://image.tmdb.org/t/p/w500/" + poster_path
    except:
        pass

    return "https://via.placeholder.com/300x450?text=No+Image"


def fetch_details(movie_name):
    try:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_name}"
        response = requests.get(url, timeout=5)
        data = response.json()

        if data.get("results"):
            movie = data['results'][0]
            rating = movie.get("vote_average")
            overview = movie.get("overview")
            return rating, overview
    except:
        pass

    return None, None


# -------------------- HEADER --------------------
st.markdown('<div class="title">🎬 Netflix Recommender</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Find movies you’ll love 🍿</div>', unsafe_allow_html=True)

# -------------------- SELECT MOVIE --------------------
movie_list = similarity_df.columns.tolist()
selected_movie = st.selectbox("🎥 Choose a movie", movie_list)

# -------------------- NUMBER OF RECOMMENDATIONS --------------------
top_n = st.slider("📊 Number of recommendations", 5, 15, 5)

# -------------------- RECOMMEND --------------------
if st.button("🔥 Recommend"):

    similar_scores = similarity_df[selected_movie].sort_values(ascending=False)[1:top_n+1]

    st.subheader("🍿 Recommended Movies")

    cols = st.columns(5)

    for i, movie in enumerate(similar_scores.index):

        with cols[i % 5]:

            poster = fetch_poster(movie)
            rating, overview = fetch_details(movie)

            st.image(poster)

            st.markdown(f"<div class='movie-title'><b>{movie}</b></div>", unsafe_allow_html=True)

            if rating:
                st.caption(f"⭐ Rating: {rating}")

            if overview:
                st.caption(overview[:100] + "...")