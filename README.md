# Team Availability Tracker

A responsive Flask and SQLite application for tracking team availability.

## Features
- Six sample team members stored in SQLite.
- `GET /members` returns member details and availability.
- `PATCH /members/<id>` updates availability using JSON.
- Green cards mean available; grey cards mean unavailable.
- The available-member count updates after a successful server response.
- Failed updates restore the previous toggle state and show an error.
- Data persists after refreshes and application restarts.
- Responsive desktop and mobile layout.

## Requirements
- Python 3.9 or newer

## Run locally
1. Open a terminal in this project folder.
2. Install dependencies: `pip install -r requirements.txt`
3. Start the app: `python app.py`
4. Visit `http://127.0.0.1:5000`

The SQLite database (`team.db`) is created automatically.

## API
- `GET /members`
- `PATCH /members/1` with JSON body `{"available": true}`

## Project structure
```text
team-availability-tracker/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Submission screenshots
Add desktop and phone screenshots here after testing the app.
