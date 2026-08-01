# 🎬 Film Geek Website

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

Film-Geek-Website/
│
├── static/ # Contains CSS files, images, and other static assets
│
├── templates/ # Contains HTML templates for different pages
│
├── app.py # Main Flask application and backend logic
│
├── create_sql.py # Script used to create and populate the database
│
└── movies.db # SQLite database containing movie information

## 🚀 Future Improvements

Planned improvements include:

- Personalized movie recommendations
- User reviews and ratings
- User watchlists
- Advanced filtering options

## 👨‍💻 Author

**Mohammad Erfan Ranjbarkohan**

---

Film Geek demonstrates my interest in web development, databases, and building practical software solutions.
