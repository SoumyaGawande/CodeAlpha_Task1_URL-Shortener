from flask import Flask, request, jsonify, redirect
import sqlite3
import random
import string
from database import init_db

app = Flask(__name__)

init_db()


def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))


@app.route('/')
def home():
    return "URL Shortener API Running"


@app.route('/shorten', methods=['POST'])
def shorten_url():

    data = request.json
    long_url = data.get("long_url")

    short_code = generate_short_code()

    conn = sqlite3.connect("urls.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO urls (short_code, long_url) VALUES (?, ?)",
        (short_code, long_url)
    )

    conn.commit()
    conn.close()

    short_url = f"http://127.0.0.1:5000/{short_code}"

    return jsonify({
        "short_url": short_url
    })


@app.route('/<short_code>')
def redirect_url(short_code):

    conn = sqlite3.connect("urls.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT long_url FROM urls WHERE short_code=?",
        (short_code,)
    )

    result = cursor.fetchone()
    conn.close()

    if result:
        return redirect(result[0])
    else:
        return "URL not found", 404


if __name__ == '__main__':
    app.run(debug=True)