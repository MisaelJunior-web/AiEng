from openai import OpenAI

client_gemma = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio"
)

def receptor(linha): 
    resposta_do_llm = client_gemma.chat.completions.create(
        model="google/gemma-3-1b",
        messages=[
            {"role":"system", 
            "content": """Você é um especialista em banco de dados, analise de dados e JSON.
            Voce receberá uma linha de texto que é um resumo de um aplicativo em um marketplace online.
            Eu quero que você analise esse resumo, e me retonre um JSON com as seguintes chaves:
            -'usuario': o nome do usuário que fez o resumo
            -'role_iriginal': o resumo no idioma original que você recebeu
            - 'resenha_pt': o resumo traduzido para o português, IMPORTANTE! Deve estar sempre na língua portuguesa!
            -'Avaliação': uma avaliação se esse resumo foi 'Poisitivo', 'Negativo' oui 'Neutro' (apenas uma dessas opções
            )
            Exemplo de entrada:
            '83465734653567$ Pedro Silva$This is a positive review for tha app',
            Exemplo de saída:
            {
                "usuario": "Pedro Silva",
                "resenha_original": "This is a positive review for the app",
                "resenha_pt": "Esta é uma resenha positiva para o aplicativo",
                "avaliacao": "Positiva"

            }
            Exemplo de entrada:
            '8135135777$ Scott Mcall$Je n'aime pas cette application',
            Exemplo de saída:
            {
                "usuario": "Scott Mcall",
                "resenha_original": "Je n'aime pas cette application",
                "resenha_pt": "Eu não gosto dessa aplicação",
                "avaliacao": "Negativa"
            Regra importante: você deve retornar apenas o JSON, sem nenhum outro texto além do JSON.
            """},

            {"role":"user", 
            "content": f"Resenha: {linha}"}    
            ],
            temperature=0.0
    )

    resposta = resposta_do_llm.choices[0].message.content.replace("```json","").replace("```", "")
    print(resposta)
    return resposta