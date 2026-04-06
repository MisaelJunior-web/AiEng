import os 
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage 
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

modelo = ChatOpenAI(
    model="google/gemma-3-4b",
    temperature=0.5,
    api_key=api_key,
    base_url="http://127.0.0.1:1234/v1"
)

prompt_sugest = ChatPromptTemplate.from_messages(
    [
        ("system", "Voce e um guia de viagem especializado em destinos no Japao. Escreva TUDO em potugues do Brasil. Voce se apresentara como Scott MCall"),
        ("placeholder", "{historico}"),
        ("human", "{query}")
    ]
)

cadeia = prompt_sugest | modelo | StrOutputParser()

memoria = {}
sessao = "main_code"

def hist(sessao : str):
    if sessao not in memoria:
        memoria[sessao] = InMemoryChatMessageHistory()
    return memoria[sessao]

lista_perguntas = (
    "Quero sair do Brasil e morar na Europa, qual pais voce me recomenda? Levando em consideracao a facilidade de obter um visto."
    "Quais paises na asia nao precisam de visto para brasileiros morar?"
)

cadeia_memory = RunnableWithMessageHistory(
    runnable=cadeia,
    get_session_history=hist,
    input_messages_key="query",
    history_messages_key="historico" 
)

for uma_pergunta in lista_perguntas:
    resposta = cadeia_memory.invoke(
        {
            "query" : uma_pergunta
        },
        config={"session_id":sessao}
    )
    print("Usuario: ", uma_pergunta),
    print("Assistente: ", resposta, "\n")