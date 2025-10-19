from scrapy.item import Field, Item
from scrapy.spiders import CrawlSpider, Rule
from scrapy.linkextractors import LinkExtractor
from scrapy.loader import ItemLoader

class Article(Item):
    title = Field()
    price = Field()
    link = Field()

class MercadoLibreCrawler(CrawlSpider):
    name = 'mercadolibre'
    custom_settings = {
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
        'CLOSESPIDER_PAGECOUNT': 20,
        'DOWNLOAD_DELAY': 1,
    }

    allowed_domains = ['mercadolibre.com.mx', 'listado.mercadolibre.com.mx', 'articulo.mercadolibre.com.mx']
    start_urls = ['https://listado.mercadolibre.com.mx/celulares-telefonia/celulares-smartphones']

    rules = (
        Rule(LinkExtractor(allow=r'/celulares-smartphones.*_Desde_\d+'), follow=True),
        Rule(LinkExtractor(allow=(r'/MLM-\d+|/celular-|/p/MLM')), callback='parse_items'),
    )


    def parse_items(self, response):
        loader = ItemLoader(Article(), response)
        loader.add_xpath('title', '//h1/text()')
        loader.add_xpath('price', '//span[contains(@class,"andes-money-amount__fraction")]/text()')
        loader.add_value('link', response.url)
        yield loader.load_item()
