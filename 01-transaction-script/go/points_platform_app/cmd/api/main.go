package main

import (
	"fmt"
	"log"
	"net/http"
)

func main() {
	fmt.Println("Hello world!")
	mux := http.NewServeMux()
	mux.HandleFunc("POST /v1/accounts/{$}", createAccountHandler)
	mux.HandleFunc("GET /v1/accounts/{id}", getAccountHandler)
	mux.HandleFunc("POST /v1/accounts/{id}/points/credit", creditPointsHandler)
	mux.HandleFunc("POST /v1/accounts/{id}/points/debit", debitPointsHandler)

	log.Print("starting server on :4000")

	err := http.ListenAndServe(":4000", mux)
	log.Fatal(err)
}
