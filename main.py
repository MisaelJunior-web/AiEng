from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from pydantic import  Field, BaseModel
from dotenv import load_dotenv
import os 

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

class Destino(BaseModel):
    cidade:str = Field("A cidade recomendada para visitar")
    motivo:str = Field("Motivo do porque seria interessante visitar essas cidades")

class Restaurantes(BaseModel):
    cidade:str = Field("A cidade recomendada para visitar")
    culinaria:str = Field("Comidas tipicas da cidade cultural da cidade")
    restaurante:str = Field("O restaurante que serve comidas tradicionais da cidade")


parseador_destino = JsonOutputParser(pydantic_object=Destino)
parseador_restaurantes = JsonOutputParser(pydantic_object=Restaurantes)


prompt_model_destiny = PromptTemplate(
    template="""
    Sugira uma cidade dado o meu interesse por {interesse}.
    {formato_de_saida}
    """,
    input_variables=["interesse"],
    partial_variables={"formato_de_saida": parseador_destino.get_format_instructions()}
)

prompt_model_restaurant = PromptTemplate(
    template="""
    Sugira restaurantes tipicos da cidade: {cidade}.
    {formato_de_saida}
    """,
    partial_variables={"formato_de_saida": parseador_restaurantes.get_format_instructions()}
)

prompt_culture = PromptTemplate(
    template="Sugira atividades e locais culturais em {cidade}"
)

modelo = ChatOpenAI(
    model="google/gemma-3-4b",
    temperature=0.8,
    api_key=api_key,
    base_url="http://127.0.0.1:1234/v1"
)

cadeia_1 = prompt_model_destiny | modelo | parseador_destino
cadeia_2 = prompt_model_restaurant | modelo | parseador_restaurantes
cadeia_3 = prompt_culture | modelo | StrOutputParser()

cadeia=(cadeia_1 | cadeia_2 | cadeia_3)

resposta = cadeia.invoke(
    {   
        "interesse" : "animes"
    }
)
print(resposta)