package main

import (
	"encoding/json"
	"log"
	"net/http"
	"time"
)

type Account struct {
	Id        string    `json:"id"`
	Name      string    `json:"name"`
	Balance   int       `json:"balance"`
	CreatedAt time.Time `json:"created_at"`
	UpdatedAt time.Time `json:"updated_at"`
}

var now = time.Now().UTC()

var accounts = []Account{
	{"acc_06a3424409824b738ce31b819865daf6", "Test Account 1", 120, now, now},
	{"acc_511aa6a794574aa8b7a9da931c57b5c9", "Test Account 2", 450, now, now},
	{"acc_136ad065adbd460e859d8ce3e9499d2a", "Test Account 3", 0, now, now},
}

func createAccountHandler(w http.ResponseWriter, r *http.Request) {
	w.Write([]byte("Hello from Snippetbox1"))
}

func getAccountHandler(w http.ResponseWriter, r *http.Request) {
	log.Printf("handling get account at %s\n", r.URL.Path)
	id := r.PathValue("id")

	log.Printf("ID at %s\n", id)
	for _, account := range accounts {
		if account.Id == id {
			w.Header().Set("Content-Type", "application/json")
			if err := json.NewEncoder(w).Encode(account); err != nil {
				log.Printf("encoding account: %v", err)
			}
			return
		}
	}

	http.Error(w, "Account not found", http.StatusNotFound)
}

func creditPointsHandler(w http.ResponseWriter, r *http.Request) {
	w.Write([]byte("Hello from Snippetbox"))
}

func debitPointsHandler(w http.ResponseWriter, r *http.Request) {
	w.Write([]byte("Hello from Snippetbox"))
}
