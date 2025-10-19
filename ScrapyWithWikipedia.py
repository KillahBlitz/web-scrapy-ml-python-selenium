#principios del web scraping con python
#Version 1.0
#importacion de librerias
import requests
from lxml import html
import scrapy
import twisted

#variable URL donde hago el trabajo de scraping
url = "https://www.wikipedia.org/"
#headers para evitar bloqueos por parte del servidor
encabezado = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
}
#asi evitamos que el servidor nos bloquee por hacer scraping o saber que somos un bot

#funcion de inicio
def scrapy_start():
    #obtengo el DOM de la pagina osea el contenido HTML
    response = requests.get(url, headers= encabezado)
    #imprimo el contenido HTML
    if response.status_code == 200:
        print("Contenido HTML obtenido correctamente")
        #llamo a la funcion que hara el parseo del contenido HTML
        scrapy_parse(response)
        #funcion de extraccion de todos los idiomas disponibles en la pagina
        scrapy_extract_languages(response)
    else:
        print("Error al obtener el contenido HTML, codigo de estado:", response.status_code)

def scrapy_parse(response):
    #realizando el parseo del contenido HTML
    print("Parseando el contenido HTML...")
    parser = html.fromstring(response.text)
    #extrayendo la palabra español del contenido HTML
    espanol = parser.get_element_by_id("js-link-box-es")
    #imprimiendo el resultado buscado
    if espanol is None:
        print("No se encontró el elemento con el id solicitado.")
    else:
        print("Elemento encontrado con el id solicitado:")
        print(espanol.text_content())
    
    #extraccion por XPATH
    print("Extrayendo el enlace a la version en español de Wikipedia...")
    #en toda la raiz del documento buscamos la etiqueta a con el id js-link-box-es y dentro de ella buscamos la etiqueta strong y extrae el elemento texto
    espanol = parser.xpath("//a[@id='js-link-box-es']/strong/text()") 
    if espanol:
        print("Enlace a la versión en español de Wikipedia:", espanol)
    else:
        print("No se encontró el enlace a la versión en español de Wikipedia.")

def scrapy_extract_languages(response):
    parser = html.fromstring(response.text) #creamos la variable parser que contiene el contenido HTML parseado
    idiomas = parser.xpath("//div[contains(@class, 'central-featured-lang')]//strong/text()") #creamos la variable idiomas que contiene todos los idiomas disponibles en la pagina
    #extraemos los idiomas disponibles en la pagina
    if idiomas: 
        print("Idiomas disponibles en Wikipedia:")
        for idioma in idiomas:
            print(idioma)
    else:
        print("No se encontraron idiomas disponibles en Wikipedia.")


#main de python
if __name__ == "__main__":
    print("Bienvenido al web scraping con python")
    print("Iniciando el scraping...")
    print("La URL a scrapear es: ", url)
    print("Cargando contenido HTML:")
    #llamo a la funcion de inicio
    scrapy_start()