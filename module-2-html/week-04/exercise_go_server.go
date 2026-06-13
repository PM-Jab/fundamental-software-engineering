// Week 4 Bonus — Go Multi-Page Server
// =====================================
// Extend last week's server to serve all 3 pages of your portfolio.
// This shows you how real web servers work.
//
// Run with:  go run exercise_go_server.go
// Then visit: http://localhost:8080

package main

import (
	"encoding/json"
	"fmt"
	"html/template"
	"log"
	"net/http"
	"os"
	"strings"
	"time"
)

// ===========================================================================
// TASK 1 — Serve Multiple HTML Files
// ===========================================================================
// Build a handler that serves the correct HTML file based on the URL path.

func portfolioHandler(w http.ResponseWriter, r *http.Request) {
	// Map URL paths to files
	routes := map[string]string{
		"/":         "index.html",
		"/about":    "about.html",
		"/projects": "projects.html",
	}

	// TODO: Look up r.URL.Path in routes
	// If found: read the file and serve it (Content-Type: text/html)
	// If not found: respond with 404 and a helpful message
	//
	// Hint: os.ReadFile(filename)

	_ = routes
	_ = os.ReadFile
	http.NotFound(w, r) // replace with your implementation
}

// ===========================================================================
// TASK 2 — Static File Handler for the images/ folder
// ===========================================================================
// Serve files from the images/ directory.

func staticHandler(w http.ResponseWriter, r *http.Request) {
	// r.URL.Path will be something like "/images/profile.jpg"
	// TODO: Strip the leading "/" to get a relative path
	// Read the file and serve it with appropriate Content-Type
	//
	// Content-Type by extension:
	//   .jpg / .jpeg → image/jpeg
	//   .png         → image/png
	//   .gif         → image/gif
	//   .svg         → image/svg+xml
	//
	// Hint: strings.HasSuffix(path, ".jpg")

	path := strings.TrimPrefix(r.URL.Path, "/")
	_ = path
	http.NotFound(w, r) // replace with your implementation
}

// ===========================================================================
// TASK 3 — HTML Template with Dynamic Data
// ===========================================================================
// Use Go's html/template to generate HTML dynamically.
// This is how real web servers work — they mix data with HTML templates.

type PageData struct {
	Title     string
	Name      string
	Year      int
	Skills    []string
	UpdatedAt string
}

const homepageTemplate = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{{.Title}}</title>
</head>
<body>
  <header>
    <h1>{{.Name}}</h1>
    <p>Class of {{.Year}}</p>
  </header>
  <main>
    <h2>Skills</h2>
    <ul>
      {{range .Skills}}<li>{{.}}</li>{{end}}
    </ul>
  </main>
  <footer>
    <p>Last updated: {{.UpdatedAt}}</p>
  </footer>
</body>
</html>`

func templateHandler(w http.ResponseWriter, r *http.Request) {
	// TODO: Parse homepageTemplate using html/template
	// Fill in a PageData struct with your information
	// Execute the template into the response writer
	//
	// Steps:
	//   tmpl, err := template.New("home").Parse(homepageTemplate)
	//   data := PageData{Title: "...", Name: "...", ...}
	//   tmpl.Execute(w, data)

	_ = template.New   // hint
	_ = time.Now       // hint for UpdatedAt
	fmt.Fprintf(w, "TODO: render template")
}

// ===========================================================================
// TASK 4 — Contact Form Handler
// ===========================================================================
// Handle a POST form submission from your contact form.

type ContactFormData struct {
	Name    string `json:"name"`
	Email   string `json:"email"`
	Message string `json:"message"`
}

func contactHandler(w http.ResponseWriter, r *http.Request) {
	if r.Method == http.MethodGet {
		// Serve the contact form HTML
		fmt.Fprintf(w, `<!DOCTYPE html>
<html><body>
<h1>Contact</h1>
<form method="POST" action="/contact">
  <label>Name: <input type="text" name="name" required></label><br>
  <label>Email: <input type="email" name="email" required></label><br>
  <label>Message: <textarea name="message"></textarea></label><br>
  <button type="submit">Send</button>
</form>
</body></html>`)
		return
	}

	if r.Method == http.MethodPost {
		// TODO: Parse the form data using r.ParseForm()
		// Then read: r.FormValue("name"), r.FormValue("email"), r.FormValue("message")
		//
		// Validate:
		//   - name and email must not be empty
		//   - email must contain "@"
		//   - message must be at least 10 characters
		//
		// If valid:   respond with JSON {"status": "ok", "message": "Thanks, <name>!"}
		// If invalid: respond with 400 and JSON {"status": "error", "message": "..."}

		_ = json.NewEncoder // hint
		fmt.Fprintf(w, `{"status": "TODO", "message": "implement me"}`)
		return
	}

	http.Error(w, "Method not allowed", http.StatusMethodNotAllowed)
}

// ===========================================================================
// MAIN
// ===========================================================================

func logRequest(next http.HandlerFunc) http.HandlerFunc {
	return func(w http.ResponseWriter, r *http.Request) {
		fmt.Printf("[%s] %s %s\n", time.Now().Format("15:04:05"), r.Method, r.URL.Path)
		next(w, r)
	}
}

func main() {
	mux := http.NewServeMux()

	mux.HandleFunc("/", logRequest(portfolioHandler))
	mux.HandleFunc("/images/", logRequest(staticHandler))
	mux.HandleFunc("/dynamic", logRequest(templateHandler))
	mux.HandleFunc("/contact", logRequest(contactHandler))

	port := ":8080"
	fmt.Printf("Portfolio server running at http://localhost%s\n", port)
	fmt.Println("Routes:")
	fmt.Println("  /           → home page")
	fmt.Println("  /about      → about page")
	fmt.Println("  /projects   → projects page")
	fmt.Println("  /images/*   → static images")
	fmt.Println("  /dynamic    → Go template demo")
	fmt.Println("  /contact    → contact form (GET + POST)")

	log.Fatal(http.ListenAndServe(port, mux))
}
