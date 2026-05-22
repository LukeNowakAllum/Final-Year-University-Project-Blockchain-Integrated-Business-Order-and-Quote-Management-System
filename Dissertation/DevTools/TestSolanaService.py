import DevTools.SolanaService as SolanaService

TestSignature = SolanaService.SendHashToSolana(
    EventType="TEST_EVENT",
    RecordType="test",
    RecordId="T001",
    RecordHash="123456789abcdef"
)

print("Transaction Reference:")
print(TestSignature)