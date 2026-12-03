
# Personal Expense Tracker

A web-based Personal Expense Tracker built using Python, Flask, SQLite, HTML, CSS, and JavaScript.

This application helps users manage daily expenses, monitor spending habits, and view monthly and category-wise expense reports.

## Features

- Add new expenses
- View all expense records
- Edit existing expenses
- Delete expenses
- Search expenses by name
- Filter expenses by category
- View total expenses
- View current month's expenses
- View total transactions
- Category-wise expense summary
- Category-wise pie chart
- Monthly expense analysis chart
- Monthly expense report
- Export expense records to CSV
- Input validation
- Responsive user interface

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript
- Chart.js

## Project Structure

    Personal Expenses Tracker/
    │
    ├── app.py
    ├── expenses.db
    ├── requirements.txt
    ├── .gitignore
    │
    ├── templates/
    │   ├── index.html
    │   └── edit.html
    │
    └── static/
        └── style.css

## Installation and Setup

### 1. Clone the repository

    git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Open the project folder

    cd "Personal Expenses Tracker"

### 3. Create a virtual environment

    python -m venv venv

### 4. Activate the virtual environment

Windows PowerShell:

    .\venv\Scripts\Activate.ps1

### 5. Install dependencies

    pip install -r requirements.txt

### 6. Run the application

    python app.py

### 7. Open in browser

    http://127.0.0.1:5000

## Database

SQLite is used to store expense records locally.

The database table contains:

- Expense ID
- Expense Name
- Amount
- Category
- Date

## Future Improvements

- User login and registration
- Budget setting and tracking
- PDF report generation
- Advanced expense analytics
- Cloud database integration

## Author

Developed as a Python Full Stack Development project.
