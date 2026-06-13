# Week 3 — HTML Foundations

## What is HTML?

HTML (HyperText Markup Language) is the skeleton of every web page. It's not a programming language — it doesn't have logic or loops. It's a **markup language**: you wrap content in tags to give it meaning.

When you open a web page, your browser:
1. Downloads the HTML file from a server
2. **Parses** the HTML into a tree structure (the DOM)
3. Renders it visually on screen

Everything you see on the web — text, images, buttons, forms — is HTML at its core.

---

## Anatomy of an HTML Element

```html
<p class="intro">Hello, world!</p>
```

- `<p>` — opening tag (p = paragraph)
- `class="intro"` — attribute (name="value")
- `Hello, world!` — content
- `</p>` — closing tag

Some elements are **self-closing** (no content, no closing tag):
```html
<img src="photo.jpg" alt="A photo">
<br>
<input type="text">
```

---

## The Standard Document Structure

Every HTML file follows this structure:

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Page Title</title>
  </head>
  <body>
    <!-- Your visible content goes here -->
  </body>
</html>
```

- `<!DOCTYPE html>` — tells the browser this is HTML5
- `<head>` — metadata (not visible): title, character encoding, links to CSS
- `<body>` — everything the user sees

---

## Semantic HTML

**Semantic** means the tag describes what the content *is*, not just how it looks. This matters for:
- **Accessibility**: screen readers understand your page structure
- **SEO**: search engines understand what's important
- **Maintainability**: other developers (and future you) understand the code

| Non-semantic (avoid) | Semantic (prefer) |
|---------------------|------------------|
| `<div id="header">` | `<header>` |
| `<div id="nav">` | `<nav>` |
| `<div class="article">` | `<article>` |
| `<div id="footer">` | `<footer>` |
| `<div class="sidebar">` | `<aside>` |
| `<b>important</b>` | `<strong>important</strong>` |
| `<i>term</i>` | `<em>term</em>` |

---

## The Essential Tags

### Text
```html
<h1>Main heading</h1>        <!-- Only one per page -->
<h2>Section heading</h2>     <!-- h1 through h6 -->
<p>A paragraph of text.</p>
<strong>Bold/important</strong>
<em>Italic/emphasized</em>
<br>                         <!-- Line break (use sparingly) -->
```

### Links & Images
```html
<a href="https://example.com">Visit Example</a>
<a href="/about.html">About page</a>    <!-- relative link -->
<a href="#section-id">Jump to section</a> <!-- anchor link -->

<img src="photo.jpg" alt="Description of photo">
<!-- alt is required for accessibility -->
```

### Lists
```html
<ul>                          <!-- unordered (bullets) -->
  <li>Python</li>
  <li>Go</li>
</ul>

<ol>                          <!-- ordered (numbers) -->
  <li>Clone the repo</li>
  <li>Install dependencies</li>
</ol>
```

### Structure
```html
<header>  — top of page (logo, nav)
<nav>     — navigation links
<main>    — primary content (one per page)
<section> — thematic group of content
<article> — self-contained content (blog post, card)
<aside>   — secondary content (sidebar, callout)
<footer>  — bottom of page (copyright, links)
<div>     — generic container (use when no semantic tag fits)
<span>    — inline container (for styling a word/phrase)
```

### Tables
```html
<table>
  <thead>
    <tr>
      <th>Name</th>
      <th>Role</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Alice</td>
      <td>Engineer</td>
    </tr>
  </tbody>
</table>
```

### Forms
```html
<form action="/submit" method="POST">
  <label for="email">Email:</label>
  <input type="email" id="email" name="email" required>

  <label for="message">Message:</label>
  <textarea id="message" name="message" rows="4"></textarea>

  <button type="submit">Send</button>
</form>
```

---

## Browser DevTools

Every browser has Developer Tools. Right-click any web page → **Inspect**. This lets you:

- See the HTML structure (Elements panel)
- Experiment with changes live
- Debug layout issues

**Do this now:** Open any website, right-click, Inspect, and look at the HTML structure. Every professional web developer does this constantly.

---

## Accessibility Basics

A few rules that make your pages usable for everyone:

1. Every `<img>` needs an `alt` attribute describing the image
2. Use heading tags in order (`h1` → `h2` → `h3`) — don't skip levels
3. Form inputs need `<label>` elements linked via `for`/`id`
4. Don't use color alone to convey meaning
5. Sufficient contrast between text and background

---

## This Week's Goal

Build a **personal bio page** using semantic HTML only. No CSS — structure first. The exercise walks you through it step by step.
