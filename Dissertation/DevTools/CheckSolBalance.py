import json
import os
from solana.rpc.api import Client
from solders.keypair import Keypair

BaseDir = os.path.dirname(os.path.abspath(__file__))
KeypairPath = os.path.join(BaseDir, "Data", "DevnetKeypair.json")

DevnetUrl = "https://api.devnet.solana.com"
LamportsPerSol = 1_000_000_000

with open(KeypairPath, "r") as File:
    SecretKeyList = json.load(File)

Wallet = Keypair.from_bytes(bytes(SecretKeyList))

ClientObject = Client(DevnetUrl)

BalanceResponse = ClientObject.get_balance(Wallet.pubkey())

BalanceLamports = BalanceResponse.value
BalanceSol = BalanceLamports / LamportsPerSol

print("Wallet:")
print(Wallet.pubkey())

print("Balance:")
print(BalanceSol, "SOL")