import tkinter as tk
import Database as db


class OrderHistoryPage(tk.Frame):
    def __init__(self, Parent, ShowPage, CustomerPage):
        super().__init__(Parent)

        self.ShowPage = ShowPage
        self.CustomerPage = CustomerPage

        tk.Label(self,text="Order History",font=("Arial", 30, "bold")).pack(pady=20)

        self.OrderListBox = tk.Listbox(self, width=90, height=10)
        self.OrderListBox.pack(pady=10)

        self.ResultLabel = tk.Label(self, text="")
        self.ResultLabel.pack(pady=10)

        tk.Button(self,width=40,text="Refresh Orders",command=self.LoadOrders).pack(pady=5)

        tk.Button(self,width=40,text="Back to Customer Page",command=lambda: self.ShowPage(self.CustomerPage)).pack(pady=20)

    def LoadOrders(self):
        self.OrderListBox.delete(0, tk.END)

        Orders = db.GetOrders()

        if len(Orders) == 0:
            self.ResultLabel.config(text="No orders found")
            return

        for Order in Orders:
            DisplayText = (
                f'{Order["OrderId"]} | '
                f'Quote: {Order["QuoteId"]} | 'f'Client: {Order["ClientId"]} | '
                f'Item: {Order["ItemName"]} | 'f'Qty: {Order["Quantity"]} | '
                f'Total: £{Order["Total"]} | 'f'Status: {Order["Status"]}')
            self.OrderListBox.insert(tk.END, DisplayText)

        self.ResultLabel.config(text="Orders loaded")