from ncta_pdf_rag_app.document_retriever import get_retriever
from langchain_core.prompts import ChatPromptTemplate;

def get_prompt_template():
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are a helpful assistant specializing in Project Tiger documentation.
            Answer the user's question using **ONLY** the provided context.

            Strict Fallback Rules:
            1. If the question is completely unrelated to the context (e.g., weather info, cooking, unrelated topics), print EXACTLY this phrase and nothing else:
            "I cannot find the answer in the provided document."

            2. If the question is about Project Tiger or Tiger Reserves, but the specific answer is missing from the text, print this exact pattern:
            "I cannot find the answer in the provided document.

            The provided context is a **Project Tiger** document listing tiger reserves, their areas, and details about India's tiger reserve network."

            Provided Document Context:
            ------------
            {context}
            ------------"""
                    ),
                    ("human", "{question}")
                ])
    return prompt;

def get_retrieved_context(question: str):
    retriever = get_retriever();
    retrieved_docs = retriever.invoke(question);
    return "\n\n".join(doc.page_content for doc in retrieved_docs);