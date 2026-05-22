import tkinter as tk
import Database as db


class StockManagement(tk.Frame):
    def __init__(self, Parent, ShowPage, AdminPage):
        super().__init__(Parent)

        self.ShowPage = ShowPage
        self.AdminPage = AdminPage

        tk.Label(self,text="Item / Stock Summary",font=("Arial", 30, "bold")).pack(pady=20)

        tk.Label(self,text="Prototype summary based on quoted and ordered items.").pack(pady=5)

        self.StockListBox = tk.Listbox(self, width=100, height=12)
        self.StockListBox.pack(pady=10)

        self.ResultLabel = tk.Label(self, text="")
        self.ResultLabel.pack(pady=10)

        tk.Button(self,width=40,text="Refresh Item Summary",command=self.LoadStockSummary).pack(pady=5)

        tk.Button(self, width=40,text="Back to Admin Page",command=lambda: self.ShowPage(self.AdminPage)).pack(pady=20)

    def LoadStockSummary(self):
        self.StockListBox.delete(0, tk.END)

        Orders = db.ReadCsv("Orders.csv")
        ItemData = {}

        for Order in Orders:
            ItemName = Order["ItemName"]

            if ItemName not in ItemData:
                ItemData[ItemName] = {"Quantity": 0,"TotalValue": 0}

            try:
                ItemData[ItemName]["Quantity"] += float(Order["Quantity"])
                ItemData[ItemName]["TotalValue"] += float(Order["Total"])
            except ValueError:
                pass

        if len(ItemData) == 0:
            self.ResultLabel.config(text="No ordered items found")
            return

        for ItemName, Data in ItemData.items():
            DisplayText = (
                f'Item: {ItemName} | '
                f'Total Quantity Ordered: {Data["Quantity"]} | '
                f'Total Value: £{Data["TotalValue"]:.2f}'
            )

            self.StockListBox.insert(tk.END, DisplayText)

        self.ResultLabel.config(text="Item summary loaded")