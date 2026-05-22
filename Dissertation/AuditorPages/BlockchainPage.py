import tkinter as tk
import Database as db


class BlockchainPage(tk.Frame):
    def __init__(self, Parent, ShowPage, AuditorPage):
        super().__init__(Parent)

        self.ShowPage = ShowPage
        self.AuditorPage = AuditorPage

        tk.Label(self,text="Solana Blockchain Log",font=("Arial", 30, "bold")).pack(pady=20)

        self.BlockchainListBox = tk.Listbox(self, width=140, height=15)
        self.BlockchainListBox.pack(pady=10)

        self.ResultLabel = tk.Label(self, text="")
        self.ResultLabel.pack(pady=10)

        tk.Button(self,width=40,text="Refresh Blockchain Logs",command=self.LoadBlockchainLogs).pack(pady=5)

        tk.Button(self,width=40,text="Back to Auditor Page",command=lambda: self.ShowPage(self.AuditorPage)).pack(pady=20)

    def LoadBlockchainLogs(self):
        self.BlockchainListBox.delete(0, tk.END)

        BlockchainLogs = db.GetBlockchainLogs()

        if len(BlockchainLogs) == 0:
            self.ResultLabel.config(text="No blockchain logs found")
            return




    def LoadBlockchainLogs(self):
        self.BlockchainListBox.delete(0, tk.END)

        BlockchainLogs = db.GetBlockchainLogs()

        if len(BlockchainLogs) == 0:
            self.ResultLabel.config(text="No blockchain logs found")
            return

        for Log in BlockchainLogs:
            TransactionReference = Log["TransactionReference"]

            if TransactionReference.startswith("SIM_TX"):
                ExplorerText = "Simulated reference"
            else:
                ExplorerText = f'https://explorer.solana.com/tx/{TransactionReference}?cluster=devnet'

            DisplayText = (
                f'{Log["BlockchainId"]} | '
                f'{Log["EventType"]} | '
                f'Type: {Log["RecordType"]} | '
                f'Record: {Log["RecordId"]} | '
                f'Hash: {Log["RecordHash"][:20]}... | '
                f'TX: {TransactionReference} | '
                f'{ExplorerText}'
            )

            self.BlockchainListBox.insert(tk.END, DisplayText)
        self.ResultLabel.config(text="Blockchain logs loaded")