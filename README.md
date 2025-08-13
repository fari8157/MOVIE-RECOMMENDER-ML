# 🎬 Movie Recommendation Web App (Django + ML)

An end-to-end **Movie Recommendation System** built with **Django** (web) and **scikit-learn** (ML).  
Users pick a movie and get the **top-5 similar movies** based on collaborative filtering (cosine similarity over user–movie ratings).

---

## 🚀 Features
- Django web UI (server-rendered form)
- Fast recommendations using precomputed **cosine similarity**
- Uses the classic **MovieLens 100k** dataset
- Clean project structure and reproducible setup
- Ready for Git/GitHub and deployment

---

## 🧰 Tech Stack
- **Python** 3.10+
- **Django** 5.x
- **pandas**, **numpy**, **scikit-learn**

---

## 📦 Project Structure
```
movierec/                       # Django project root
├─ manage.py
├─ movierec/                    # Project settings/urls
│  ├─ __init__.py
│  ├─ settings.py
│  ├─ urls.py
│  └─ wsgi.py
└─ recommender/                 # App with ML logic + templates
   ├─ __init__.py
   ├─ utils.py                  # Loads data, builds matrix, cosine similarity, recommend()
   ├─ views.py
   ├─ templates/
   │  └─ home.html
   └─ data/                     # Place MovieLens files here
      ├─ u.data
      └─ u.item
```

> **Note:** `recommender/data/` must contain `u.data` and `u.item` from MovieLens.

---

## 🗂 Dataset (MovieLens 100k)
Download the **small** dataset from GroupLens (MovieLens 100k).  
Files we need:
- `u.data` — userId, movieId, rating, timestamp
- `u.item` — movieId, title

Place both files here: `movierec/recommender/data/`

---

## 🏁 Quick Start (TL;DR)
```bash
# 0) Clone your repository (or create a new folder)
git clone <your-repo-url> movierec
cd movierec

# 1) Create & activate a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
# source venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) (One-time) Put the dataset into recommender/data/
#    Make sure recommender/data/u.data and recommender/data/u.item exist

# 4) Run the server
python manage.py runserver

# Visit http://127.0.0.1:8000
```

