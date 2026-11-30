import scrapy
import re, html

class LidlSpider(scrapy.Spider):
	name = "lidl"
	allowed_domains = ["lidl.ch"]
	start_urls = ["https://www.lidl.ch/"]
    
	def parse(self, response):
		categories=response.xpath("//span[contains(@class,'ACategoryOverviewSlider__Title')]/text()").getall()
		category_link=response.xpath("//a[contains(@class,'ACategoryOverviewSlider')]/@href").getall()
		for name, link in zip(categories,category_link):
			yield{
				"category":name,
				"category_link":response.urljoin(link),
				}
