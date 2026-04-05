#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        """Initialize a cash register with optional discount."""
        self._discount = None
        self.discount = discount  # Use the property setter for validation
        self.total = 0
        self.items = []
        self.previous_transactions = []
    
    @property
    def discount(self):
        """Get the discount percentage."""
        return self._discount
    
    @discount.setter
    def discount(self, value):
        """Set and validate the discount percentage."""
        if not isinstance(value, int):
            print("Not valid discount")
            return
        if value < 0 or value > 100:
            print("Not valid discount")
            return
        self._discount = value
    
    def add_item(self, item, price, quantity=1):
        """Add items to the register and track the transaction."""
        # Add the item to items list (repeated by quantity)
        for _ in range(quantity):
            self.items.append(item)
        
        # Update total
        transaction_total = price * quantity
        self.total += transaction_total
        
        # Track the transaction
        transaction = {
            "item": item,
            "price": price,
            "quantity": quantity
        }
        self.previous_transactions.append(transaction)
    
    def apply_discount(self):
        """Apply the discount to the total and print the result."""
        if self.discount == 0 or len(self.previous_transactions) == 0:
            print("There is no discount to apply.")
            return
        
        # Calculate discounted total
        discount_amount = self.total * (self.discount / 100)
        self.total -= discount_amount
        
        # Print success message with formatted total
        print(f"After the discount, the total comes to ${self.total:.0f}.")
    
    def void_last_transaction(self):
        """Remove the last transaction from the register."""
        if len(self.previous_transactions) == 0:
            return
        
        # Get the last transaction
        last_transaction = self.previous_transactions.pop()
        
        # Remove items from the items list
        for _ in range(last_transaction["quantity"]):
            if last_transaction["item"] in self.items:
                self.items.remove(last_transaction["item"])
        
        # Subtract the transaction amount from total
        self.total -= last_transaction["price"] * last_transaction["quantity"]
