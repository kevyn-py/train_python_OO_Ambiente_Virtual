import requests
import json
#Trabalhando com o arquivo JSON
url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json' 

response = requests.get(url)
print(response)

#Verificação do resquest ao URL
if response.status_code == 200:
    dados_json = response.json() #puxar os dados nesse tipo de arquivo
    
    #Criando uma filtragem para deixar mais organizado
    dados_restaurantes = {}
    for item in dados_json:
        nome_do_restaurante = item['Company']

        if nome_do_restaurante not in dados_restaurantes:
            dados_restaurantes[nome_do_restaurante] = []

        dados_restaurantes[nome_do_restaurante].append({
            'item' : item['Item'],
            'price' : item['price'],
            'description' : item['description']
        })

else:
    print(f'O erro foi {response.status_code}')

# Todos os dados relacionado com a Company McDonald's
print(dados_restaurantes['McDonald’s'])

#Salvando dados em arquivos JSON individuais
for nome_do_restaurante, dados in dados_restaurantes.items():
    nome_do_arquivo = f'{nome_do_restaurante}.json'
    with open(nome_do_arquivo, 'w') as arquivo_restaurante:
        json.dump(dados,arquivo_restaurante,indent=4) 