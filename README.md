# 🎬 Movie Recommendation System

A content-based movie recommendation system that suggests similar movies based on a user's favourite movie, using text similarity techniques.

## 📌 Problem Statement

Users often struggle to find new movies similar to the ones they already love. This project solves that by taking a movie name as input and recommending the most similar movies based on genre, keywords, cast, and director — without needing any user rating history.

## 📊 Dataset

- **Source:** TMDB 5000 Movie Dataset
- **Total Records:** 4803 movies
- **Features Used:**
  - `genres`
  - `keywords`
  - `tagline`
  - `cast`
  - `director`

## ⚙️ Approach / Methodology

1. **Data Preprocessing**
   - Missing values in the selected features were replaced with empty strings to avoid errors during text processing.

2. **Feature Combination**
   - The five selected text features (genres, keywords, tagline, cast, director) were combined into a single text string for each movie.

3. **Text Vectorization (TF-IDF)**
   - Used `TfidfVectorizer` from scikit-learn to convert the combined text into numerical feature vectors.
   - TF-IDF assigns higher weight to rare, meaningful words and lower weight to common words, making it effective for measuring content similarity.

4. **Similarity Calculation (Cosine Similarity)**
   - Computed pairwise cosine similarity between all movie vectors to measure how similar each movie is to every other movie.

5. **Matching User Input**
   - Used Python's `difflib.get_close_matches()` to find the closest matching movie title even if the user's input has typos or different casing.

6. **Generating Recommendations**
   - Sorted all movies by similarity score (highest to lowest) relative to the matched movie and displayed the top recommendations.

## 🧰 Tech Stack

- **Language:** Python
- **Libraries:** Pandas, NumPy, Scikit-learn, difflib
- **Web Framework:** Streamlit (for the interactive web app)

## 🔄 How It Works (Workflow)

```
User Input → Find Closest Matching Title → Get Movie Index →
Compute Similarity Scores → Sort by Similarity → Display Top Recommendations
```

## 🖥️ Sample Output

**Input:** Iron Man

**Output:**
1. Iron Man 2
2. Iron Man 3
3. Avengers: Age of Ultron
4. The Avengers
5. Captain America: Civil War
... (and more)

## 🚀 How to Run

1. Clone/download this repository.
2. Install the required libraries:
   ```
   pip install streamlit pandas numpy scikit-learn
   ```
3. Make sure `movies.csv` is in the same folder as `app.py`.
4. Run the app:
   ```
   python -m streamlit run app.py
   ```
5. The app will open automatically in your browser.

## 🔮 Future Improvements

- Add collaborative filtering using user ratings for more personalized recommendations.
- Use a larger, more recent movie dataset.
- Improve the UI with movie posters and additional details fetched from an API.
- Deploy the app online (e.g., Streamlit Community Cloud) for public access.

## 📝 Conclusion

This project demonstrates a practical implementation of content-based filtering using TF-IDF and cosine similarity — core concepts used in real-world recommendation systems like Netflix and YouTube. It was built as part of an AI internship project.


























































































































































