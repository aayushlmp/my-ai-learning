from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda

from ncta_pdf_rag_app.utils import get_open_router_model
from ncta_pdf_rag_app.document_augumentation import get_prompt_template, get_retrieved_context


def format_docs(docs):
    """Helper to join retrieved LangChain Document objects into a single string."""
    if isinstance(docs, list):
        return "\n\n".join(
            doc.page_content if hasattr(doc, "page_content") else str(doc)
            for doc in docs
        )
    return str(docs)


def build_rag_chain():
    """Builds a fully dynamic LCEL RAG Chain."""
    llm = get_open_router_model()
    prompt = get_prompt_template()
    parser = StrOutputParser()

    # Dynamic RunnableLambda wraps your retrieval function cleanly within the LCEL execution flow
    retriever_runnable = RunnableLambda(get_retrieved_context) | RunnableLambda(format_docs)

    rag_chain = (
        RunnableParallel({
            "context": retriever_runnable,
            "question": RunnablePassthrough()
        })
        | prompt
        | llm
        | parser
    )
    return rag_chain


def initialize_chat_session(question: str):
    """Executes the dynamic RAG pipeline for a given user question."""
    rag_chain = build_rag_chain()
    return rag_chain.invoke(question)