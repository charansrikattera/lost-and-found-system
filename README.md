# 🔍 Lost and Found Management System

A Python-based **Lost and Found Management System** developed using Object-Oriented Programming (OOP). This terminal-based application helps users register their belongings, report found items, search for missing belongings, submit claims, and receive automatic email notifications when a matching item is found.

The system also includes an Admin Panel to manage users, monitor reported items, and verify ownership claims.

---

## 🚀 Features

### 👤 User Management
- Create a new user account.
- Secure login with username and password.
- Store user details using JSON.
- Logout functionality.

### 📦 Item Registration
- Register personal belongings.
- Enter item name, color, brand, and unique identification details.
- Automatically generate item ID.
- Add secret marks and keywords for ownership verification.

### 🔎 Lost and Found Management
- Report found items.
- Search for registered and reported items.
- Match items based on name, color, and brand.
- Submit requests for lost belongings.
- View matching items.

### 📧 Email Notifications
- Automatically send email notifications when a matching item is reported.
- Uses Gmail SMTP for sending emails.
- Notifies registered owners about matching found items.

### 🔐 Item Claim Verification
- Users can claim their belongings.
- Users must provide their secret identification mark.
- Admin can verify the submitted claim before returning the item.

### 🛠️ Admin Panel
- Admin authentication.
- View all reported items.
- View registered users and their belongings.
- Search for specific items.
- Search for users.
- Review ownership verification details.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| JSON | Data storage |
| OOP | Application structure |
| Regular Expressions | Input validation |
| SMTP | Email notifications |
| EmailMessage | Creating email messages |
| OS Module | File handling |

**External libraries:** None required. The project uses Python's built-in standard library.

---

## 📁 Project Structure

```text
Lost-and-Found-Management-System/
│
├── main.py
├── email_pass.py
├── data.json
├── README.md
└── .gitignore
```

### File Description

- `main.py` – Main application containing all functionalities.
- `email_pass.py` – Stores Gmail credentials for email notifications.
- `data.json` – Stores user accounts, registered items, found items, and requests.
- `.gitignore` – Prevents sensitive files from being uploaded to GitHub.
- `README.md` – Project documentation.

---

## ⚙️ Installation and Setup

### 1. Configure Email Credentials

Create a file named `email_pass.py`:

```python
EMAIL_USER = "your_email@gmail.com"
EMAIL_PASS = "your_16_digit_app_password"
```

**Note:** Use a Google App Password instead of your regular Gmail password. Enable 2-Step Verification before generating an App Password.

### 2. Run the Application

```bash
python main.py
```

---

## 🖥️ Application Menu

### Main Menu

```text
WELCOME:

1. CREATE ACCOUNT
2. USER LOGIN
3. ADMIN LOGIN
4. REPORT A FOUND ITEM
5. EXIT

ENTER YOUR OPTION:
```

### User Menu

```text
MENU:

1. REGISTER MY ITEM
2. REQUEST LOST ITEM
3. REPORT A FOUND ITEM
4. CLAIM MY ITEM
5. LOGOUT

ENTER YOUR OPTION:
```

### Admin Menu

```text
ADMIN MENU:

1. VIEW REPORTED ITEMS
2. VIEW USERS AND ITEMS
3. SEARCH ITEM
4. SEARCH USER
5. LOGOUT

ENTER YOUR OPTION:
```

---

## 🔄 How It Works

1. A user creates an account and logs in.
2. The user registers personal belongings with item details and secret identification marks.
3. If an item is lost, the owner submits a lost-item request.
4. When someone reports a found item, the system checks for matching registered belongings.
5. If a match is identified, an automatic email notification is sent to the registered owner.
6. The owner logs in and submits a claim with their secret identification mark.
7. The admin verifies the ownership details before the item is returned.

---

## 🔒 Security Notes

- Never upload `email_pass.py` to a public GitHub repository.
- Never expose your Gmail App Password.
- Add the following entries to `.gitignore`:

```gitignore
email_pass.py
__pycache__/
*.pyc
```

- Change the default admin credentials before using the application in a real environment.
- For production use, passwords should be securely hashed instead of stored as plain text.

---

## 🎯 Project Objectives

- Develop a real-world problem-solving application using Python.
- Implement Object-Oriented Programming concepts.
- Understand file handling and JSON data persistence.
- Implement automated email notifications using SMTP.
- Apply regular expressions for input validation.
- Develop user and admin authentication systems.
- Implement item matching and ownership verification.

---

## 🔮 Future Enhancements

- Password hashing and improved authentication.
- Admin claim approval and rejection functionality.
- Search filters based on location and brand.
- Improved item-matching algorithms.
- Database integration using SQLite.
- Item history and claim status tracking.

---

## 👨‍💻 Author

**Charan Sri**

B.Tech – Computer Science and Engineering  
Specialization: Artificial Intelligence and Machine Learning

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with Python ❤️**
