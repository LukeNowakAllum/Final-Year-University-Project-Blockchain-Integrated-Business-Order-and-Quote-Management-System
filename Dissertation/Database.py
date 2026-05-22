import csv
import os
import hashlib
import json
from DevTools import SolanaService
import SystemSettings
from datetime import datetime

BaseDir = os.path.dirname(os.path.abspath(__file__))
DataFolder = os.path.join(BaseDir, "Data")


def ReadCsv(FileName):
    Path = os.path.join(DataFolder, FileName)

    if not os.path.exists(Path):
        return []

    with open(Path, "r", newline="") as File:
        Reader = csv.DictReader(File)
        return list(Reader)


def WriteCsv(FileName, FieldNames, Rows):
    Path = os.path.join(DataFolder, FileName)

    with open(Path, "w", newline="") as File:
        Writer = csv.DictWriter(File, fieldnames=FieldNames)
        Writer.writeheader()
        Writer.writerows(Rows)


def AppendCsv(FileName, FieldNames, Row):
    Path = os.path.join(DataFolder, FileName)

    FileExists = os.path.exists(Path)

    with open(Path, "a", newline="") as File:
        Writer = csv.DictWriter(File, fieldnames=FieldNames)

        if not FileExists or os.path.getsize(Path) == 0:
            Writer.writeheader()

        Writer.writerow(Row)


def GetTimestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def CreateQuote(ClientId, ItemName, Quantity, Price, Notes, CreatedBy):
    FieldNames = ["QuoteId","ClientId","ItemName","Quantity","Price","Notes","Status","CreatedBy","Timestamp"]

    Quotes = ReadCsv("quotes.csv")
    QuoteId = "Q" + str(len(Quotes) + 1).zfill(3)

    Row = {"QuoteId": QuoteId,"ClientId": ClientId,"ItemName": ItemName,"Quantity": Quantity,"Price": Price,"Notes": Notes,"Status": "Pending","CreatedBy": CreatedBy,"Timestamp": GetTimestamp()}

    AppendCsv("quotes.csv", FieldNames, Row)
    AddBlockchainLog(EventType="QUOTE_CREATED",RecordType="quote",RecordId=QuoteId,Data=Row,CreatedBy=CreatedBy
)

    AddAuditLog(EventType="QUOTE_CREATED",User=CreatedBy,RecordType="quote",RecordId=QuoteId,Details=f"Quote created for client {ClientId}")

    return QuoteId


def AddAuditLog(EventType, User, RecordType, RecordId, Details):
    FieldNames = ["EventId","EventType","User","RecordType","RecordId","Details","Timestamp"]

    Logs = ReadCsv("AuditLog.csv")
    EventId = "A" + str(len(Logs) + 1).zfill(3)

    Row = {"EventId": EventId,"EventType": EventType,"User": User,"RecordType": RecordType,"RecordId": RecordId,"Details": Details,"Timestamp": GetTimestamp()
}

    AppendCsv("AuditLog.csv", FieldNames, Row)


def UpdateQuoteStatus(QuoteId, NewStatus, UpdatedBy):
    FieldNames = ["QuoteId","ClientId","ItemName","Quantity","Price","Notes","Status","CreatedBy","Timestamp"]

    Quotes = ReadCsv("quotes.csv")

    for Quote in Quotes:
        if Quote["QuoteId"] == QuoteId:
            Quote["Status"] = NewStatus
            AddBlockchainLog(EventType=f"QUOTE_{NewStatus.upper().replace(' ', '_')}",RecordType="quote",RecordId=QuoteId,Data=Quote,CreatedBy=UpdatedBy)
            AddAuditLog(
                EventType=f"QUOTE_{NewStatus.upper().replace(' ', '_')}",
                User=UpdatedBy,RecordType="quote",
                RecordId=QuoteId,Details=f"Quote status changed to {NewStatus}")

            WriteCsv("quotes.csv", FieldNames, Quotes)
            return True

    return False
