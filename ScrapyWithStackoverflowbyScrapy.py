#principios del web scraping con python
#Version 1.0
#importacion de librerias
import os
import requests
from bs4 import BeautifulSoup
from lxml import html
import twisted

#import de elementos de scrapy
import scrapy
from scrapy.item import Field
from scrapy.item import Item
from scrapy.spiders import Spider
from scrapy.selector import Selector
#from scrapy.loader.processors import MapCompose
from scrapy.loader import ItemLoader

#hecho con clases

class Pregunta(Item):
    questions = Field()
    description = Field()
    enlace = Field()


class StackOverflowSpider(scrapy.Spider):
    name = "myFirstSpider"
    start_urls = ['https://stackoverflow.com/questions']
    custom_settings = {
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }

    def parse(self, response):
        preguntas = response.xpath('//div[@id="questions"]//div[contains(@class, "s-post-summary")]')
        for pregunta in preguntas:
            loader = ItemLoader(item=Pregunta(), selector=pregunta)
            loader.add_xpath('questions', './/h3/a/text()')
            loader.add_xpath('description', './/div[contains(@class,"s-post-summary--content-excerpt")]/text()')
            loader.add_xpath('enlace', './/h3/a/@href')
            yield loader.load_item()

