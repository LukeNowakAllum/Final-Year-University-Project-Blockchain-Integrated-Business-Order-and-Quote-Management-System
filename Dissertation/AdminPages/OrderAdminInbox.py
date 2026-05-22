import tkinter as tk
import Database as db


class OrderAdminInbox(tk.Frame):
    def __init__(self, Parent, ShowPage, AdminPage):
        super().__init__(Parent)

        self.ShowPage = ShowPage
        self.AdminPage = AdminPage
        self.AcceptedQuotes = []

        tk.Label(self, text="Order Admin Inbox", font=("Arial", 30, "bold")).pack(pady=20)

        self.QuoteListBox = tk.Listbox(self, width=100, height=10)
        self.QuoteListBox.pack(pady=10)

        self.ResultLabel = tk.Label(self, text="")
        self.ResultLabel.pack(pady=10)

        tk.Button(self,width=40,text="Refresh Accepted Quotes",command=self.LoadAcceptedQuotes).pack(pady=5)

        tk.Button(self,width=40,text="Convert To Order",command=self.ConvertSelectedQuote).pack(pady=5)

        tk.Label(self, text="Revision Controls", font=("Arial", 12, "bold")).pack(pady=10)

        tk.Button(self,width=40,text="Refresh Revision Requests",command=self.LoadRevisionRequests).pack(pady=5)

        tk.Label(self, text="New Quantity").pack()
        self.NewQuantityEntry = tk.Entry(self, width=40)
        self.NewQuantityEntry.pack(pady=5)

        tk.Label(self, text="New Price").pack()
        self.NewPriceEntry = tk.Entry(self, width=40)
        self.NewPriceEntry.pack(pady=5)

        tk.Label(self, text="Revision Notes").pack()
        self.RevisionNotesEntry = tk.Entry(self, width=40)
        self.RevisionNotesEntry.pack(pady=5)

        tk.Button(self,width=40,text="Submit Revision", command=self.SubmitRevision).pack(pady=5)

        tk.Button(self,width=40,text="Back to Admin Page",command=lambda: self.ShowPage(self.AdminPage)).pack(pady=20)

    def LoadAcceptedQuotes(self):
        self.QuoteListBox.delete(0, tk.END)
        self.AcceptedQuotes = db.GetAcceptedQuotes()

        if len(self.AcceptedQuotes) == 0:
            self.ResultLabel.config(text="No accepted quotes found")
            return

        for Quote in self.AcceptedQuotes:
            try:
                Quantity = float(Quote["Quantity"])
                Price = float(Quote["Price"])
                Total = Quantity * Price
            except ValueError:
                Total = 0

            DisplayText = (
                f'{Quote["QuoteId"]} | '
                f'Client: {Quote["ClientId"]} | '
                f'Item: {Quote["ItemName"]} | '
                f'Qty: {Quote["Quantity"]} | '
                f'Price: £{Quote["Price"]} | '
                f'Total: £{Total:.2f}'
            )

            self.QuoteListBox.insert(tk.END, DisplayText)

        self.ResultLabel.config(text="Accepted quotes loaded")

    def LoadRevisionRequests(self):
        self.QuoteListBox.delete(0, tk.END)
        self.AcceptedQuotes = db.GetRevisionRequestedQuotes()

        if len(self.AcceptedQuotes) == 0:
            self.ResultLabel.config(text="No revision requests found")
            return

        for Quote in self.AcceptedQuotes:
            DisplayText = (
                f'{Quote["QuoteId"]} | '
                f'Client: {Quote["ClientId"]} | '
                f'Item: {Quote["ItemName"]} | '
                f'Qty: {Quote["Quantity"]} | '
                f'Price: £{Quote["Price"]} | '
                f'Status: {Quote["Status"]}'
            )

            self.QuoteListBox.insert(tk.END, DisplayText)

        self.ResultLabel.config(text="Revision requests loaded")

    def GetSelectedQuote(self):
        Selected = self.QuoteListBox.curselection()

        if not Selected:
            self.ResultLabel.config(text="Select a quote first")
            return None

        Index = Selected[0]
        return self.AcceptedQuotes[Index]

    def ConvertSelectedQuote(self):
        Quote = self.GetSelectedQuote()

        if Quote is None:
            return

        QuoteId = Quote["QuoteId"]

        OrderId = db.CreateOrderFromQuote(
            QuoteId=QuoteId,
            CreatedBy="Admin"
        )

        if OrderId:
            self.ResultLabel.config(text=f"Order created: {OrderId}")
            self.LoadAcceptedQuotes()
        else:
            self.ResultLabel.config(text="Error converting quote")

    def SubmitRevision(self):
        Quote = self.GetSelectedQuote()

        if Quote is None:
            return

        NewQuantity = self.NewQuantityEntry.get()
        NewPrice = self.NewPriceEntry.get()
        NewNotes = self.RevisionNotesEntry.get()

        if NewQuantity == "" or NewPrice == "":
            self.ResultLabel.config(text="Enter new quantity and price")
            return

        try:
            QuantityValue = float(NewQuantity)
            PriceValue = float(NewPrice)

            if QuantityValue <= 0 or PriceValue < 0:
                self.ResultLabel.config(text="Quantity must be positive and price cannot be negative")
                return

        except ValueError:
            self.ResultLabel.config(text="Quantity and price must be numbers")
            return

        Updated = db.ReviseQuote(
            QuoteId=Quote["QuoteId"],
            NewQuantity=NewQuantity,
            NewPrice=NewPrice,
            NewNotes=NewNotes,
            UpdatedBy="Admin"
        )

        if Updated:
            self.ResultLabel.config(text=f'Quote {Quote["QuoteId"]} revised and returned to customer')

            self.NewQuantityEntry.delete(0, tk.END)
            self.NewPriceEntry.delete(0, tk.END)
            self.RevisionNotesEntry.delete(0, tk.END)

            self.LoadRevisionRequests()

        else:
            self.ResultLabel.config(text="Error revising quote")