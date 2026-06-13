# Week 3 Exercise — Build Your Bio Page

## Objective

Build a personal bio page using **semantic HTML only**. No CSS, no JavaScript. Structure and meaning first.

This exercise is different from the Python ones — you're creating an `.html` file, not running tests. Open it in a browser to see your result.

---

## Setup

1. Create a new file: `bio.html`
2. Commit it to a new branch: `feature/week3-html-bio`
3. Open it in your browser as you build (just double-click the file)

---

## Requirements

Your `bio.html` must include all of the following. Check them off as you go.

### Page Structure
- [ ] Valid `<!DOCTYPE html>` declaration
- [ ] `<html lang="en">` root element
- [ ] Proper `<head>` with `<meta charset>`, `<meta name="viewport">`, and `<title>`
- [ ] `<body>` containing all visible content

### Header Section (`<header>`)
- [ ] Your name as an `<h1>`
- [ ] Your current title/role (e.g., "Computer Science Student") as a `<p>` or `<h2>`
- [ ] Navigation (`<nav>`) with anchor links to the sections below:
  - About Me
  - Skills
  - Projects
  - Contact

### About Me Section (`<section id="about">`)
- [ ] `<h2>` heading: "About Me"
- [ ] At least 2 paragraphs about yourself (can be made up)
- [ ] At least one use of `<strong>` or `<em>` within the text

### Skills Section (`<section id="skills">`)
- [ ] `<h2>` heading: "Skills"
- [ ] An unordered list (`<ul>`) of at least 5 technical skills
- [ ] A separate ordered list (`<ol>`) ranking your top 3 things you want to learn this year

### Projects Section (`<section id="projects">`)
- [ ] `<h2>` heading: "Projects"
- [ ] At least 2 projects using `<article>` elements
- [ ] Each article contains:
  - `<h3>` with the project name
  - `<p>` with a short description
  - `<a>` linking to the GitHub repo (can use `#` as placeholder URL)

### Contact Section (`<section id="contact">`)
- [ ] `<h2>` heading: "Contact"
- [ ] A form with:
  - Name field (text input with label)
  - Email field (email input with label)
  - Message field (textarea with label)
  - Submit button
- [ ] All inputs use `for`/`id` to link labels properly

### Footer (`<footer>`)
- [ ] Copyright notice: `© 2025 Your Name`
- [ ] A link to your GitHub profile

---

## Bonus Challenges

- [ ] Add a profile photo using `<img>` with a proper `alt` attribute
- [ ] Add a `<table>` listing your courses this semester (Course, Credits, Grade so far)
- [ ] Use `<time datetime="...">` for any dates you mention
- [ ] Add a `<blockquote>` with a quote you like, citing the source with `<cite>`

---

## Validation

When you're done, check your HTML:
1. Go to [validator.w3.org](https://validator.w3.org/#validate_by_input)
2. Paste your HTML and click Check
3. Fix any errors or warnings it reports
4. Screenshot the "Document checking completed. No errors or warnings to show." result

---

## Commit Checklist

Make at least **4 commits** on your `feature/week3-html-bio` branch, one per major section:

```
"Week 3: Add page structure and header"
"Week 3: Add about and skills sections"
"Week 3: Add projects and contact sections"
"Week 3: Add footer and fix validation errors"
```

Then push and open a Pull Request.

---

## What Good HTML Looks Like

Here's a snippet showing correct semantic structure for the Projects section:

```html
<section id="projects">
  <h2>Projects</h2>

  <article>
    <h3>StudyTracker</h3>
    <p>A command-line app for tracking study sessions, built in Python.</p>
    <a href="https://github.com/yourname/studytracker">View on GitHub</a>
  </article>

  <article>
    <h3>Personal Website</h3>
    <p>This very page — my first HTML project.</p>
    <a href="#">View on GitHub</a>
  </article>
</section>
```

Notice: no `<div class="project">` — we use `<article>` because each project is self-contained content.
