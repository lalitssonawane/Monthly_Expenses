Monthly_expenses
💰 Monthly Expenses App
A simple and user-friendly Monthly Expenses Management Web Application built using Python, Flask, HTML, CSS, and SQLite.

This application helps users record, manage, and monitor their monthly expenses in one place.

📌 Project Overview
The Monthly Expenses App is designed to make personal expense tracking simple.

Users can:

Add new expenses
Select an expense category
Enter expense amount
Select expense date
View all recorded expenses
Calculate total monthly expenses
Track spending by category
Delete expenses
Manage their monthly budget
The application provides a simple dashboard to understand where money is being spent.

🚀 Features
➕ Add Expense
Users can add an expense by providing:

Expense name
Expense category
Amount
Expense date
Description
📊 Expense Dashboard
The dashboard displays useful information such as:

Total expenses
Number of expenses
Monthly spending
Category-wise spending
🗂️ Expense Categories
Example categories include:

🍔 Food
🚗 Transport
🏠 Rent
🛒 Shopping
💡 Bills
🏥 Medical
🎓 Education
🎬 Entertainment
📱 Mobile/Internet
📦 Other
🗑️ Delete Expense
Users can remove an expense when it is no longer required.

📅 Monthly Tracking
Expenses can be filtered and monitored based on the selected month.

🛠️ Technologies Used
Technology	Purpose
Python	Backend programming
Flask	Web framework
HTML	Web page structure
CSS	Website styling
SQLite	Database
Jinja2	Dynamic HTML templates
📁 Project Structure
monthly-expenses-app/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── add_expense.html
│   └── expenses.html
│
├── static/
│   └── style.css
│
└── database/
    └── expenses.db
⚙️ Installation
1. Clone the Repository
git clone https://github.com/your-username/monthly-expenses-app.git
2. Go to the Project Directory
cd monthly-expenses-app
3. Create a Virtual Environment
python -m venv venv
4. Activate Virtual Environment
Windows
venv\Scripts\activate
Linux / macOS
source venv/bin/activate
5. Install Dependencies
pip install -r requirements.txt
6. Run the Application
python app.py
The application will run locally at:

http://127.0.0.1:5000/
📦 Requirements
Example requirements.txt:

Flask
Install all required packages using:

pip install -r requirements.txt
🗄️ Database
The application uses SQLite to store expense information.

Example database table:

CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    expense_name VARCHAR(100),
    category VARCHAR(50),
    amount REAL,
    expense_date TEXT,
    description TEXT
);
Example Expense Data
ID	Expense Name	Category	Amount	Date
1	Lunch	Food	₹250	2026-08-01
2	Bus Ticket	Transport	₹50	2026-08-02
3	Electricity Bill	Bills	₹1,500	2026-08-05
4	Shopping	Shopping	₹2,000	2026-08-10
🔄 Application Flow
User
  ↓
Flask Web Application
  ↓
HTML + CSS Interface
  ↓
Add Expense
  ↓
Flask Backend
  ↓
SQLite Database
  ↓
Retrieve Expenses
  ↓
Dashboard
  ↓
Monthly Expense Analysis
💡 Example Use Case
Suppose a user earns:

Monthly Salary = ₹50,000
And records:

Food          = ₹5,000
Transport     = ₹3,000
Rent          = ₹15,000
Shopping      = ₹4,000
Bills         = ₹3,000
Entertainment = ₹2,000
Total expenses:

₹32,000
Remaining amount:

₹50,000 - ₹32,000 = ₹18,000
The application can help the user understand their spending and manage their remaining monthly income.

🎯 Future Enhancements
The project can be extended with:

📈 Expense charts
📊 Category-wise graphs
💵 Salary management
💰 Monthly savings calculation
🔐 User login and authentication
📅 Date-wise filtering
📥 Export expenses to CSV
📄 Generate PDF reports
🌐 Deploy on Google Cloud / Render / Railway
📱 Responsive mobile UI
🔔 Budget limit notifications
🔒 Security Improvements
For production deployment, consider adding:

User authentication
Password hashing
Input validation
CSRF protection
Secure database configuration
Environment variables for secrets
👨‍💻 Author
Lalit Sonawane

Data Engineer | Python | SQL | Data Engineering | Machine Learning

⭐ Project Goal
The main goal of this project is to create a simple personal finance application that helps users:

Track expenses → Understand spending → Control budget → Increase savings

📜 License
This project is created for learning and educational purposes.
