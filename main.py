#Crinado um Endpoint utilizando FastAPi e Uvicorn
from fastapi import FastAPI, Query
import requests

app = FastAPI()

#criando a nomeclatura( Uma rota ) da Api
@app.get('/api/hello')

#Função para retornar um dado para essa Api
def hello_word():
    '''
    Endpoint que exibe um mensagem

    '''
    return {'Hello': 'World'}


@app.get('/api/restaurantes/')
def get_restaurantes(restaurante: str = Query(None)):
    '''
    Endpoint para ver os cardápios dos restaurantes

    '''
    url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json' 
    response = requests.get(url)

    #Verificação do resquest ao URL
    if response.status_code == 200:
        dados_json = response.json() #puxar os dados nesse tipo de arquivo
        if restaurante is None:
             return {'Dados': dados_json}
        
        #Criando uma filtragem para deixar mais organizado
        dados_restaurante = []
        for item in dados_json:
            if item['Company'] == restaurante:
                dados_restaurante.append({
                    'item' : item['Item'],
                    'price' : item['price'],
                    'description' : item['description']
                })

        return {'Restaurante': restaurante,'Cardapio': dados_restaurante}
    
    else:
        return {'Erro': f'{response.status_code} - {response.text}'}