import tkinter as tk
import Database as db


class CustomerInfo(tk.Frame):
    def __init__(self, Parent, ShowPage, AdminPage):
        super().__init__(Parent)

        self.ShowPage = ShowPage
        self.AdminPage = AdminPage

        tk.Label(self,text="Customer Info",font=("Arial", 30, "bold")).pack(pady=20)

        self.CustomerListBox = tk.Listbox(self, width=100, height=12)
        self.CustomerListBox.pack(pady=10)

        self.ResultLabel = tk.Label(self, text="")
        self.ResultLabel.pack(pady=10)

        tk.Button(self,width=40,text="Refresh Customer Info",command=self.LoadCustomerInfo).pack(pady=5)

        tk.Button(self,width=40,text="Back to Admin Page",command=lambda: self.ShowPage(self.AdminPage)).pack(pady=20)

    def LoadCustomerInfo(self):
        self.CustomerListBox.delete(0, tk.END)

        Quotes = db.ReadCsv("quotes.csv")
        Orders = db.ReadCsv("Orders.csv")

        CustomerData = {}

        for Quote in Quotes:
            ClientId = Quote["ClientId"]

            if ClientId not in CustomerData:
                CustomerData[ClientId] = {
                    "Quotes": 0,"Orders": 0,"TotalValue": 0}

            CustomerData[ClientId]["Quotes"] += 1

        for Order in Orders:
            ClientId = Order["ClientId"]

            if ClientId not in CustomerData:
                CustomerData[ClientId] = {
                    "Quotes": 0,"Orders": 0,"TotalValue": 0}

            CustomerData[ClientId]["Orders"] += 1

            try:
                CustomerData[ClientId]["TotalValue"] += float(Order["Total"])
            except ValueError:
                pass

        if len(CustomerData) == 0:
            self.ResultLabel.config(text="No customer data found")
            return

        for ClientId, Data in CustomerData.items():
            DisplayText = (
                f'Client: {ClientId} | 'f'Quotes: {Data["Quotes"]} | '
                f'Orders: {Data["Orders"]} | 'f'Total Order Value: £{Data["TotalValue"]:.2f}'
            )

            self.CustomerListBox.insert(tk.END, DisplayText)

        self.ResultLabel.config(text="Customer information loaded")