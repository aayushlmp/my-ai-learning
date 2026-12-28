from langchain_core.documents import Document
from langchain_community.document_loaders import PyMuPDFLoader;

def get_pdf_documents(path: str = "assets/data/NTCA_Booklet_19Dec-compressed.pdf") -> list[Document]:
    pdf_loader = PyMuPDFLoader(path)
    return pdf_loader.load()