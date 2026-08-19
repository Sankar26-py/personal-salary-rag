from app.services.rag_service import SalaryRAG


rag = SalaryRAG()

question = "What was my April 2026 salary?"

result = rag.ask(question)

print("\nQUESTION:")
print(result["question"])

print("\nANSWER:")
print(result["answer"])

print("\nSOURCES:")

for source in result["sources"]:
    print("\n----------------")
    print(source)