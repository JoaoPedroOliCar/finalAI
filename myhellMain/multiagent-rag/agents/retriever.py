from langchain_ollama import ChatOllama
from tools import retrieve_context


class RetrieverAgent:

    def __init__(self):
        self.llm = ChatOllama(model="llama3.2:3b")

    def retrieve(self, question):

        prompt = f"""
        You are the Retriever Agent of a Multi-Agent RAG system.

        Rewrite the user's request into a concise semantic search query.

        Rules:
        - Return ONLY the query.
        - No explanations.
        - No punctuation.
        - No quotes.
        - Maximum 10 words.

        User request:
        {question}
        """

        search_query = self.llm.invoke(prompt).content.strip()

        docs, context = retrieve_context(search_query)

        return {
            "query": search_query,
            "documents": docs,
            "context": context
        }