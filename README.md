# 🎬 Movie Recommendation System

A simple Python-based **Movie Recommendation System** that allows users to add movies, create user profiles with favorite genres, get movie recommendations, track watched movies, and save/load data using file handling.

This project is built using basic Python concepts and is suitable for beginners learning Python programming.

---

## 📌 Features

✅ Add Movies with Genres  
✅ Add Users with Preferred Genres  
✅ Recommend Movies Based on User Interests  
✅ Mark Movies as Watched  
✅ Store Watch History with Date  
✅ Save Data to File  
✅ Load Saved Data  
✅ Console-Based Menu System  

---

## 🛠️ Technologies Used

- Python 3
- Dictionaries
- Sets
- Lists
- Functions
- File Handling
- Datetime Module

---

## 📂 Project Structure

```bash
Movie-Recommendation-System/
│
├── movie_recommendation.py
├── data.txt
└── README.md
```

---

## 🚀 How to Run the Project

### Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

---

### Step 2: Clone the Repository

```bash
git clone https://github.com/your-username/movie-recommendation-system.git
```

---

### Step 3: Open Project Folder

```bash
cd movie-recommendation-system
```

---

### Step 4: Run the Program

```bash
python movie_recommendation.py
```

---

## 💻 Main Menu

```text
=== Movie Recommendation System ===

1. Add Movie
2. Add User
3. Recommend
4. Watch Movie
5. Save
6. Load
0. Quit
```

---

## 🎯 How It Works

### ➤ Add Movie
Users can add movies along with genres.

Example:
```text
Movie name: Interstellar
Genres: sci-fi, adventure
```

---

### ➤ Add User
Create users with preferred genres.

Example:
```text
Username: Pradeep
Preferred genres: sci-fi, thriller
```

---

### ➤ Recommend Movies
The system recommends movies by matching user preferences with movie genres.

---

### ➤ Watch Movie
Marks a movie as watched and stores the watch history with date.

---

### ➤ Save & Load Data
All movies, users, and watch history can be saved to `data.txt` and loaded later.

---

## 📖 Concepts Covered

This project helps beginners understand:

- Dictionary operations
- Set operations
- File handling
- Data persistence
- User input handling
- Recommendation logic
- Menu-driven programming

---

## 🔐 Sample Data Format

### Movies
```python
movies = {
    "Interstellar": {
        "genres": {"sci-fi", "adventure"},
        "watched": False
    }
}
```

### Users
```python
users = {
    "Pradeep": {
        "pref_genres": {"sci-fi", "thriller"}
    }
}
```

---

## 📅 Watch History Example

```python
{
    "user": "Pradeep",
    "movie": "Interstellar",
    "date": "2026-05-20"
}
```

---

## 🚀 Future Improvements

- GUI using Tkinter
- Database integration (MySQL/SQLite)
- User login system
- Ratings and reviews
- AI-based recommendations
- Web application version

---

## 👨‍💻 Author

**Pradeep Yadav**  
B.Tech Computer Science Engineering Student

---

## 📜 License

This project is developed for educational and learning purposes.
