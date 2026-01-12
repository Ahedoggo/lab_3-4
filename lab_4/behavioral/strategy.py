class PaymentStrategy:
    def pay(self, amount):
        pass

class CreditCardPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Оплата {amount} руб. кредитной картой"

class PayPalPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Оплата {amount} руб. через PayPal"

class CryptoPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Оплата {amount} руб. криптовалютой"

class ShoppingCart:
    def __init__(self):
        self.total = 0
        self.strategy = None
    
    def set_payment_strategy(self, strategy):
        self.strategy = strategy
    
    def add_item(self, price):
        self.total += price
    
    def checkout(self):
        if self.strategy:
            return self.strategy.pay(self.total)
        return "Не выбран способ оплаты"