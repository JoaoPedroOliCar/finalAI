from rag import RAG

rag = RAG()


def load_pdf(pdf_path):
    rag.build(pdf_path)


def retrieve_context(question):
    docs = rag.search(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    return docs, context