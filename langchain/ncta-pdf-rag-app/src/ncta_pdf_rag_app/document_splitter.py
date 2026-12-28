from langchain_text_splitters import RecursiveCharacterTextSplitter;
from ncta_pdf_rag_app.document_loader import get_pdf_documents

def get_document_chunks():
    spitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
        separators=["\n\n", "\n", " ", ""]  # Smart split priority order)
    )
    documents = get_pdf_documents()
    return spitter.split_documents(documents);