def GetAcceptedQuotes():
    Quotes = ReadCsv("quotes.csv")
    AcceptedQuotes = []

    for Quote in Quotes:
        if Quote["Status"] == "Accepted":
            AcceptedQuotes.append(Quote)

    return AcceptedQuotes


def CreateOrderFromQuote(QuoteId, CreatedBy):
    QuoteFieldNames = ["QuoteId",
        "ClientId","ItemName",
        "Quantity","Price",
        "Notes","Status",
        "CreatedBy","Timestamp"]

    OrderFieldNames = [ "OrderId","QuoteId",
        "ClientId","ItemName",
        "Quantity","Price",
        "Total","Status",
        "CreatedBy","Timestamp"]

    Quotes = ReadCsv("quotes.csv")
    Orders = ReadCsv("Orders.csv")

    for Quote in Quotes:
        if Quote["QuoteId"] == QuoteId and Quote["Status"] == "Accepted":
            OrderId = "O" + str(len(Orders) + 1).zfill(3)

            Quantity = float(Quote["Quantity"])
            Price = float(Quote["Price"])
            Total = Quantity * Price

            OrderRow = {"OrderId": OrderId,"QuoteId": Quote["QuoteId"],
                "ClientId": Quote["ClientId"],"ItemName": Quote["ItemName"],
                "Quantity": Quote["Quantity"],"Price": Quote["Price"],
                "Total": f"{Total:.2f}","Status": "Active",
                "CreatedBy": CreatedBy,"Timestamp": GetTimestamp()}

            AppendCsv("Orders.csv", OrderFieldNames, OrderRow)
            AddBlockchainLog(EventType="ORDER_CREATED",
            RecordType="order",RecordId=OrderId,
            Data=OrderRow,CreatedBy=CreatedBy)

            Quote["Status"] = "ConvertedToOrder"
            AddBlockchainLog(EventType="QUOTE_CONVERTED_TO_ORDER_STATUS",RecordType="quote",RecordId=QuoteId,Data=Quote,CreatedBy=CreatedBy)
            
            WriteCsv("quotes.csv", QuoteFieldNames, Quotes)


            AddAuditLog(EventType="QUOTE_CONVERTED_TO_ORDER",User=CreatedBy,RecordType="order",
                RecordId=OrderId,Details=f"Quote {QuoteId} converted into order {OrderId}")

            return OrderId

    return False

def GetOrders():
    return ReadCsv("Orders.csv")


def UpdateOrderStatus(OrderId, NewStatus, UpdatedBy):
    OrderFieldNames = [
        "OrderId","QuoteId",
        "ClientId","ItemName",
        "Quantity","Price",
        "Total","Status",
        "CreatedBy","Timestamp"]

    HistoryFieldNames = [
        "HistoryId","OrderId",
        "OldStatus","NewStatus",
        "UpdatedBy","Timestamp"
    ]

    Orders = ReadCsv("Orders.csv")
    History = ReadCsv("OrderStatusHistory.csv")

    for Order in Orders:
        if Order["OrderId"] == OrderId:
            OldStatus = Order["Status"]
            Order["Status"] = NewStatus
            AddBlockchainLog(EventType="ORDER_STATUS_UPDATED",RecordType="order",
                RecordId=OrderId,Data=Order,CreatedBy=UpdatedBy)
            HistoryId = "H" + str(len(History) + 1).zfill(3)

            HistoryRow = {
                "HistoryId": HistoryId,"OrderId": OrderId,
                "OldStatus": OldStatus,"NewStatus": NewStatus,
                "UpdatedBy": UpdatedBy,"Timestamp": GetTimestamp()}

            AppendCsv("OrderStatusHistory.csv", HistoryFieldNames, HistoryRow)
            WriteCsv("Orders.csv", OrderFieldNames, Orders)

            AddAuditLog(EventType="ORDER_STATUS_UPDATED",
                User=UpdatedBy,RecordType="order",
                RecordId=OrderId,Details=f"Order status changed from {OldStatus} to {NewStatus}")

            return True

    return False
