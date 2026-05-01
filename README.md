# 🛒 Retail Purchase Management System (OOP & SOLID)

## 📌 Overview

This project is a retail purchase management system built using **Object-Oriented Programming (OOP)** principles and designed according to **SOLID principles**.

The system demonstrates how to build a clean, maintainable, and extensible architecture for handling products, discounts, and notifications.

---

## 🎯 Objectives

* Apply OOP concepts in a real-world scenario
* Implement key SOLID principles:

  * **SRP (Single Responsibility Principle)**
  * **OCP (Open/Closed Principle)**
  * **DIP (Dependency Inversion Principle)**
* Build a flexible system that can be easily extended

---

## ⚙️ Features

* Add products to cart with quantity
* Calculate total price
* Apply different types of discounts
* Send notifications after checkout
* Easily extend the system without modifying existing code

---

## 🧱 System Design

### ✅ Single Responsibility Principle (SRP)

Each class has one clear responsibility:

* `Product` → handles product data
* `Cart` → manages shopping logic
* `Discount` → handles discount logic
* `NotificationService` → handles notifications

---

### ✅ Open/Closed Principle (OCP)

The system is open for extension but closed for modification.

You can add new discount types without changing existing code:

```python
class SeasonalDiscount(Discount):
    def apply(self, total):
        return total * 0.8
```

---

### ✅ Dependency Inversion Principle (DIP)

The system depends on abstractions, not concrete implementations.

Example:

* You can switch between Email or SMS notifications without modifying the Cart:

```python
notifier = EmailNotification()
# or
notifier = SMSNotification()
```

---

## 🛠️ Technologies Used

* Python
* Object-Oriented Programming (OOP)
* SOLID Design Principles

---

## 📂 Project Structure

```
├── main.py
├── product.py
├── cart.py
├── discount.py
├── notification.py
└── README.md
```

---

## 🚀 Example Usage

```python
p1 = Product("Laptop", 1000)
p2 = Product("Mouse", 50)

discount = PercentageDiscount(10)
notifier = EmailNotification()

cart = Cart(discount, notifier)
cart.add_product(p1, 1)
cart.add_product(p2, 2)

cart.checkout()
```



## 💼 Business Value

* Flexible discount system for marketing strategies
* Easy integration with different notification channels
* Scalable design for real-world retail systems
* Reduces code complexity and improves maintainability

---

## 🔮 Future Improvements

* Add GUI (Tkinter / Web App)
* Integrate database
* Add user authentication
* Support more complex discount rules

---

## 👨‍💻 Author

Your Name Here

---

⭐ If you like this project, consider giving it a star!
