import tkinter as tk

class AuditorPage(tk.Frame):
    def __init__(self, parent, ShowPage, LoginPage):
        super().__init__(parent)

        self.ShowPage = ShowPage
        self.LoginPage = LoginPage

        self.AuditHistoryPage = None
        self.VerificationPage = None
        self.BlockchainPage = None
        self.ComparisonPage = None

        label = tk.Label(self, text="Auditor Page", font=("Arial", 30, "bold"))
        label.pack(pady=20)

        tk.Button(self,width=40,text="Audit History",command=lambda: ShowPage(self.AuditHistoryPage)).pack(pady=10)
        tk.Button(self,width=40,text="Verification",command=lambda: ShowPage(self.VerificationPage)).pack(pady=10)
        tk.Button(self,width=40,text="Blockchain Log",command=lambda: ShowPage(self.BlockchainPage)).pack(pady=10)
        tk.Button(self,width=40,text="System Overview",command=lambda: ShowPage(self.ComparisonPage)).pack(pady=10)
        tk.Button(self,text="Logout",command=lambda: ShowPage(self.LoginPage)).pack(pady=20)
