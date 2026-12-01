# ☕ Coffee Rating Application

A web-based Coffee Rating Application built using Python Flask, HTML, CSS, JavaScript, and SQLite.

## Features

- Displays five different coffee items.
- Users can vote for their favourite coffee.
- Vote counts update instantly.
- Votes are stored in an SQLite database.
- Vote counts remain saved even after refreshing the page.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- SQLite

## Project Structure

```text
Coffee-Rating-App/
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python app.py
```

4. Open `http://127.0.0.1:5000` in your browser.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/coffees` | Display all coffees |
| POST | `/api/vote/<coffee_id>` | Increase a coffee's vote count |

## Database

SQLite stores coffee names, descriptions, and vote counts.

## Project ID

**TASK 3 – Coffee Rating Application**

## Developer

Moushmi Navaladi