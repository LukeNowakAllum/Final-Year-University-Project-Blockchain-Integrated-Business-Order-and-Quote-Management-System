BlockchainModeEnabled = True


def SetBlockchainMode(NewValue):
    global BlockchainModeEnabled
    BlockchainModeEnabled = NewValue


def GetBlockchainMode():
    return BlockchainModeEnabled