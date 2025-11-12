import streamlit as st
import pickle
import requests
import urllib3
urllib3.disable_warnings()

# ✅ Fetch movie poster safely
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=c7ec19ffdd3279641fb606d19ceb9bb1&language=en-US"
    try:
        response = requests.get(url, verify=False, timeout=5)
        data = response.json()
        poster_path = data.get("poster_path")
        if poster_path:
            return "https://image.tmdb.org/t/p/w500" + poster_path
        else:
            return "https://via.placeholder.com/500x750?text=No+Image"
    except:
        return "https://via.placeholder.com/500x750?text=Error"

# ✅ Load data
movies = pickle.load(open("movies_list.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))
movies_list = movies['title'].values

st.title("🎬 Movie Recommender System")

# ✅ Dropdown
selectvalue = st.selectbox("Select a movie", movies_list)

# ✅ Recommend function
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distance = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommend_movie = []
    recommend_poster = []
    for i in distance[1:6]:
        movie_id = movies.iloc[i[0]].id
        recommend_movie.append(movies.iloc[i[0]].title)
        recommend_poster.append(fetch_poster(movie_id))
    return recommend_movie, recommend_poster

# ✅ Show recommended movies
if st.button("🎥 Show Recommendations"):
    movie_names, movie_posters = recommend(selectvalue)
    cols = st.columns(5)

    for idx, col in enumerate(cols):
        with col:
            st.text(movie_names[idx])
            st.image(movie_posters[idx])

# ✅ Button to show sample posters (instead of auto load)
if st.button("🔥 Show Trending Posters"):
    popular_ids = [1632, 299536, 17455, 2830, 429422]
    cols = st.columns(5)
    for idx, col in enumerate(cols):
        with col:
            st.image(fetch_poster(popular_ids[idx]))
            st.text("Trending")
