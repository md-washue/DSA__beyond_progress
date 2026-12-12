
class Payment:
    def process_payment(self, amount):
        pass


class CreditCardPayment(Payment):
    def process_payment(self, amount):
        print("Processing credit card payment...")
        print(f"Payment of RM{amount} successful!")


class PayPalPayment(Payment):
    def process_payment(self, amount):
        print("Processing PayPal payment...")
        print(f"Payment of RM{amount} successful!")


class BankTransferPayment(Payment):
    def process_payment(self, amount):
        print("Processing bank transfer...")
        print(f"Payment of RM{amount} successful!")


def checkout(payment_method, amount):
    payment_method.process_payment(amount)


credit_card = CreditCardPayment()
paypal = PayPalPayment()
bank = BankTransferPayment()


checkout(credit_card, 100)
checkout(paypal, 200)
checkout(bank, 300)
