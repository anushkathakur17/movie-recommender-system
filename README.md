# 🎬 Movie Recommender System

A content-based Movie Recommendation System built using Python, Scikit-Learn, and Streamlit. The application recommends similar movies based on movie metadata and displays movie posters using the OMDb API.

# 🚀 Live Demo

https://movie-recommender-system-4byrmuwulibrukevghkkgw.streamlit.app/

# 📂 GitHub Repository

https://github.com/anushkathakur17/movie-recommender-system

---

# 📖 Project Overview

This project uses Natural Language Processing (NLP) techniques to analyze movie metadata and recommend movies with similar content.

The recommendation engine combines information such as genres, keywords, cast, crew, and movie overviews into a single feature set. These features are vectorized using CountVectorizer and compared using Cosine Similarity to identify movies with similar characteristics.

---

## ✨ Features

* Search and select movies from a dropdown menu
* Content-based movie recommendations
* Displays posters using the OMDb API
* Interactive Streamlit web interface
* Fast recommendation generation using Scikit-Learn

---

## 🛠️ Tech Stack

### Programming Language

* Python

### Libraries & Frameworks

* Pandas
* NumPy
* Scikit-Learn
* Streamlit
* Requests

### Machine Learning / NLP

* CountVectorizer
* Cosine Similarity

### APIs

* OMDb API

---

## 📊 Dataset

Dataset used:

* TMDB 5000 Movies Dataset
* TMDB 5000 Credits Dataset

Source:
https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata

---

## ⚙️ How It Works

1. Movie metadata is cleaned and preprocessed.
2. Relevant features are combined into a single text column called `tags`.
3. CountVectorizer converts text data into numerical vectors.
4. Cosine Similarity measures similarity between movies.
5. The top similar movies are recommended to the user.

---

## 🖥️ Installation

Clone the repository:

```bash
git clone https://github.com/anushkathakur17/movie-recommender-system.git
```

Navigate to the project folder:

```bash
cd movie-recommender-system
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run main.py
```

---

## 📁 Project Structure

```text
movie-recommender-system/
│
├── main.py
├── movie_list.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🎯 Future Improvements

* Hybrid recommendation system
* User ratings integration
* Collaborative filtering
* Movie search autocomplete
* Enhanced UI/UX
* User authentication

---

## 👩‍💻 Author

Anushka Thakur

GitHub:
https://github.com/anushkathakur17
