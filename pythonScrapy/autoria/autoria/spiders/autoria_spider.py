import time

import scrapy


class AutoriaSpiderSpider(scrapy.Spider):
    name = "autoria_spider"
    allowed_domains = ["auto.ria.com"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.start_time = time.time()
    def start_requests(self):
        base_url = 'https://auto.ria.com/uk/search/?search_type=1&category=1&abroad=0&customs_cleared=1'
        n = 15700
        for i in range(1, n):
            yield scrapy.Request(url=f"{base_url}&page={i}", callback=self.parse)

    def parse(self, response):
        contents = response.css("div.gap-32.items-list>a")
        for content in contents:
            title = content.css("div.common-text.size-16-20.titleS.fw-bold.mb-4::text").get()
            if not title:
                continue

            url = "https://auto.ria.com" + content.attrib.get("href")

            description = (content.css(
                "div.common-text.size-14-16.ellipsis-1.mb-8::text")
                           .get())
            price_usd = (content.css(
                "span.common-text.titleM.c-green::text")
                         .get())
            if price_usd:
                price_usd = int(price_usd.replace("\xa0", "")
                                .replace("$", "")
                                .strip())

            price_hrn = content.css("span.common-text.body::text").get()
            if price_hrn:
                price_hrn = (price_hrn.replace("\xa0", "")
                             .replace("·", "")
                             .replace("грн", "").strip())

            blocks = content.css("span.common-text.ellipsis-1.body::text")
            distance = blocks[0].get() if len(blocks) > 0 else None
            switch_resource = blocks[1].get() if len(blocks) > 1 else None
            type_fuel = blocks[2].get() if len(blocks) > 2 else None
            city = blocks[3].get() if len(blocks) > 3 else None

            context = content.css("span::text").getall()
            description_full = (content.css(
                "p.common-text.footnote.mt-12.ellipsis-1::text")
                                .get())
            yield {
                "title": title,
                "url": url,
                "short_description": description,
                "price_usd": price_usd,
                "price_hrn": price_hrn,
                "city": city,
                "distance": distance,
                "switch_resource": switch_resource,
                "type_fuel": type_fuel,
                "context": context,
                "description": description_full,
            }

    def closed(self, reason):
        end_time = time.time()
        duration = end_time - self.start_time
        self.logger.info(f"Spider finished. Duration: {duration:.2f} seconds")
