from tools import load_pdf
from agents.planner import PlannerAgent
from agents.retriever import RetrieverAgent
from agents.answer import AnswerAgent

load_pdf("docs/test.pdf")

planner = PlannerAgent()
retriever = RetrieverAgent()
answerer = AnswerAgent()

print("Multi-Agent RAG Assistant")
print("Type 'exit' to quit.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        break

    plan = planner.plan(question)

    if plan["action"] == "retrieve_then_answer":

        retrieval = retriever.retrieve(plan["question"])

        print(f"\nRetriever search query: {retrieval['query']}")

        pages = sorted({
            doc.metadata.get("page", -1) + 1
            for doc in retrieval["documents"]
            if "page" in doc.metadata
        })

        if pages:
            print(f"Pages retrieved: {pages}")

        answer = answerer.answer(
            plan["question"],
            retrieval["context"]
        )

    else:
        answer = answerer.llm.invoke(plan["question"]).content

    print("\nAssistant:")
    print(answer)
    print()