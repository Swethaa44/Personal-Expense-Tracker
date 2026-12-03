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

```text
Personal-Expense-Tracker/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── index.html
│   └── edit.html
│
└── static/
    └── style.css
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Swethaa44/Personal-Expense-Tracker.git
```

### 2. Open the project folder

```bash
cd Personal-Expense-Tracker
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in browser

Visit:

```text
http://127.0.0.1:5000
```

## Database

SQLite is used to store expense records locally.

The database table contains:

- Expense ID
- Expense Name
- Amount
- Category
- Date

The database file is automatically created when the application runs.

## Future Improvements

- User login and registration
- Budget setting and tracking
- PDF report generation
- Advanced expense analytics
- Cloud database integration

## GitHub Repository

[Personal Expense Tracker](https://github.com/Swethaa44/Personal-Expense-Tracker)

## Author

**Swethaa D M**

B.E. Electronics and Communication Engineering

Developed as a Python Full Stack Development project.
## Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Expense Analytics
![Expense Analytics](screenshots/expense-analytics.png)

### Expense Report
![Expense Report](screenshots/expense-report.png)

### Expense History
![Expense History](screenshots/expense-history.png)
