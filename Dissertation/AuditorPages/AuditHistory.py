import tkinter as tk
import Database as db


class AuditHistory(tk.Frame):
    def __init__(self, Parent, ShowPage, AuditorPage):
        super().__init__(Parent)

        self.ShowPage = ShowPage
        self.AuditorPage = AuditorPage

        tk.Label(self,text="Audit History",font=("Arial", 30, "bold")).pack(pady=20)

        self.AuditListBox = tk.Listbox(self, width=120, height=15)
        self.AuditListBox.pack(pady=10)

        self.ResultLabel = tk.Label(self, text="")
        self.ResultLabel.pack(pady=10)

        tk.Button(self,width=40,text="Refresh Audit Logs",command=self.LoadAuditLogs).pack(pady=5)

        tk.Button(self,width=40,text="Back to Auditor Page",command=lambda: self.ShowPage(self.AuditorPage)).pack(pady=20)

    def LoadAuditLogs(self):
        self.AuditListBox.delete(0, tk.END)

        AuditLogs = db.GetAuditLogs()

        if len(AuditLogs) == 0:
            self.ResultLabel.config(text="No audit logs found")
            return

        for Log in AuditLogs:
            DisplayText = (
                f'{Log["EventId"]} | 'f'{Log["EventType"]} | 'f'User: {Log["User"]} | '
                f'Type: {Log["RecordType"]} | 'f'Record: {Log["RecordId"]} | '
                f'{Log["Details"]} | 'f'{Log["Timestamp"]}'
            )

            self.AuditListBox.insert(tk.END, DisplayText)

        self.ResultLabel.config(text="Audit logs loaded")