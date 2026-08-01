# 🎬 Film Geek Website
![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue?logo=sqlite)
![HTML5](https://img.shields.io/badge/HTML5-Frontend-orange?logo=html5)
![CSS3](https://img.shields.io/badge/CSS3-Frontend-blue?logo=css3)
![JavaScript](https://img.shields.io/badge/JavaScript-Language-yellow?logo=javascript)
![CS50](https://img.shields.io/badge/CS50-Final%20Project-red?logo=harvard)

Film Geek is a movie discovery website created as the final project for the CS50 course.  
The idea behind this project comes from a common situation: wanting to watch a movie but not knowing which one to choose.

The website helps users discover movies that match their preferences by providing an easy-to-use search system with multiple optional filters, including genre, director, actors, production year, and IMDb rating.

## ✨ Features

Users can search for movies using multiple optional filters:

- 🎭 Genre
- 🎬 Director name
- 👤 Actor name
- 📅 Production year range
- ⭐ Minimum IMDb rating

After searching, users can view a list of matching movies including:

- Movie poster
- Title
- Link to detailed information

The details page provides additional information such as:

- Director
- Cast
- Genre
- IMDb rating

## 🛠️ Technologies

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript

## ⚙️ Development Process

Due to the limitations of accessing IMDb's complete database, I collected data from IMDb's Top 250 Movies list using a Python script and stored it in a SQLite database.

This project helped me improve my skills in:

- Database design and SQL queries
- Backend development with Flask
- API usage
- Frontend development with HTML and CSS

## 📁 Project Structure

```text
Film-Geek-Website/
│
├── static/ # CSS files and images
├── templates/ # HTML templates
├── app.py # Flask backend application
├── create_sql.py # Database creation script
└── movies.db # SQLite database
```

## 💡 Possible Improvements

Planned improvements include:

- Personalized movie recommendations
- User reviews and ratings
- User watchlists
- Advanced filtering options

## 👨‍💻 Author

**Mohammad Erfan Ranjbarkohan**

---

Film Geek demonstrates my interest in web development, databases, and building practical software solutions.
