import tkinter as tk
import Database as db


class VerificationPage(tk.Frame):
    def __init__(self, Parent, ShowPage, AuditorPage):
        super().__init__(Parent)

        self.ShowPage = ShowPage
        self.AuditorPage = AuditorPage

        tk.Label(self,text="Record Verification",font=("Arial", 30, "bold")).pack(pady=20)

        tk.Label(self,text="Enter Record ID such as Q001, O001, or D001").pack(pady=5)

        self.RecordIdEntry = tk.Entry(self, width=40)
        self.RecordIdEntry.pack(pady=5)

        self.ResultLabel = tk.Label(self, text="", font=("Arial", 12, "bold"))
        self.ResultLabel.pack(pady=10)

        self.DetailBox = tk.Text(self, width=100, height=10)
        self.DetailBox.pack(pady=10)

        tk.Button(self,width=40,text="Verify Record",command=self.VerifyRecord).pack(pady=5)
        tk.Button(self,width=40,text="Tamper Record",command=self.TamperRecord).pack(pady=5)
        tk.Button(self,width=40,text="Back to Auditor Page",command=lambda: self.ShowPage(self.AuditorPage)).pack(pady=20)

    def VerifyRecord(self):
        RecordId = self.RecordIdEntry.get()

        self.DetailBox.delete("1.0", tk.END)

        if RecordId == "":
            self.ResultLabel.config(text="Enter a record ID")
            return

        Result = db.VerifyRecord(RecordId)

        self.ResultLabel.config(text=Result["Message"])

        self.DetailBox.insert(tk.END, f'Record ID: {RecordId}\n')
        self.DetailBox.insert(tk.END, f'Success: {Result["Success"]}\n')

        if "EventType" in Result:
            self.DetailBox.insert(tk.END, f'Latest Event: {Result["EventType"]}\n')

        if "TransactionReference" in Result:
            self.DetailBox.insert(tk.END, f'Transaction Reference: {Result["TransactionReference"]}\n')

        if "StoredHash" in Result:
            self.DetailBox.insert(tk.END, f'Stored Hash:\n{Result["StoredHash"]}\n\n')

        if "CurrentHash" in Result:
            self.DetailBox.insert(tk.END, f'Current Hash:\n{Result["CurrentHash"]}\n')

    def TamperRecord(self):
        RecordId = self.RecordIdEntry.get()

        self.DetailBox.delete("1.0", tk.END)

        if RecordId == "":
            self.ResultLabel.config(text="Enter a record ID before tampering")
            return

        Tampered = db.TamperRecord(RecordId)

        if Tampered:
            self.ResultLabel.config(text=f"Record {RecordId} tampered locally")
            self.DetailBox.insert(tk.END, f"Record {RecordId} was changed locally without blockchain logging.\n")
            self.DetailBox.insert(tk.END, "Run verification again to show the hash mismatch.\n")
        else:
            self.ResultLabel.config(text="Record not found")