# Personal Expense Tracker

A web application built with Python, Streamlit and Pandas that helps users record income and expenses, view transaction history and understand category-wise spending.

## Business Context
Many people spend money daily on food, travel, bills and other needs, but they don't track it properly.

## Problem Statement
Managing income and expenses manually is unorganized, so people can't see where their money is going.

## Objective
To build a simple web app that records income and expenses and shows the balance and category-wise spending.

## Features
- Add income (with source) and expenses (7 categories: Food, Travel, Shopping, Bills, Education, Medical, Others)
- Input validation (empty source and zero amount are rejected)
- View all transactions in a table
- Total income, total expense and balance
- Category-wise expense summary with a bar chart
- Data saved in a CSV file, so it stays after refreshing the page

## Tech Stack
- Python
- Streamlit
- Pandas

## How to Run
```
pip install -r requirements.txt
streamlit run main.py
```

## Project Structure
```
main.py            -> the Streamlit app
requirements.txt   -> libraries needed
```

## Key Insights
The summary page shows total income, total expense and balance at a glance, and the chart shows which category takes the most money.

## Future Improvements
- Edit and delete transactions
- Monthly trend charts
- Budget alerts
- Database (MySQL) instead of CSV
- User login
