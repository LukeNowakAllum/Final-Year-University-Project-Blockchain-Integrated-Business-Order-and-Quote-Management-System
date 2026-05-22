import tkinter as tk

class PersonalInfoPage(tk.Frame):
    def __init__(self, Parent, ShowPage, CustomerPage):
        super().__init__(Parent)

        self.ShowPage = ShowPage
        self.CustomerPage = CustomerPage

        tk.Label(self,text="Personal Info",font=("Arial", 30, "bold")).pack(pady=20)

        tk.Label(self,text="Customer personal information  stored locally/off-chain.").pack(pady=10)

        tk.Button(self,width=40,text="Back to Customer Page",command=lambda: self.ShowPage(self.CustomerPage)).pack(pady=20)