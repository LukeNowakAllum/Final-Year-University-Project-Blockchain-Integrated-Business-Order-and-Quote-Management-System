import tkinter as tk

class CustomerPage(tk.Frame):
    def __init__(self, parent, ShowPage, LoginPage):
        super().__init__(parent)

        self.ShowPage = ShowPage
        self.LoginPage = LoginPage

        self.QuoteInboxPage = None
        self.OrderHistoryPage = None
        self.DisputePage = None
        self.PersonalInfoPage = None

        label = tk.Label(self, text="Customer Page", font=("Arial", 30, "bold"))
        label.pack(pady=20)

        tk.Button(self,width=40,text="Personal Info",command=lambda: ShowPage(self.PersonalInfoPage)).pack(pady=10)

        tk.Button(self,width=40,text="Quote Inbox",command=lambda: ShowPage(self.QuoteInboxPage)).pack(pady=10)

        tk.Button(self,width=40,text="Order History",command=lambda: ShowPage(self.OrderHistoryPage)).pack(pady=10)

        tk.Button(self,width=40,text="Raise Dispute",command=lambda: ShowPage(self.DisputePage)).pack(pady=10)

        tk.Button(self,text="Logout",command=lambda: ShowPage(LoginPage)).pack(pady=20)
