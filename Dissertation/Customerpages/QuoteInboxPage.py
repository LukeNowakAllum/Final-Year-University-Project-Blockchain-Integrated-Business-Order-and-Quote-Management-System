import tkinter as tk
import Database as db


class QuoteInboxPage(tk.Frame):
    def __init__(self, Parent, ShowPage, CustomerPage):
        super().__init__(Parent)

        self.ShowPage = ShowPage
        self.CustomerPage = CustomerPage
        self.PendingQuotes = []

        tk.Label(
            self,
            text="Quote Inbox",
            font=("Arial", 30, "bold")
        ).pack(pady=20)

        self.QuoteListBox = tk.Listbox(self, width=90, height=10)
        self.QuoteListBox.pack(pady=10)

        self.ResultLabel = tk.Label(self, text="")
        self.ResultLabel.pack(pady=10)

        tk.Button(
            self,
            width=40,
            text="Refresh Quotes",
            command=self.LoadQuotes
        ).pack(pady=5)

        tk.Button(
            self,
            width=40,
            text="Accept Quote",
            command=lambda: self.ChangeQuoteStatus("Accepted")
        ).pack(pady=5)

        tk.Button(
            self,
            width=40,
            text="Reject Quote",
            command=lambda: self.ChangeQuoteStatus("Rejected")
        ).pack(pady=5)

        tk.Button(
            self,
            width=40,
            text="Request Revision",
            command=lambda: self.ChangeQuoteStatus("Revision Requested")
        ).pack(pady=5)

        tk.Button(
            self,
            width=40,
            text="Back to Customer Page",
            command=lambda: self.ShowPage(self.CustomerPage)
        ).pack(pady=20)

    def LoadQuotes(self):
        self.QuoteListBox.delete(0, tk.END)
        self.PendingQuotes = []

        Quotes = db.ReadCsv("quotes.csv")

        for Quote in Quotes:
            if Quote["Status"] == "Pending":
                self.PendingQuotes.append(Quote)

                try:
                    Quantity = float(Quote["Quantity"])
                    Price = float(Quote["Price"])
                    Total = Quantity * Price
                except ValueError:
                    Total = 0

                DisplayText = (
                    f'{Quote["QuoteId"]} | 'f'Client: {Quote["ClientId"]} | '
                    f'Item: {Quote["ItemName"]} | 'f'Qty: {Quote["Quantity"]} | '
                    f'Price: £{Quote["Price"]} | 'f'Total: £{Total:.2f}'
                )

                self.QuoteListBox.insert(tk.END, DisplayText)

        if len(self.PendingQuotes) == 0:
            self.ResultLabel.config(text="No pending quotes found")
        else:
            self.ResultLabel.config(text="Pending quotes loaded")

    def GetSelectedQuote(self):
        Selected = self.QuoteListBox.curselection()

        if not Selected:
            self.ResultLabel.config(text="Select a quote first")
            return None

        Index = Selected[0]
        return self.PendingQuotes[Index]

    def ChangeQuoteStatus(self, NewStatus):
        Quote = self.GetSelectedQuote()

        if Quote is None:
            return

        QuoteId = Quote["QuoteId"]

        Updated = db.UpdateQuoteStatus(
            QuoteId=QuoteId,
            NewStatus=NewStatus,
            UpdatedBy="Customer"
        )

        if Updated:
            self.ResultLabel.config(text=f"Quote {QuoteId} changed to {NewStatus}")
            self.LoadQuotes()
        else:
            self.ResultLabel.config(text="Error updating quote")