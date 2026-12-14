# 🎬 Movie Recommendation System

A Machine Learning-based Movie Recommendation System built using Python and Streamlit. This application recommends similar movies based on the selected movie using a similarity score.

## 🚀 Features

- Movie recommendations
- Top 5 similar movie suggestions
- Movie posters using TMDB API
- Movie ratings
- Release year
- Similarity score
- Interactive Streamlit web application

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- TMDB API

## 📂 Project Structure
```
Movie-Recommendation-System/
│
├── app.py
├── train_model.py
├── requirements.txt
├── movies.pkl
├── similarity.pkl
├── tmdb_5000_movies.csv
└── tmdb_5000_credits.csv
```

## ⚙️ Installation

1. Clone the repository:
```
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:
```
cd Movie-Recommendation-System
```

3. Install dependencies:
```
pip install -r requirements.txt
```

4. Run the application:
```
python -m streamlit run app.py
```

## 🔑 TMDB API Setup

Get your API key from [The Movie Database](https://www.themoviedb.org/settings/api).



Add your API key inside `app.py`:
```
API_KEY = "308223f88ab64e3fd8eecf025eb476ec"
```

**Important:** Do not upload your private API key to GitHub. Use environment variables or Streamlit secrets.

## 🎯 Project Objective

The objective of this project is to recommend movies based on similarity and provide users with an interactive movie discovery experience.

## 👨‍💻 Author

Praveena | Data Science
