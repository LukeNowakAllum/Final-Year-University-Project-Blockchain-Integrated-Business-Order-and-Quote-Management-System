import os
import json
import uuid

try:
    from solana.rpc.api import Client
    from solders.keypair import Keypair
    from solders.pubkey import Pubkey
    from solders.instruction import Instruction
    from solders.message import MessageV0
    from solders.transaction import VersionedTransaction

    SolanaAvailable = True
except ImportError:
    SolanaAvailable = False


BaseDir = os.path.dirname(os.path.abspath(__file__))
DataFolder = os.path.join(BaseDir, "Data")
KeypairPath = os.path.join(DataFolder, "DevnetKeypair.json")

DevnetUrl = "https://api.devnet.solana.com"
MemoProgramId = "MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr"


def LoadKeypair():
    if not os.path.exists(KeypairPath):
        return None

    with open(KeypairPath, "r") as File:
        SecretKey = json.load(File)

    return Keypair.from_bytes(bytes(SecretKey))


def CreateSimulatedReference():
    return "SIM_TX_" + str(uuid.uuid4())[:8]


def SendHashToSolana(EventType, RecordType, RecordId, RecordHash):
    if not SolanaAvailable:
        return CreateSimulatedReference()

    KeypairObject = LoadKeypair()

    if KeypairObject is None:
        return CreateSimulatedReference()

    try:
        ClientObject = Client(DevnetUrl)

        MemoText = f"{EventType}|{RecordType}|{RecordId}|{RecordHash}"

        MemoInstruction = Instruction(
            program_id=Pubkey.from_string(MemoProgramId),
            accounts=[],
            data=MemoText.encode("utf-8")
        )

        LatestBlockhash = ClientObject.get_latest_blockhash().value.blockhash

        Message = MessageV0.try_compile(
            payer=KeypairObject.pubkey(),instructions=[MemoInstruction],
            address_lookup_table_accounts=[],recent_blockhash=LatestBlockhash
        )

        Transaction = VersionedTransaction(Message, [KeypairObject])

        Response = ClientObject.send_transaction(Transaction)

        return str(Response.value)

    except Exception as Error:
        print("Solana error:", Error)
        return CreateSimulatedReference()