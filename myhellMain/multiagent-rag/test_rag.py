from rag import RAG

rag = RAG()

rag.build("docs/test.pdf")

results = rag.search("What does the document say about Python?")

for i, doc in enumerate(results):
    print("=" * 60)
    print(f"Result {i+1}")
    print(doc.page_content)