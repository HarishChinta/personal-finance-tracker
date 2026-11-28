class Transaction:
    def __init__(self, amount, category, date):
        # Store the common transaction details
        self.amount= amount
        self.category= category
        self.date= date


    def __str__(self):
        return f"[{self.date}] {self.category}: ₹{self.amount:.2f}"
   # def __str__(self):
    #    return f"{self.amount} {self.category} {self.date}"
    

    def display(self):
        # Display transaction details
        print(f"amount- {self.amount}\n" 
              f"category- {self.category}\n" 
              f"date- {self.date}")


class Income(Transaction):
    #def __init__(self, amount, category, date):
        # Initialise an income transaction
    #    super().__init__(amount,category, date)

    def display(self):
        # Override the display method
        print(f"income- {self.amount}\n"
              f"category- {self.category}\n"
              f"date- {self.date}")
        


class Expense(Transaction):
    #def __init__(self, amount, category, date):
        # Initialise an expense transaction
    #    super().__init__(amount,category, date)
        

    def display(self):
        # Override the display method
        print(f"expense- {self.amount}\n"
              f"category- {self.category}\n"
              f"date- {self.date}")
        