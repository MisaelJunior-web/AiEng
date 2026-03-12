import json
from llm import receptor

res_list = []

with open("desafio.txt" , "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        res_list.append(linha.strip())

lista_json = []

for res in res_list:
    resenha_json =receptor(res)
    resenha_dict = json.loads(resenha_json)
    lista_json.append(resenha_dict)

def analise(lista_dic):
    contador_positivas = 0
    contador_negativas = 0
    contador_neutras = 0
    lista_de_dicionarios_str = []
    for dicionario in lista_dic:
        if dicionario['avaliacao'] == 'Positiva':
            contador_positivas += 1
        elif dicionario['avaliacao'] == 'Negativa':
            contador_negativas += 1
        else:
            contador_neutras += 1

        lista_de_dicionarios_str.append(str(dicionario))

    textos = "#####".join(lista_de_dicionarios_str)
    return contador_positivas, contador_negativas, contador_neutras, textos

pos, neg, neut, text = analise(lista_json)
print(f"Positivas: {pos}")
print(f"Negativas: {neg}")
print(f"Neutras: {neut}")
print(text)