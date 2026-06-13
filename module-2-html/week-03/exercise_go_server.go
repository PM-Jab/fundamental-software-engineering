// Week 3 Bonus — Go HTTP Server
// ================================
// This bonus task shows you how a server delivers HTML to a browser.
// It's a peek behind the curtain at how the web actually works.
//
// SETUP:
//   1. Create a folder: week-03-server/
//   2. Put this file in it as main.go
//   3. Put your bio.html in the same folder
//   4. Run: go run main.go
//   5. Open http://localhost:8080 in your browser
//   6. You should see your bio page!
//
// Then try: http://localhost:8080/hello
// And:      http://localhost:8080/api/info

package main

import (
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"
	"time"
)

// ===========================================================================
// TASK 1 — Serve Your HTML File
// ===========================================================================
// The "/" route should serve your bio.html file.
// Complete the handler below.

func homeHandler(w http.ResponseWriter, r *http.Request) {
	// TODO: Read bio.html and write it to the response
	// Steps:
	//   1. Use os.ReadFile("bio.html") to read the file
	//   2. If there's an error, respond with http.StatusInternalServerError
	//   3. Set the Content-Type header: w.Header().Set("Content-Type", "text/html")
	//   4. Write the file contents: w.Write(content)

	// Hint for error response:
	//   http.Error(w, "File not found", http.StatusNotFound)

	_ = os.ReadFile // hint
	fmt.Fprintf(w, "TODO: serve bio.html here")
}

// ===========================================================================
// TASK 2 — Custom Hello Handler
// ===========================================================================
// The "/hello" route should return a personalized greeting.

func helloHandler(w http.ResponseWriter, r *http.Request) {
	// TODO: Read the "name" query parameter from the URL
	// If present: respond with "Hello, <name>!"
	// If absent:  respond with "Hello, stranger!"
	//
	// How to get query params:
	//   name := r.URL.Query().Get("name")
	//
	// Test with: http://localhost:8080/hello?name=Alice

	fmt.Fprintf(w, "TODO: implement hello handler")
}

// ===========================================================================
// TASK 3 — JSON API Endpoint
// ===========================================================================
// The "/api/info" route should return JSON with server info.

type ServerInfo struct {
	Name      string    `json:"name"`
	Version   string    `json:"version"`
	StartedAt time.Time `json:"started_at"`
	Routes    []string  `json:"routes"`
}

var serverStartTime = time.Now()

func apiInfoHandler(w http.ResponseWriter, r *http.Request) {
	// TODO: Create a ServerInfo struct and respond with it as JSON
	//
	// Steps:
	//   1. Build a ServerInfo with your server's name, version "1.0.0",
	//      serverStartTime, and routes: ["/", "/hello", "/api/info"]
	//   2. Set Content-Type: w.Header().Set("Content-Type", "application/json")
	//   3. Encode to JSON: json.NewEncoder(w).Encode(info)

	_ = json.NewEncoder // hint
	fmt.Fprintf(w, "TODO: return JSON")
}

// ===========================================================================
// TASK 4 — Request Logger Middleware
// ===========================================================================
// Wrap any handler to log each request: method, path, and timestamp.

func loggerMiddleware(next http.HandlerFunc) http.HandlerFunc {
	// TODO: Return a new HandlerFunc that:
	//   1. Logs: "[<timestamp>] <METHOD> <path>"
	//      Example: "[2025-01-15 10:30:00] GET /hello"
	//   2. Calls next(w, r) to pass control to the actual handler
	//
	// Hint:
	//   return func(w http.ResponseWriter, r *http.Request) {
	//       fmt.Printf("[%s] %s %s\n", time.Now().Format(...), r.Method, r.URL.Path)
	//       next(w, r)
	//   }

	return next // replace this with your implementation
}

// ===========================================================================
// MAIN — Wire everything together
// ===========================================================================

func main() {
	mux := http.NewServeMux()

	// TODO: Register routes using loggerMiddleware to wrap each handler
	// mux.HandleFunc("/", loggerMiddleware(homeHandler))
	// mux.HandleFunc("/hello", loggerMiddleware(helloHandler))
	// mux.HandleFunc("/api/info", loggerMiddleware(apiInfoHandler))

	port := ":8080"
	fmt.Printf("Server running at http://localhost%s\n", port)
	fmt.Println("Routes:")
	fmt.Println("  http://localhost:8080/           → your bio page")
	fmt.Println("  http://localhost:8080/hello       → greeting")
	fmt.Println("  http://localhost:8080/hello?name=Alice")
	fmt.Println("  http://localhost:8080/api/info    → server info JSON")

	log.Fatal(http.ListenAndServe(port, mux))
}
