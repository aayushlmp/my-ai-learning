from ncta_pdf_rag_app.embeddings_vector_store import get_vector_store;

def get_retriever():
    vectore_strore = get_vector_store();
    retriever = vectore_strore.as_retriever(search_type="similarity", search_kwargs={"k": 5});
    return retriever;