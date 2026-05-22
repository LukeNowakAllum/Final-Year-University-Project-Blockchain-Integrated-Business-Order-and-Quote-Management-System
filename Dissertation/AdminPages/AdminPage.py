import tkinter as tk

class AdminPage(tk.Frame):
    def __init__(self, parent, Showpage, LoginPage):
        super().__init__(parent)

        self.ShowPage = Showpage
        self.LoginPage = LoginPage

        self.CreateQuotePage = None
        self.CustomerInfoPage = None
        self.OrderAdminInboxPage = None
        self.OrderStatusPage = None
        self.StockManagementPage = None


        label = tk.Label(self, text="Admin Page", font=("Arial", 30, "bold"))
        label.pack(pady=20)


        tk.Button(self,width=40,text="Create Quote",command=lambda: Showpage(self.CreateQuotePage)).pack(pady=10)
        tk.Button(self,width=40,text="Customer Info",command=lambda: Showpage(self.CustomerInfoPage)).pack(pady=10)
        tk.Button(self,width=40,text="Order Admin Inbox",command=lambda: Showpage(self.OrderAdminInboxPage)).pack(pady=10)
        tk.Button(self,width=40,text="Update Order Status",command=lambda: Showpage(self.OrderStatusPage)).pack(pady=10)
        tk.Button(self,width=40,text="Stock Management (stock summary)",command=lambda: Showpage(self.StockManagementPage)).pack(pady=10)
        tk.Button(self,text="Logout",command=lambda: Showpage(self.LoginPage)).pack(pady=20)
