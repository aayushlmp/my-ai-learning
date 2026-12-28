
from langchain_openai import OpenAIEmbeddings
from ncta_pdf_rag_app.document_splitter import get_document_chunks;
import os
from dotenv import load_dotenv
load_dotenv()

embeddings = OpenAIEmbeddings(
    model="openai/text-embedding-3-small",  # Specify the OpenRouter model path
    openai_api_base="https://openrouter.ai/api/v1",
    openai_api_key=os.environ.get("OPENROUTER_API_KEY")
)
def get_document_embeddings():
    chunks = get_document_chunks();
    chunk_texts = [str(doc.page_content).strip() for doc in chunks if doc.page_content]
    return embeddings.embed_documents(chunk_texts);
