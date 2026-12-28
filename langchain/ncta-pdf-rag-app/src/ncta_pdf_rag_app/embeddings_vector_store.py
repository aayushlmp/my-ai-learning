

from ncta_pdf_rag_app.document_splitter import get_document_chunks;
from ncta_pdf_rag_app.utils import get_openai_embeddings_model
from langchain_community.vectorstores import FAISS;

def get_vector_store():
    chunks = get_document_chunks();
    embeddings = get_openai_embeddings_model();
    vector_store = FAISS.from_documents(chunks, embeddings);
    return vector_store;