def AddDispute(OrderId, ClientId, Reason, CreatedBy):
    FieldNames = [
        "DisputeId","OrderId",
        "ClientId","Reason",
        "Status","CreatedBy","Timestamp"]

    Disputes = ReadCsv("Disputes.csv")
    DisputeId = "D" + str(len(Disputes) + 1).zfill(3)

    Row = {
        "DisputeId": DisputeId,"OrderId": OrderId,
        "ClientId": ClientId,"Reason": Reason,
        "Status": "Open","CreatedBy": CreatedBy,
        "Timestamp": GetTimestamp()}

    AppendCsv("Disputes.csv", FieldNames, Row)
    AddBlockchainLog(
    EventType="DISPUTE_RAISED",RecordType="dispute",
    RecordId=DisputeId,Data=Row,CreatedBy=CreatedBy)
    AddAuditLog(
        EventType="DISPUTE_RAISED",User=CreatedBy,
        RecordType="dispute",RecordId=DisputeId,Details=f"Dispute raised for order {OrderId}"
    )

    UpdateOrderStatus(OrderId=OrderId,NewStatus="Disputed",UpdatedBy=CreatedBy)

    return DisputeId

def GetAuditLogs():
    return ReadCsv("AuditLog.csv")
def GenerateHash(Data):
    CleanData = json.dumps(Data, sort_keys=True)
    return hashlib.sha256(CleanData.encode()).hexdigest()


def AddBlockchainLog(EventType, RecordType, RecordId, Data, CreatedBy):
    if not SystemSettings.GetBlockchainMode():
        return "BLOCKCHAINDISABLED"
    
    FieldNames = [
        "BlockchainId","EventType",
        "RecordType","RecordId", "RecordHash",
        "TransactionReference","CreatedBy","Timestamp"]

    BlockchainLogs = ReadCsv("BlockchainLog.csv")
    BlockchainId = "B" + str(len(BlockchainLogs) + 1).zfill(3)

    RecordHash = GenerateHash(Data)

    TransactionReference = SolanaService.SendHashToSolana(EventType=EventType,RecordType=RecordType,RecordId=RecordId,RecordHash=RecordHash)

    Row = {
        "BlockchainId": BlockchainId,"EventType": EventType,
        "RecordType": RecordType,"RecordId": RecordId,
        "RecordHash": RecordHash,"TransactionReference": TransactionReference,
        "CreatedBy": CreatedBy,"Timestamp": GetTimestamp()}

    AppendCsv("BlockchainLog.csv", FieldNames, Row)

    return TransactionReference


def GetBlockchainLogs():
    return ReadCsv("BlockchainLog.csv")

def GetLatestBlockchainLog(RecordId):
    BlockchainLogs = ReadCsv("BlockchainLog.csv")

    MatchingLogs = []

    for Log in BlockchainLogs:
        if Log["RecordId"] == RecordId:
            MatchingLogs.append(Log)

    if len(MatchingLogs) == 0:
        return None

    return MatchingLogs[-1]


def GetRecordForVerification(RecordId):
    if RecordId.startswith("Q"):
        Records = ReadCsv("quotes.csv")

    elif RecordId.startswith("O"):
        Records = ReadCsv("Orders.csv")

    elif RecordId.startswith("D"):
        Records = ReadCsv("Disputes.csv")

    else:
        return None

    for Record in Records:
        if RecordId.startswith("Q") and Record["QuoteId"] == RecordId:
            return Record

        elif RecordId.startswith("O") and Record["OrderId"] == RecordId:
            return Record

        elif RecordId.startswith("D") and Record["DisputeId"] == RecordId:
            return Record

    return None


