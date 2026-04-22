package main

import (
	"fmt"
	"net/http"
	"os/exec"
)

// Command Injection
func ping(w http.ResponseWriter, r *http.Request) {
	ip := r.URL.Query().Get("ip")
	cmd := exec.Command("sh", "-c", "ping -c 1 "+ip)
	out, _ := cmd.Output()
	fmt.Fprintf(w, string(out))
}

// Info leak
func debug(w http.ResponseWriter, r *http.Request) {
	fmt.Fprintf(w, "Secret: mysecretkey123")
}

func main() {
	http.HandleFunc("/ping", ping)
	http.HandleFunc("/debug", debug)
	http.ListenAndServe(":8080", nil)
}