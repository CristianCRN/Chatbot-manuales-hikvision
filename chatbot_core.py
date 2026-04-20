# chatbot_core.py
import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

DIRECTORIO_VECTORSTORE = "data/vectorstore"
MODELO = "gpt-3.5-turbo"
NUM_CHUNKS = 6

prompt_template = """You are a technical assistant specialized in Hikvision security equipment.
Answer the user's question using the context below. The context is in English but answer in Spanish.
If the context contains relevant information, use it to answer even if it's not a perfect match.
Only say "No encontré esa información en los manuales disponibles." if the context is completely unrelated.
Answer concisely and avoid long and unnecessary texts.

Context:
{context}

Question: {question}

Answer in Spanish:"""

def crear_chatbot():
    api_key = os.getenv("OPENAI_API_KEY")
    
    embeddings = OpenAIEmbeddings(api_key=api_key)
    vectorstore = Chroma(
        persist_directory=DIRECTORIO_VECTORSTORE,
        embedding_function=embeddings
    )
    retriever = vectorstore.as_retriever(search_kwargs={"k": NUM_CHUNKS})
    llm = ChatOpenAI(
        model=MODELO,
        api_key=api_key,
        temperature=0,
        max_tokens=250
    )

    def formatear_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    chain = (
        {
            "context": retriever | formatear_docs,
            "question": RunnablePassthrough()
        }
        | PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question"]
        )
        | llm
        | StrOutputParser()
    )
    
    return chain, retriever