import streamlit as st
import pickle
import requests

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# LOAD MODEL 
movies = pickle.load(open("C:/Users/Admin/Downloads/Movie Recommendation System(ML)/movies.pkt","rb"))
similarity = pickle.load(open("C:/Users/Admin/Downloads/Movie Recommendation System(ML)/similarity.pkt","rb"))


import requests

API_KEY = "308223f88ab64e3fd8eecf025eb476ec"

def get_poster(movie_name):

    url = "https://api.themoviedb.org/3/search/movie"
    params = {
        "api_key": API_KEY,
        "query": movie_name
    }

    response = requests.get(url, params=params)
    data = response.json()

    if data["results"]:

        poster_path = data["results"][0]["poster_path"]

        if poster_path:
            return "https://image.tmdb.org/t/p/w500" + poster_path

    return None


# RECOMMENDATION FUNCTION

def recommend(movie_name):

    movie_index = movies[
        movies["title"] == movie_name
    ].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        enumerate(distances),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    return [
        (int(index), float(score))
        for index, score in movie_list
    ]


# MAIN UI
st.title("🎬 Movie Recommendation System")

st.write(
    "Find your next favourite movie "
    "with Machine Learning!"
)

st.divider()

# MOVIE SELECTION
movie_list = movies["title"].values

selected_movie = st.selectbox(
    "Select Your Favourite Movie",
    movie_list
)

# RECOMMEND BUTTON

if st.button("Recommend Movies", type="primary"):

    recommendations = recommend(selected_movie)

    st.subheader("🍿 Recommended Movies")

    cols = st.columns(5)

    for col, (index, score) in zip(cols, recommendations):

        movie = movies.iloc[int(index)]


        with col:

            st.markdown(f"### {movie['title']}")

            poster = get_poster(movie['title'])

            if poster:
                st.image(
                    "https://image.tmdb.org/t/p/w500" + poster,
                    use_container_width=True
                )
            else:
                st.info("Poster Not Available")

            st.write("⭐ Similarity:", round(float(score), 2))

            if "vote_average" in movies.columns:
                st.write("Rating:", movie["vote_average"])

            if "release_date" in movies.columns:
                st.write("Year:", str(movie["release_date"])[:4])

            with st.expander("Movie Details"):
                st.write(movie["overview"])

st.divider()

st.caption("Developed using Python, Pandas, Scikit-learn and Streamlit")
