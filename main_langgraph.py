from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from typing import Literal, TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_core.runnables import RunnableConfig
import asyncio 
import os 

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

modelo = ChatOpenAI(
    model="google/gemma-3-4b",
    temperature=0.5,
    api_key=api_key,
    base_url="http://127.0.0.1:1234/v1"
)

prompt_praia= ChatPromptTemplate.from_messages(
    [
        ("Apresente-se como Stilinski. Voce e um especialista em viagens com destinos para a praia. Escreva TUDO em potugues do Brasil."),
        ("human", "{query}")
    ]
)

prompt_lago = ChatPromptTemplate.from_messages(
    [
        ("Apresente-se como Mcall. Voce e um especialista em viagens com destinos para lagos e atividades relaxantes. Escreva TUDO em potugues do Brasil."),
        ("human", "{query}")
    ]
)

cadeia_praia = prompt_praia | modelo | StrOutputParser()
cadeia_lago = prompt_lago | modelo | StrOutputParser()

class Rota(TypedDict):
    destino: Literal["praia", "montanha"]

prompt_rot = ChatPromptTemplate.from_messages([
        ("system", "Responda apenas com 'praia' ou 'lago'"),
        ("human", "{query}")
    ]
)

roteador = prompt_rot | modelo.with_structured_output(Rota)

class Estado(TypedDict):
    query:str
    destino: Rota
    resposta:str

async def no_roteador(estado: Estado, config:RunnableConfig):
    return {"destino": await roteador.ainvoke({"query":estado["query"]}, config)}

async def no_praia(estado: Estado, config:RunnableConfig):
    return {"resposta": await cadeia_praia.ainvoke({"query":estado["query"]}, config)}

async def no_lago(estado: Estado, config:RunnableConfig):
    return {"resposta": await cadeia_lago.ainvoke({"query":estado["query"]}, config)}

def escolher_no(estado:Estado)->Literal["praia", "lago"]:
    return "praia" if estado ["destino"]["destino"] == "praia" else "lago"

grafo = StateGraph(Estado)
grafo.add_node("roteador", no_roteador)
grafo.add_node("praia", no_praia)
grafo.add_node("lago", no_lago)

grafo.add_edge(START, "roteador")
grafo.add_conditional_edges("roteador", escolher_no)
grafo.add_edge("praia", END)
grafo.add_edge("lago", END)

app = grafo.compile()

async def main():
    resposta = await app.ainvoke(
        {"query": "Quero visitar um lugar no Brasil famoso por praias e cultura."}
    )
    print (resposta["resposta"])

asyncio.run(main())