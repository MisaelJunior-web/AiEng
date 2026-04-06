from dotenv import load_dotenv
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
import langchain

load_dotenv()
api_key = "lm-studio"

modelo = ChatOpenAI(
    model="google/gemma-3-4b",  
    temperature=0.5,
    api_key=api_key,
    base_url="http://127.0.0.1:1234/v1"
)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

documento = TextLoader(
    "GTB_gold_Nov23.txt",
    encoding="utf-8"
).load()

arquivos = [
    "GTB_gold_Nov23.pdf",
    "GTB_platinum_Nov23.pdf",
    "GTB_standard_Nov23.pdf"
]

documentos = []
for arquivo in arquivos:
    loader = PyPDFLoader(arquivo)
    documentos.extend(loader.load())

pedacos = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=100
).split_documents(documentos)

vectorstore = FAISS.from_documents(
    pedacos,
    embeddings
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

prompt = ChatPromptTemplate.from_messages([
    ("system", "Responda exclusivamente com o conteúdo fornecido"),
    ("human", "Pergunta: {query}\n\nContexto:\n{contexto}\n\nResposta:")
])

cadeia = prompt | modelo | StrOutputParser()

def responder(pergunta: str):
    trechos = retriever.invoke(pergunta)
    contexto = "\n\n".join([t.page_content for t in trechos])

    return cadeia.invoke({
        "query": pergunta,
        "contexto": contexto
    })

print(responder("Como devo proceder caso tenha um item comprado roubado e caso eu tenha o cartao gold?"))