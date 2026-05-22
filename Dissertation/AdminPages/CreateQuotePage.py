import tkinter as tk
import Database as db


class CreateQuotePage(tk.Frame):
    def __init__(self, parent, ShowPage, AdminPage):
        super().__init__(parent)

        self.ShowPage = ShowPage
        self.AdminPage = AdminPage
        

        tk.Label(self, text="Create a quote", font=("Arial", 30, "bold")).pack(pady=20)
        tk.Label(self, text="ClientID").pack()
        self.ClientIdEntry = tk.Entry(self, width=40)
        self.ClientIdEntry.pack(pady=5)
        
        tk.Label(self, text="ItemName").pack()
        self.ItemNameEntry = tk.Entry(self, width=40)
        self.ItemNameEntry.pack(pady=5)

        tk.Label(self, text="Quantity").pack()
        self.QuantityEntry = tk.Entry(self, width=40)
        self.QuantityEntry.pack(pady=5)

        tk.Label(self, text="Price").pack()
        self.PriceEntry = tk.Entry(self, width=40)
        self.PriceEntry.pack(pady=5)

        tk.Label(self, text="Notes").pack()
        self.NotesEntry = tk.Entry(self, width=40)
        self.NotesEntry.pack(pady=5)

        self.ResultLabel = tk.Label(self, text="")
        self.ResultLabel.pack(pady=10)  
        
        tk.Button(self,width=40,text="Save Quote",command=self.save_quote).pack(pady=10)
        tk.Button(self,width=40,text="Back to Admin Page",command=lambda: self.ShowPage(self.AdminPage)).pack(pady=10)

        

    def save_quote(self):

        ClientId = self.ClientIdEntry.get()
        ItemName = self.ItemNameEntry.get()
        quantity = self.QuantityEntry.get()
        price = self.PriceEntry.get()
        notes = self.NotesEntry.get()

        if ClientId == "" or ItemName == "" or quantity == "" or price == "":
            self.ResultLabel.config(text="Error: fields missing")
            return

        try:
            QuantityValue = float(quantity)
            PriceValue = float(price)

            if QuantityValue <= 0 or PriceValue < 0:
                self.ResultLabel.config(text="Quantity must be positive and price cannot be negative")
                return

        except ValueError:
            self.ResultLabel.config(text="Quantity and price must be numbers")
            return
        
        QuoteId = db.CreateQuote(ClientId=ClientId,ItemName=ItemName,Quantity=quantity,Price=price,Notes=notes,CreatedBy="Admin")

        self.ResultLabel.config(text=f"Quote saved: {QuoteId}")

        self.ClientIdEntry.delete(0, tk.END)
        self.ItemNameEntry.delete(0, tk.END)
        self.QuantityEntry.delete(0, tk.END)
        self.PriceEntry.delete(0, tk.END)
        self.NotesEntry.delete(0, tk.END)