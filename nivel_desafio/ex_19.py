import time
time.sleep(2)  # Espera 2 segundos antes de começar, para resolver o problema de permissão do site

import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime

print("SCRAPER METRÓPOLES - Salvando em CSV")

url = "https://www.metropoles.com/"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

try:
    print("Acessando o site")
    resposta = requests.get(url, headers=headers)
    
    if resposta.status_code == 200:
        soup = BeautifulSoup(resposta.text, 'html.parser')
        
        titulos = []
        links = soup.find_all('a')
        
        for link in links:
            texto = link.text.strip()
            if len(texto) > 30:
                titulos.append(texto)
        
        print(f"\nEncontrados {len(titulos)} títulos\n")
        for i, titulo in enumerate(titulos[:10], 1):
            print(f"{i}. {titulo}")
        
        with open('metropoles.txt', 'w', encoding='utf-8') as f:
            for titulo in titulos:
                f.write(titulo + '\n')

        with open('metropoles.csv', 'w', newline='', encoding='utf-8') as f:
            escritor = csv.writer(f)
            escritor.writerow(['Número', 'Título', 'Data'])
            
            for i, titulo in enumerate(titulos, 1):
                escritor.writerow([i, titulo, datetime.now().strftime('%d/%m/%Y')])
        
        print(f"\nArquivos salvos:")
        
except Exception as erro:
    print(f"Erro: {erro}")

print("\nPrograma finalizado.")