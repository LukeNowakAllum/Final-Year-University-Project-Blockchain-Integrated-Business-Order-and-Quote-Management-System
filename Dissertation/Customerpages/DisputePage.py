import tkinter as tk
import Database as db


class DisputePage(tk.Frame):
    def __init__(self, Parent, ShowPage, CustomerPage):
        super().__init__(Parent)

        self.ShowPage = ShowPage
        self.CustomerPage = CustomerPage
        self.Orders = []

        tk.Label(self,text="Raise Dispute",font=("Arial", 30, "bold")).pack(pady=20)

        self.OrderListBox = tk.Listbox(self, width=100, height=10)
        self.OrderListBox.pack(pady=10)

        tk.Label(self, text="Dispute Reason").pack(pady=5)

        self.ReasonEntry = tk.Entry(self, width=60)
        self.ReasonEntry.pack(pady=5)

        self.ResultLabel = tk.Label(self, text="")
        self.ResultLabel.pack(pady=10)

        tk.Button(self,width=40,text="Refresh Orders",command=self.LoadOrders).pack(pady=5)

        tk.Button(self,width=40,text="Submit Dispute",command=self.SubmitDispute).pack(pady=5)

        tk.Button(self,width=40,text="Back to Customer Page",command=lambda: self.ShowPage(self.CustomerPage)).pack(pady=20)

    def LoadOrders(self):
        self.OrderListBox.delete(0, tk.END)
        self.Orders = db.GetOrders()

        if len(self.Orders) == 0:
            self.ResultLabel.config(text="No orders found")
            return

        for Order in self.Orders:
            DisplayText = (
                f'{Order["OrderId"]} | 'f'Quote: {Order["QuoteId"]} | '
                f'Client: {Order["ClientId"]} | 'f'Item: {Order["ItemName"]} | '
                f'Total: £{Order["Total"]} | 'f'Status: {Order["Status"]}')

            self.OrderListBox.insert(tk.END, DisplayText)

        self.ResultLabel.config(text="Orders loaded")

    def GetSelectedOrder(self):
        Selected = self.OrderListBox.curselection()

        if not Selected:
            self.ResultLabel.config(text="Select an order first")
            return None

        Index = Selected[0]
        return self.Orders[Index]

    def SubmitDispute(self):
        Order = self.GetSelectedOrder()

        if Order is None:
            return

        Reason = self.ReasonEntry.get()

        if Reason == "":
            self.ResultLabel.config(text="Enter a dispute reason")
            return

        DisputeId = db.AddDispute(OrderId=Order["OrderId"],ClientId=Order["ClientId"],Reason=Reason,CreatedBy="Customer")

        self.ResultLabel.config(text=f"Dispute submitted: {DisputeId}")

        self.ReasonEntry.delete(0, tk.END)
        self.LoadOrders()