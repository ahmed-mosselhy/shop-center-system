from abc import ABC, abstractmethod

# =========================
# Product (SRP)
# =========================
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


# =========================
# Discount Strategy (OCP)
# =========================
class Discount(ABC):
    @abstractmethod
    def apply(self, total):
        pass


class NoDiscount(Discount):
    def apply(self, total):
        return total


class PercentageDiscount(Discount):
    def __init__(self, percent):
        self.percent = percent

    def apply(self, total):
        return total * (1 - self.percent / 100)


class FixedDiscount(Discount):
    def __init__(self, amount):
        self.amount = amount

    def apply(self, total):
        return max(0, total - self.amount)


# =========================
# Notification (DIP)
# =========================
class NotificationService(ABC):
    @abstractmethod
    def send(self, message):
        pass


class EmailNotification(NotificationService):
    def send(self, message):
        print(f"[EMAIL] {message}")


class SMSNotification(NotificationService):
    def send(self, message):
        print(f"[SMS] {message}")


# =========================
# Cart (SRP + DI)
# =========================
class Cart:
    def __init__(self, discount: Discount, notifier: NotificationService):
        self.items = []
        self.discount = discount
        self.notifier = notifier

    def add_product(self, product: Product, quantity):
        self.items.append((product, quantity))

    def calculate_total(self):
        total = sum(p.price * q for p, q in self.items)
        return self.discount.apply(total)

    def checkout(self):
        total = self.calculate_total()
        self.notifier.send(f"Order placed successfully. Total = {total}")
        return total


# =========================
# Usage
# =========================
if __name__ == "__main__":
    # Products
    p1 = Product("Laptop", 1000)
    p2 = Product("Mouse", 50)

    # Choose discount (OCP)
    discount = PercentageDiscount(10)

    # Choose notification (DIP)
    notifier = EmailNotification()

    # Cart
    cart = Cart(discount, notifier)
    cart.add_product(p1, 1)
    cart.add_product(p2, 2)

    total = cart.checkout()
    print("Final Total:", total)