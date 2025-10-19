#principios del web scraping con python
#Version 1.0
#importacion de librerias
import os
import requests
from bs4 import BeautifulSoup
from lxml import html
import scrapy
import twisted

#variable URL donde hago el trabajo de scraping
url = "https://stackoverflow.com/questions"

#uso de agente para proteger la identidad del bot
encabezado = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
}
#asi evitamos que el servidor nos bloquee por hacer scraping o saber que somos un bot

#fncion de inicio
def start_scrapy():
    #Requerimiento al servicio web
    response = requests.get(url, headers=encabezado)
    #verifico el estado de la respuesta
    if response.status_code == 200:
        print("Contenido HTML obtenido correctamente")
        #Parseo del arbol con beautifulsoup
        soup = BeautifulSoup(response.text, 'html.parser')
        #llamo a la funcion que hara el parseo del contenido HTML
        encuentro_de_contenido(soup)
    else:
        print("Error al obtener el contenido HTML, codigo de estado:", response.status_code)

def encuentro_de_contenido(soup):
    contenedor_de_questions = soup.find(id="questions")  # Encuentra el contenedor de questions
    if contenedor_de_questions:
        print("Contenedor de questions encontrado.")
        print("Extrayendo preguntas...")
        print("-" * 40)
        print("\n\n\n\n")
        # Extraer todas las questions
        questions = contenedor_de_questions.find_all('div', class_='s-post-summary')
        for pregunta in questions:
            titulo = pregunta.find('h3').get_text(strip=True)
            enlace = pregunta.find('a')['href']
            description = pregunta.find(class_ = 's-post-summary--content-excerpt').text
            #eliminar los espacios en blanco al inicio y al final de la descripcion
            description = description.replace('\n', '').replace('\r', '')
            print(f"Título: {titulo}")
            print(f"Enlace: https://stackoverflow.com{enlace}")
            print(f"Descripción: {description}")
            print("-" * 40)
            print("\n\n")
    else:
        print("No se encontró el contenedor de questions.")

#definicion del main
if __name__ == "__main__":
    #limpiar la consola
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Iniciando el proceso de scraping...")
    start_scrapy()