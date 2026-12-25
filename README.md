# Quick Notes Application

A simple full-stack note-taking web application built using Python, Flask, SQLite, HTML, CSS, and JavaScript. Users can create and save notes, view previously saved notes, and access them even after restarting the server.

## Features

- Create and save notes.
- Store notes permanently using SQLite.
- Display saved notes without reloading the page.
- Show newest notes first.
- Reject empty notes and invalid inputs on the server.
- Limit note length to 1,000 characters.
- Display note creation date and time.

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript
- Fetch API

## Project Structure

```text
VirtualWorks_Quick_Notes/
│
├── app.py
├── requirements.txt
├── check_notes.py
├── README.md
├── .gitignore
├── screenshot.png
│
└── static/
    ├── index.html
    ├── app.js
    └── style.css
```

The `notes.db` database is created automatically when the application starts.

## Requirements

- Python 3.10 or later
- pip
- Web browser

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd VirtualWorks_Quick_Notes
```

### 3. Create a virtual environment

**Windows:**

```powershell
python -m venv .venv
```

### 4. Install dependencies

```powershell
.venv\Scripts\python -m pip install -r requirements.txt
```

### 5. Run the application

```powershell
.venv\Scripts\python app.py
```

### 6. Open the application

Visit:

http://127.0.0.1:5000

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/notes` | Retrieve all saved notes |
| POST | `/notes` | Create a new note |

### POST Request Example

```json
{
  "text": "My first note"
}
```

### Successful Response

HTTP Status: `201 Created`

```json
{
  "id": 1,
  "text": "My first note",
  "created_at": "2026-12-24 12:00:00"
}
```

### Validation

The server rejects:
- Empty notes.
- Notes containing only spaces.
- Missing text fields.
- Non-string text values.
- Invalid JSON requests.
- Notes exceeding 1,000 characters.

Invalid requests return HTTP `400 Bad Request`.

## Testing

The application was tested using the provided `check_notes.py` script.

### Initial Testing

Command:

```bash
python check_notes.py
```

Result: **11 passed, 0 failed.**

Tests covered:
- GET and POST API functionality.
- Empty and invalid input rejection.
- Successful note creation.
- JSON response validation.
- Newest-first ordering.
- Required database fields.

### Database Persistence Testing

After restarting the Flask server:

```bash
python check_notes.py --after-restart
```

Result: **2 passed, 0 failed.**

This confirmed that previously saved notes remain available after restarting the server.

## Application Screenshot

![Quick Notes Application](screenshot.png)

## What I Learned

Through this project, I gained practical experience in:

- Developing a backend application using Flask.
- Connecting Python applications to SQLite databases.
- Creating and testing REST API endpoints.
- Using JavaScript Fetch API to communicate with a backend.
- Validating user input on the server.
- Storing and retrieving data from a database.
- Testing application functionality and database persistence.

## Acknowledgement

Developed as part of the VirtualWorks Full Stack Development Internship task.

