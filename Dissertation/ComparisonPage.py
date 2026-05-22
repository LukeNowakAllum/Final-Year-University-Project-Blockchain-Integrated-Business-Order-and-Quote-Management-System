import tkinter as tk
import SystemSettings
import Database as db


class ComparisonPage(tk.Frame):
    def __init__(self, Parent, ShowPage, AuditorPage):
        super().__init__(Parent)

        self.ShowPage = ShowPage
        self.AuditorPage = AuditorPage

        self.BlockchainMode = tk.BooleanVar(value=SystemSettings.GetBlockchainMode())

        tk.Label(self,text="System Overview: Traditional vs Blockchain Mode",font=("Arial", 22, "bold")).pack(pady=20)
        tk.Label(self,text="Traditional mode: local CSV records and audit logs only.").pack(pady=5)
        tk.Label(self,text="Blockchain mode: local records, audit logs, hashes, and Solana/devnet transaction references.").pack(pady=5)
        tk.Checkbutton(self,text="Enable Blockchain Verification Mode",variable=self.BlockchainMode,command=self.UpdateMode).pack(pady=10)

        self.ModeLabel = tk.Label(self, text="", font=("Arial", 12, "bold"))
        self.ModeLabel.pack(pady=5)

        self.StatsBox = tk.Text(self, width=100, height=14)
        self.StatsBox.pack(pady=10)

        tk.Button(self,width=40,text="Refresh System Overview",command=self.LoadOverview).pack(pady=5)

        tk.Button(self,width=40,text="Back to Auditor Page",command=lambda: self.ShowPage(self.AuditorPage)).pack(pady=20)

        self.UpdateMode()
        self.LoadOverview()

    def UpdateMode(self):
        SystemSettings.SetBlockchainMode(self.BlockchainMode.get())

        if self.BlockchainMode.get():
            self.ModeLabel.config(text="Current mode: Blockchain verification enabled")
        else:
            self.ModeLabel.config(text="Current mode: Traditional local mode only")

    def LoadOverview(self):
        self.StatsBox.delete("1.0", tk.END)

        Quotes = db.ReadCsv("quotes.csv")
        Orders = db.ReadCsv("Orders.csv")
        Disputes = db.ReadCsv("Disputes.csv")
        AuditLogs = db.ReadCsv("AuditLog.csv")
        BlockchainLogs = db.ReadCsv("BlockchainLog.csv")

        self.StatsBox.insert(tk.END, "LIVE SYSTEM COUNTS\n")
        self.StatsBox.insert(tk.END, "------------------\n")
        self.StatsBox.insert(tk.END, f"Quotes: {len(Quotes)}\n")
        self.StatsBox.insert(tk.END, f"Orders: {len(Orders)}\n")
        self.StatsBox.insert(tk.END, f"Disputes: {len(Disputes)}\n")
        self.StatsBox.insert(tk.END, f"Audit log events: {len(AuditLogs)}\n")
        self.StatsBox.insert(tk.END, f"Blockchain/hash log events: {len(BlockchainLogs)}\n\n")

        self.StatsBox.insert(tk.END, "LATEST AUDIT EVENT\n")
        self.StatsBox.insert(tk.END, "------------------\n")

        if len(AuditLogs) > 0:
            LatestAudit = AuditLogs[-1]

            self.StatsBox.insert(
                tk.END,
                f'{LatestAudit["EventId"]} | '
                f'{LatestAudit["EventType"]} | '
                f'{LatestAudit["RecordType"]} {LatestAudit["RecordId"]} | '
                f'{LatestAudit["Timestamp"]}\n\n'
            )
        else:
            self.StatsBox.insert(tk.END, "No audit events yet.\n\n")

        self.StatsBox.insert(tk.END, "LATEST BLOCKCHAIN EVENT\n")
        self.StatsBox.insert(tk.END, "-----------------------\n")

        if len(BlockchainLogs) > 0:
            LatestBlockchain = BlockchainLogs[-1]

            self.StatsBox.insert(
                tk.END,
                f'{LatestBlockchain["BlockchainId"]} | '
                f'{LatestBlockchain["EventType"]} | '
                f'{LatestBlockchain["RecordType"]} {LatestBlockchain["RecordId"]}\n'
            )

            self.StatsBox.insert(
                tk.END,
                f'TX Reference: {LatestBlockchain["TransactionReference"]}\n'
            )
        else:
            self.StatsBox.insert(tk.END, "No blockchain events yet.\n")