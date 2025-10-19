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
    tittle = Field()
    description = Field()



class StackOverflowSpider(scrapy.Spider):
    name = "myFirstSpider"
    start_urls = ['https://www.igrupos.com/whatsapp']
    custom_settings = {
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }

    def parse(self, response):
        sel = Selector(response)
        preguntas = sel.xpath('//li[@class="col-lg-12 col-md-12 col-sm-12 col-xs-12"]')

        for pregunta in preguntas:
            Item = ItemLoader(Pregunta(), pregunta)
            Item.add_xpath('tittle', './/a/span/text()')
            Item.add_xpath('description', './/a/text()')
            yield Item.load_item()