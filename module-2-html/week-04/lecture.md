# Week 4 — Building Real Pages & How the Web Works

## From One Page to a Real Site

Last week you built a single bio page. Real websites have multiple pages linked together. This week we'll build a 3-page mini-site and understand what actually happens when you visit a URL.

---

## How the Web Works (Simplified)

When you type `https://github.com` in your browser, here's what happens:

```
1. DNS Lookup
   Browser asks: "What IP address is github.com?"
   DNS server replies: "140.82.114.4"

2. TCP Connection
   Browser opens a connection to that IP address on port 443 (HTTPS)

3. HTTP Request
   Browser sends:
     GET / HTTP/1.1
     Host: github.com
     Accept: text/html

4. HTTP Response
   Server replies:
     HTTP/1.1 200 OK
     Content-Type: text/html
     
     <!DOCTYPE html>
     <html>...

5. Rendering
   Browser parses the HTML, requests linked CSS/JS/images,
   builds the DOM, and paints the page
```

**Key point:** HTML is just text sent over a network. The browser turns that text into what you see.

---

## HTTP Methods

The most common HTTP methods:

| Method | Purpose | Example |
|--------|---------|---------|
| `GET` | Retrieve data | Load a web page |
| `POST` | Submit data | Submit a form |
| `PUT` | Replace a resource | Update a user profile |
| `PATCH` | Partially update | Change just the email |
| `DELETE` | Remove a resource | Delete an account |

HTML forms only natively support `GET` and `POST`. Everything else requires JavaScript.

---

## HTTP Status Codes

| Code | Meaning | When you see it |
|------|---------|----------------|
| 200 | OK | Page loaded successfully |
| 301 | Moved Permanently | URL has a new permanent address |
| 302 | Found (Redirect) | Temporary redirect |
| 400 | Bad Request | Malformed request |
| 401 | Unauthorized | Not logged in |
| 403 | Forbidden | Logged in but not allowed |
| 404 | Not Found | Page doesn't exist |
| 500 | Internal Server Error | Something broke on the server |

---

## Multi-Page Site Structure

A typical 3-page site:

```
my-site/
├── index.html        ← home page (always named index.html)
├── about.html
├── projects.html
└── images/
    └── profile.jpg
```

### Relative vs. Absolute Links

```html
<!-- Absolute: full URL -->
<a href="https://github.com/yourname">GitHub</a>

<!-- Relative: relative to current file's location -->
<a href="about.html">About</a>          <!-- same folder -->
<a href="images/photo.jpg">Photo</a>    <!-- subfolder -->
<a href="../index.html">Home</a>        <!-- parent folder -->

<!-- Anchor: jump to an element on the same page -->
<a href="#contact">Contact section</a>
```

---

## Meta Tags

Meta tags go in `<head>` and provide information about the page — to browsers, search engines, and social networks.

```html
<head>
  <!-- Character encoding — always include this -->
  <meta charset="UTF-8">

  <!-- Responsive design — always include this -->
  <meta name="viewport" content="width=device-width, initial-scale=1.0">

  <!-- SEO description (shows in Google results) -->
  <meta name="description" content="Alice's portfolio — CS student and aspiring engineer">

  <!-- Open Graph — how the page appears when shared on social media -->
  <meta property="og:title" content="Alice's Portfolio">
  <meta property="og:description" content="CS student and aspiring engineer">
  <meta property="og:image" content="https://example.com/preview.jpg">

  <title>Alice's Portfolio</title>
</head>
```

---

## Shared Navigation (The Manual Way)

Without JavaScript frameworks, you repeat the navigation HTML on every page. This is tedious but important to understand — it's the baseline that everything else builds on.

```html
<!-- This goes on EVERY page of your site -->
<header>
  <nav>
    <a href="index.html">Home</a>
    <a href="about.html">About</a>
    <a href="projects.html">Projects</a>
  </nav>
</header>
```

The "current page" link is often marked with `aria-current="page"`:
```html
<!-- On about.html, the About link gets this attribute -->
<a href="about.html" aria-current="page">About</a>
```

---

## GitHub Pages: Free Hosting

GitHub Pages lets you host a static website directly from a GitHub repository — for free.

**Setup:**
1. Create a repo named `username.github.io` (replace with your GitHub username)
2. Push your HTML files to the `main` branch
3. Go to Settings → Pages → Source → Deploy from branch → main
4. Your site will be live at `https://username.github.io`

**Or for a project repo:**
1. Any repo can have a Pages site under `Settings → Pages`
2. It'll be at `https://username.github.io/repo-name`

---

## This Week's Goal

Build a **3-page mini-site** (Home, About, Projects) and host it on GitHub Pages. The exercise has all the details.
