import os
import json
from solana.rpc.api import Client
from solders.keypair import Keypair

BaseDir = os.path.dirname(os.path.abspath(__file__))
DataFolder = os.path.join(BaseDir, "Data")
KeypairPath = os.path.join(DataFolder, "DevnetKeypair.json")

DevnetUrl = "https://api.devnet.solana.com"
LamportsPerSol = 1_000_000_000


def CreateDevnetKeypair():
    if not os.path.exists(DataFolder):
        os.makedirs(DataFolder)

    if os.path.exists(KeypairPath):
        print("Devnet keypair already exists.")
        return LoadKeypair()

    KeypairObject = Keypair()
    SecretKeyList = list(bytes(KeypairObject))

    with open(KeypairPath, "w") as File:
        json.dump(SecretKeyList, File)

    print("New devnet keypair created.")
    return KeypairObject


def LoadKeypair():
    with open(KeypairPath, "r") as File:
        SecretKeyList = json.load(File)

    return Keypair.from_bytes(bytes(SecretKeyList))


def RequestDevnetSol(KeypairObject):
    ClientObject = Client(DevnetUrl)

    PublicKey = KeypairObject.pubkey()

    print("Wallet public key:")
    print(PublicKey)

    print("Requesting 1 devnet SOL...")

    try:
        Response = ClientObject.request_airdrop(PublicKey,LamportsPerSol)

        print("Airdrop response:")
        print(Response)

        return Response

    except Exception as Error:
        print("Airdrop failed.")
        print(Error)
        print("Use the Solana faucet manually with this public key:")
        print(PublicKey)

        return None


Wallet = CreateDevnetKeypair()
RequestDevnetSol(Wallet)