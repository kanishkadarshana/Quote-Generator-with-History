# KANISHANA – Quote Generator with History

**Little Moments, Big Inspiration ✨**

KANISHANA is a mood-based quote generator website that helps users find inspiration according to how they feel. Users can select their mood, generate random quotes, and save their favourite inspirational moments in a quote history.

## Features

- **Mood-Based Quotes:** Choose from 8 moods – Happy, Sad, Stressed, Motivated, Lonely, Confused, Grateful and Peaceful.
- **Random Quote Generator:** Fetch random inspirational quotes using the DummyJSON API.
- **Quote History:** View the last 10 generated quotes.
- **SQLite Database:** Stores quotes, authors, moods and timestamps.
- **Duplicate Prevention:** Prevents duplicate quote entries.
- **Error Handling:** Displays a friendly message if the quote API is unavailable.
- **Responsive Design:** Works on desktop and mobile devices.
- **Beautiful UI:** Warm colours, animations and a cozy café-inspired design.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Requests
- DummyJSON Quotes API

## Project Structure

```text
Quote Generator with History/
│
├── app.py
├── requirements.txt
├── Procfile
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── images/
    ├── style.css
    └── script.js
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd "Quote Generator with History"
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open in your browser

```text
http://127.0.0.1:5000
```

The SQLite database is automatically created when the application starts.

## API Used

DummyJSON Quotes API:

https://dummyjson.com/quotes/random

The Flask backend fetches random quotes using Python Requests with a timeout.

Mood-based quotes are provided through curated mood-specific collections.

## Database

SQLite stores:

- Quote text
- Author
- Selected mood
- Date and time

The application keeps the latest 10 quotes in the history display.

## Future Improvements

- Save favourite quotes.
- Share quotes on social media.
- Add more moods and quote categories.
- Add user accounts and personal collections.

---

**Made with love by KANISHANA 🤎**

*Little Moments, Big Inspiration.*
## Project Screenshot

![KANISHANA Homepage](screenshots/home.png)