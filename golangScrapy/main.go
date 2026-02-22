//package main
//
//import (
//	"encoding/csv"
//	"fmt"
//	"log"
//	"net/http"
//	"os"
//	"strconv"
//	"strings"
//	"sync"
//	"time"
//
//	"github.com/PuerkitoBio/goquery"
//)
//
//type Car struct {
//	Title           string
//	URL             string
//	ShortDesc       string
//	PriceUSD        int
//	PriceHRN        string
//	City            string
//	Distance        string
//	SwitchResource  string
//	TypeFuel        string
//	Context         []string
//	DescriptionFull string
//}
//
//func main() {
//	start := time.Now()
//
//	baseURL := "https://auto.ria.com/uk/search/?search_type=1&category=1&abroad=0&customs_cleared=1"
//	n := 5000
//
//	results := make(chan Car, n*20)
//	var wg sync.WaitGroup
//
//	// Запускаем горутины для каждой страницы
//	for i := 1; i <= n; i++ {
//		wg.Add(1)
//		go func(page int) {
//			defer wg.Done()
//			url := fmt.Sprintf("%s&page=%d", baseURL, page)
//			if err := scrapePage(url, results); err != nil {
//				log.Printf("Ошибка при обработке страницы %d: %v", page, err)
//			}
//		}(i)
//	}
//
//	// Закрываем канал после завершения всех горутин
//	go func() {
//		wg.Wait()
//		close(results)
//	}()
//
//	// Создаём CSV‑файл
//	file, err := os.Create("cars.csv")
//	if err != nil {
//		log.Fatalf("Не удалось создать файл: %v", err)
//	}
//	defer file.Close()
//
//	writer := csv.NewWriter(file)
//	defer writer.Flush()
//
//	// Заголовки CSV
//	writer.Write([]string{
//		"Title", "URL", "ShortDesc", "PriceUSD", "PriceHRN",
//		"City", "Distance", "SwitchResource", "TypeFuel", "DescriptionFull",
//	})
//
//	// Записываем результаты в CSV
//	count := 0
//	for car := range results {
//		count++
//		writer.Write([]string{
//			car.Title,
//			car.URL,
//			car.ShortDesc,
//			strconv.Itoa(car.PriceUSD),
//			car.PriceHRN,
//			car.City,
//			car.Distance,
//			car.SwitchResource,
//			car.TypeFuel,
//			car.DescriptionFull,
//		})
//	}
//
//	duration := time.Since(start)
//	log.Printf("Всего собрано: %d объявлений", count)
//	log.Printf("Время выполнения: %.2f секунд", duration.Seconds())
//}
//
//func scrapePage(url string, results chan<- Car) error {
//	resp, err := http.Get(url)
//	if err != nil {
//		return err
//	}
//	defer resp.Body.Close()
//
//	if resp.StatusCode != 200 {
//		return fmt.Errorf("статус %d", resp.StatusCode)
//	}
//
//	doc, err := goquery.NewDocumentFromReader(resp.Body)
//	if err != nil {
//		return err
//	}
//
//	doc.Find("div.gap-32.items-list>a").Each(func(i int, s *goquery.Selection) {
//		title := strings.TrimSpace(s.Find("div.common-text.size-16-20.titleS.fw-bold.mb-4").Text())
//		if title == "" {
//			return
//		}
//
//		href, _ := s.Attr("href")
//		fullURL := "https://auto.ria.com" + href
//
//		description := strings.TrimSpace(s.Find("div.common-text.size-14-16.ellipsis-1.mb-8").Text())
//
//		priceUSD := strings.TrimSpace(s.Find("span.common-text.titleM.c-green").Text())
//		var priceInt int
//		if priceUSD != "" {
//			priceUSD = strings.ReplaceAll(priceUSD, "\u00a0", "")
//			priceUSD = strings.ReplaceAll(priceUSD, "$", "")
//			priceUSD = strings.TrimSpace(priceUSD)
//			priceInt, _ = strconv.Atoi(priceUSD)
//		}
//
//		priceHRN := strings.TrimSpace(s.Find("span.common-text.body").Text())
//		priceHRN = strings.ReplaceAll(priceHRN, "\u00a0", "")
//		priceHRN = strings.ReplaceAll(priceHRN, "·", "")
//		priceHRN = strings.ReplaceAll(priceHRN, "грн", "")
//		priceHRN = strings.TrimSpace(priceHRN)
//
//		blocks := s.Find("span.common-text.ellipsis-1.body")
//
//		var distance, switchResource, typeFuel, city string
//
//		if blocks.Length() > 0 {
//			distance = strings.TrimSpace(blocks.Eq(0).Text())
//		}
//		if blocks.Length() > 1 {
//			switchResource = strings.TrimSpace(blocks.Eq(1).Text())
//		}
//		if blocks.Length() > 2 {
//			typeFuel = strings.TrimSpace(blocks.Eq(2).Text())
//		}
//		if blocks.Length() > 3 {
//			city = strings.TrimSpace(blocks.Eq(3).Text())
//		}
//
//		descriptionFull := strings.TrimSpace(s.Find("p.common-text.footnote.mt-12.ellipsis-1").Text())
//
//		results <- Car{
//			Title:           title,
//			URL:             fullURL,
//			ShortDesc:       description,
//			PriceUSD:        priceInt,
//			PriceHRN:        priceHRN,
//			City:            city,
//			Distance:        distance,
//			SwitchResource:  switchResource,
//			TypeFuel:        typeFuel,
//			DescriptionFull: descriptionFull,
//		}
//
//	})
//
//	return nil
//}
