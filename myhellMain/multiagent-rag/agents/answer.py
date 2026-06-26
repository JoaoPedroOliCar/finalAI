from langchain_ollama import ChatOllama


class AnswerAgent:
    def __init__(self):
        self.llm = ChatOllama(model="llama3.2:3b")

    def answer(self, question, context):
        prompt = f"""
    You are an AI assistant answering questions about a document.

    Use ONLY the information below.

    If the answer is present, summarize it naturally.

    If the information is incomplete, say so.

    DOCUMENT:

    {context}

    QUESTION:

    {question}

    ANSWER:
    """

        response = self.llm.invoke(prompt)
        return response.content