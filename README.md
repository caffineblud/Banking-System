# 🏦 Banking System using Python OOP

A console-based Banking Management System built using **Object-Oriented Programming (OOP)** concepts in Python.

This project simulates basic banking operations like:
- account creation
- deposits & withdrawals
- transaction tracking
- savings/current accounts

It is designed to demonstrate real-world implementation of:
- Encapsulation
- Inheritance
- Polymorphism
- Abstraction

---

# ✨ Features

## 👤 Account Management
- Create Savings Account
- Create Current Account
- Secure PIN verification
- Auto-generated account numbers

## 💳 Banking Operations
- Deposit money
- Withdraw money
- Check balance
- View transaction history

## 📈 Savings Account
- Interest calculation feature

## 🏦 Current Account
- Overdraft withdrawal support

---

# 🧠 OOP Concepts Used

| Concept | Implementation |
|----------|----------------|
| Encapsulation | Private balance & PIN |
| Inheritance | SavingsAccount & CurrentAccount inherit Account |
| Polymorphism | Different withdrawal behavior |
| Abstraction | Shared account functionalities |

---

# 📂 Project Structure

```text
banking_system/
│
├── main.py
├── bank.py
├── account.py
├── savings_account.py
├── current_account.py
└── README.md
```

---

# 🏗️ Classes Overview

## `Account`
Base class responsible for:
- account details
- balance handling
- deposit & withdrawal
- transaction management

---

## `SavingsAccount`
Derived class with:
- interest calculation functionality

---

## `CurrentAccount`
Derived class with:
- overdraft support

---

## `Bank`
Handles:
- account creation
- login system
- account searching
- banking operations

---

# ⚙️ Installation

## Clone Repository

```bash
git clone <your-repository-link>
```

## Navigate to Project Folder

```bash
cd banking_system
```

## Run the Program

```bash
python main.py
```

---

# 🖥️ Main Menu

```text
====== BANKING SYSTEM ======

1. Create Account
2. Login
0. Exit
```

---

# 📋 Account Menu

```text
===== ACCOUNT MENU =====

1. Deposit
2. Withdraw
3. Check Balance
4. Transaction History
5. Calculate Interest
0. Logout
```

---

# 🛠️ Technologies Used

- Python 3
- Object-Oriented Programming

---

# 🚀 Future Improvements

Planned upgrades for future versions:
- GUI using CustomTkinter
- JSON/SQLite database
- Money transfer system
- Admin dashboard
- Password hashing
- Charts & analytics
- Online banking simulation

---

# 📚 Learning Outcomes

This project helps in understanding:
- Real-world OOP architecture
- Class relationships
- Method overriding
- Data hiding
- Modular programming

---

# 👨‍💻 Author

Developed by ***Yash Kr Singh***
