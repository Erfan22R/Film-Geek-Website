from flask import Flask, render_template, request, redirect, url_for, session
from datetime import date
import sqlite3

app = Flask(__name__)

@app.context_processor
def inject_current_year():
    return {"current_year": date.today().year}

def get_db_connection():
    conn = sqlite3.connect('movies.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['GET'])
def search():
    genre = request.args.get('genre', '').strip()
    director = request.args.get('director', '').strip()
    actor = request.args.get('actor', '').strip()
    start_year = request.args.get('start_year', '').strip()
    end_year = request.args.get('end_year', '').strip()
    min_rating = request.args.get('min_rating', '').strip()

    current_year = date.today().year
    year_error = None
    parsed_years = {}

    for field, label in (("start_year", "From Year"), ("end_year", "To Year")):
        value = request.args.get(field, '').strip()
        if not value:
            parsed_years[field] = None
        elif not value.isascii() or not value.isdigit():
            year_error = f"{label} must be a whole number."
            break
        elif len(value) > 4 or not 1888 <= int(value) <= current_year:
            year_error = f"{label} must be between 1888 and {current_year}."
            break
        else:
            parsed_years[field] = int(value)

    if not year_error:
        start_value = parsed_years.get("start_year")
        end_value = parsed_years.get("end_year")
        if start_value is not None and end_value is not None and start_value > end_value:
            year_error = "From Year cannot be after To Year."

    if year_error:
        return render_template(
            'results.html',
            results=[],
            validation_error=year_error,
        ), 400

    query = "SELECT * FROM movies WHERE 1=1"
    params = []

    if genre:
        query += " AND Genre LIKE ?"
        params.append(f"%{genre}%")
    if director:
        query += " AND Director LIKE ?"
        params.append(f"%{director}%")
    if actor:
        query += " AND Actors LIKE ?"
        params.append(f"%{actor}%")
    if start_year:
        query += " AND Year >= ?"
        params.append(start_year)
    if end_year:
        query += " AND Year <= ?"
        params.append(end_year)
    if min_rating:
        query += " AND imdbRating >= ?"
        params.append(min_rating)

    conn = get_db_connection()
    cursor = conn.execute(query, params)
    results = cursor.fetchall()
    conn.close()

    if not results:
        return render_template('NotFound.html')
    return render_template('results.html', results=results)

@app.route('/movie/<imdbID>')
def movie_details(imdbID):
    conn = get_db_connection()
    query = "SELECT * FROM movies WHERE imdbID = ?"
    movie = conn.execute(query, (imdbID,)).fetchone()
    conn.close()

    if not movie:
        return "Movie not found."
    return render_template('details.html', movie=movie)

if __name__ == "__main__":
    app.run(debug=True)