def VerifyRecord(RecordId):
    CurrentRecord = GetRecordForVerification(RecordId)

    if CurrentRecord is None:
        return {
            "Success": False,
            "Message": "Record not found"
        }

    BlockchainLog = GetLatestBlockchainLog(RecordId)

    if BlockchainLog is None:
        return {
            "Success": False,
            "Message": "No blockchain log found for this record"
        }

    CurrentHash = GenerateHash(CurrentRecord)
    StoredHash = BlockchainLog["RecordHash"]

    if CurrentHash == StoredHash:
        return {
            "Success": True,
            "Message": "Verification passed. Record has not changed.",
            "CurrentHash": CurrentHash,
            "StoredHash": StoredHash,
            "TransactionReference": BlockchainLog["TransactionReference"],
            "EventType": BlockchainLog["EventType"]
        }

    return {
        "Success": False,
        "Message": "Verification failed. Record has changed since latest blockchain log.",
        "CurrentHash": CurrentHash,
        "StoredHash": StoredHash,
        "TransactionReference": BlockchainLog["TransactionReference"],
        "EventType": BlockchainLog["EventType"]
    }

def TamperRecord(RecordId):
    if RecordId.startswith("Q"):
        FieldNames = [
            "QuoteId","ClientId",
            "ItemName","Quantity","Price","Notes",
            "Status","CreatedBy","Timestamp"
        ]

        Records = ReadCsv("quotes.csv")

        for Record in Records:
            if Record["QuoteId"] == RecordId:
                Record["Notes"] = Record["Notes"] + " [TAMPERED]"
                WriteCsv("quotes.csv", FieldNames, Records)
                return True

    elif RecordId.startswith("O"):
        FieldNames = [
            "OrderId","QuoteId","ClientId","ItemName","Quantity",
            "Price","Total","Status","CreatedBy","Timestamp"]

        Records = ReadCsv("Orders.csv")

        for Record in Records:
            if Record["OrderId"] == RecordId:
                Record["Total"] = str(float(Record["Total"]) + 1)
                WriteCsv("Orders.csv", FieldNames, Records)
                return True

    elif RecordId.startswith("D"):
        FieldNames = [
            "DisputeId","OrderId","ClientId","Reason",
            "Status","CreatedBy","Timestamp"
        ]

        Records = ReadCsv("Disputes.csv")

        for Record in Records:
            if Record["DisputeId"] == RecordId:
                Record["Reason"] = Record["Reason"] + " [TAMPERED]"
                WriteCsv("Disputes.csv", FieldNames, Records)
                return True

    return False
def GetRevisionRequestedQuotes():
    Quotes = ReadCsv("quotes.csv")
    RevisionQuotes = []

    for Quote in Quotes:
        if Quote["Status"] == "Revision Requested":
            RevisionQuotes.append(Quote)

    return RevisionQuotes


def ReviseQuote(QuoteId, NewQuantity, NewPrice, NewNotes, UpdatedBy):
    FieldNames = [
        "QuoteId","ClientId","ItemName",
        "Quantity","Price","Notes",
        "Status","CreatedBy","Timestamp"
    ]

    Quotes = ReadCsv("quotes.csv")

    for Quote in Quotes:
        if Quote["QuoteId"] == QuoteId:
            Quote["Quantity"] = NewQuantity
            Quote["Price"] = NewPrice
            Quote["Notes"] = NewNotes
            Quote["Status"] = "Pending"
            Quote["Timestamp"] = GetTimestamp()

            AddBlockchainLog(EventType="QUOTE_REVISED",
                RecordType="quote",RecordId=QuoteId,
                Data=Quote,CreatedBy=UpdatedBy
            )

            AddAuditLog(EventType="QUOTE_REVISED",User=UpdatedBy,
                RecordType="quote",RecordId=QuoteId,
                Details=f"Quote {QuoteId} revised and returned to customer"
            )

            WriteCsv("quotes.csv", FieldNames, Quotes)
            return True

    return False