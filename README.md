# 🚦 Smart Traffic Violation Logger (STVL)

The **Smart Traffic Violation Logger** is a Flask-based web application designed to record and manage traffic rule violations digitally.  
It allows administrators to add violations, generate QR codes, and lets users check their challan status publicly.



## 📌 Features
- Add and store traffic violations with fine details.
- Automatically generate QR codes for each challan.
- Public status page accessible through QR code.
- View history of all violations with search and filter options.
- Update challan status (Paid/Unpaid).
- Simple, responsive, and easy-to-use Bootstrap interface.



## 🛠️ Tech Stack
- **Frontend:** HTML, CSS, Bootstrap 5  
- **Backend:** Python (Flask)  
- **Database:** SQLite  
- **Libraries:** Flask-SQLAlchemy, qrcode  



## 📂 Folder Structure
Smart-Traffic-Violation-Logger/
│
├── app.py
├── models.py
├── database.db
│
├── static/
│ ├── qr_codes/
│ └── css/
│ └── style.css
│
├── templates/
│ ├── layout.html
│ ├── home.html
│ ├── add_violation.html
│ ├── view_history.html
│ ├── challan.html
│ └── status_public.html
│
├── README.md
├── LICENSE
└── .gitignore




## 🚀 How to Run Locally
```bash
# 1️⃣ Clone this repository
git clone https://github.com/<your-username>/Smart-Traffic-Violation-Logger.git
cd Smart-Traffic-Violation-Logger

# 2️⃣ Create a virtual environment
python -m venv venv
venv\Scripts\activate   # (Windows)
# or
source venv/bin/activate  # (Mac/Linux)

# 3️⃣ Install dependencies
pip install flask flask-sqlalchemy qrcode[pil]

# 4️⃣ Run the application
python app.py

# 5️⃣ Open your browser
http://127.0.0.1:5000
📸 Screenshots
🏠 Home Page

➕ Add Violation Form

📋 Challan with QR Code

🔍 Violation History Page

🌐 Public Status Page

🤝 Contribution
Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.