import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
print(f"API key cargada: {'OK' if api_key else 'ERROR - revisa tu .env'}")

carpeta_manuales = "Manuales"
documentos = []

for archivo in os.listdir(carpeta_manuales):
    if archivo.endswith(".pdf"):
        ruta = os.path.join(carpeta_manuales, archivo)
        print(f"Cargando: {archivo}")   
        loader = PyPDFLoader(ruta)
        docs = loader.load()
        documentos.extend(docs)

print(f"\nTotal páginas cargadas: {len(documentos)}")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documentos)
print(f"Total chunks generados: {len(chunks)}")

print("\nCreando embeddings y guardando en ChromaDB...")
print("Esto puede tomar unos minutos dependiendo del tamaño de los manuales...")

embeddings = OpenAIEmbeddings(api_key=api_key)

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="data/vectorstore"
)

print(f"\nListo. {len(chunks)} chunks indexados y guardados en data/vectorstore/")