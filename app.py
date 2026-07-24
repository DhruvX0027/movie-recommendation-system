import streamlit as st
import pandas as pd
import numpy as np
import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Page title
st.title('🎬 Movie Recommendation System')

# Load and prepare data (yeh sab background mein chalega)
@st.cache_data
def load_data():
    movies_data = pd.read_csv('movies.csv')

    selected_features = ['genres', 'keywords', 'tagline', 'cast', 'director']
    for feature in selected_features:
        movies_data[feature] = movies_data[feature].fillna('')

    combined_features = (movies_data['genres'] + ' ' + movies_data['keywords'] + ' ' +
                          movies_data['tagline'] + ' ' + movies_data['cast'] + ' ' +
                          movies_data['director'])

    vectorizer = TfidfVectorizer()
    feature_vectors = vectorizer.fit_transform(combined_features)

    similarity = cosine_similarity(feature_vectors)

    return movies_data, similarity

movies_data, similarity = load_data()
list_of_all_titles = movies_data['title'].tolist()

# User input
movie_name = st.text_input('Enter Your Favourite Movie Name:')

if st.button('Recommend'):
    if movie_name:
        find_close_match = difflib.get_close_matches(movie_name, list_of_all_titles)

        if find_close_match:
            close_match = find_close_match[0]
            index_of_the_movie = movies_data[movies_data.title == close_match]['index'].values[0]

            similarity_score = list(enumerate(similarity[index_of_the_movie]))
            sorted_similar_movies = sorted(similarity_score, key=lambda x: x[1], reverse=True)

            st.subheader(f"Movies suggested based on '{close_match}':")

            i = 1
            for movie in sorted_similar_movies:
                index = movie[0]
                title_from_index = movies_data[movies_data.index == index]['title'].values[0]
                if i < 30 and index != index_of_the_movie:
                    st.write(f"{i}. {title_from_index}")
                    i += 1
        else:
            st.error("Movie nahi mili. Spelling check karo ya koi doosri movie try karo.")
    else:
        st.warning("Movie not found. Try another Name!")