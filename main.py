from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os 

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

dias = 9
criancas = 2
atividade = "praia"

prompt_model = PromptTemplate(
    template="""
    Crie um roteiro de viagens de {dias} dias,
    para uma família com {criancas} crianças,
    que gostam de {atividade}
    """
)

prompt = prompt_model.format(
    dias=dias,
    criancas=criancas,
    atividade=atividade
)

print("Prompt: ", prompt)

modelo = ChatOpenAI(
    model="google/gemma-3-4b",
    temperature=0.6,
    api_key=api_key,
    base_url="http://127.0.0.1:1234/v1"
)

resposta = modelo.invoke(prompt)
print(resposta.content)