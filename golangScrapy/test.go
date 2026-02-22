package main

import (
	"fmt"
	"sync"
)

func main() {
	mux := sync.WaitGroup{}
	ch := make(chan int, 5)
	total := 0
	for i := 0; i < 5; i++ {
		mux.Add(1)
		ch <- i
		go func(i int, ch chan int) {
			defer mux.Done()
			a := <-ch
			result := i * a
			ch <- result
		}(i, ch)
		mux.Wait()
		b := <-ch
		fmt.Println(i, b)
		total += b
	}
	fmt.Println("total:", total)
}
