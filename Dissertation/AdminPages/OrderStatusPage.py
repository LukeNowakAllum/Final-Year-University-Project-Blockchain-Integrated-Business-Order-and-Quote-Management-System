import tkinter as tk
import Database as db


class OrderStatusPage(tk.Frame):
    def __init__(self, Parent, ShowPage, AdminPage):
        super().__init__(Parent)

        self.ShowPage = ShowPage
        self.AdminPage = AdminPage
        self.Orders = []

        tk.Label(self,text="Order Status Page",font=("Arial", 30, "bold")).pack(pady=20)

        self.OrderListBox = tk.Listbox(self, width=90, height=10)
        self.OrderListBox.pack(pady=10)

        tk.Label(self, text="New Order Status").pack(pady=5)

        self.SelectedStatus = tk.StringVar(value="Processing")

        self.StatusMenu = tk.OptionMenu(
            self,self.SelectedStatus,
            "Active","Processing",
            "Delayed","Completed",
            "Cancelled","Disputed"
        )
        self.StatusMenu.pack(pady=5)

        self.ResultLabel = tk.Label(self, text="")
        self.ResultLabel.pack(pady=10)

        tk.Button(self,width=40,text="Refresh Orders",command=self.LoadOrders).pack(pady=5)

        tk.Button(self,width=40,text="Update Order Status",command=self.UpdateSelectedOrder).pack(pady=5)

        tk.Button(self,width=40,text="Back to Admin Page",command=lambda: self.ShowPage(self.AdminPage)).pack(pady=20)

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
                f'Total: £{Order["Total"]} | 'f'Status: {Order["Status"]}'
            )

            self.OrderListBox.insert(tk.END, DisplayText)

        self.ResultLabel.config(text="Orders loaded")

    def GetSelectedOrder(self):
        Selected = self.OrderListBox.curselection()

        if not Selected:
            self.ResultLabel.config(text="Select an order first")
            return None

        Index = Selected[0]
        return self.Orders[Index]

    def UpdateSelectedOrder(self):
        Order = self.GetSelectedOrder()

        if Order is None:
            return

        OrderId = Order["OrderId"]
        NewStatus = self.SelectedStatus.get()

        Updated = db.UpdateOrderStatus(OrderId=OrderId,NewStatus=NewStatus,UpdatedBy="Admin")

        if Updated:
            self.ResultLabel.config(text=f"Order {OrderId} updated to {NewStatus}")
            self.LoadOrders()
        else:
            self.ResultLabel.config(text="Error updating order")