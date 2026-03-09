# CodeAlpha Task 1 – Simple URL Shortener

## Overview

This project is a **Simple URL Shortener API** built using **Flask** and **SQLite**.

It accepts a long URL and generates a unique short code that redirects to the original URL.

---

## Features

* Generate short URLs from long URLs
* Store URL mappings in a SQLite database
* Redirect users from short URL to original URL
* REST API endpoint for URL shortening

---

## Tech Stack

* Python
* Flask
* SQLite
* Git & GitHub

---

## Project Structure

```
url-shortener
│
├── app.py
├── database.py
├── urls.db
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```
git clone https://github.com/SoumyaGawande/CodeAlpha_Task1_URL-Shortener.git
```

Navigate to the project:

```
cd url-shortener
```

Install dependencies:

```
pip install -r requirements.txt
```

Run the server:

```
python app.py
```

---

## API Endpoint

### Shorten URL

```
POST /shorten
```

Request body:

```
{
  "long_url": "https://example.com"
}
```

Response:

```
{
  "short_url": "http://127.0.0.1:5000/Ab3xYz"
}
```

---

## Redirect

Opening the generated short URL redirects to the original long URL.

Example:

```
http://127.0.0.1:5000/Ab3xYz
```

---
