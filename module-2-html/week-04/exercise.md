# Week 4 Exercise — 3-Page Mini-Site + GitHub Pages

## Objective

Build a 3-page personal portfolio site and deploy it live on GitHub Pages.

By the end of this exercise, you'll have a real URL you can share with anyone.

---

## File Structure

Create this structure in a new folder called `portfolio/`:

```
portfolio/
├── index.html        ← Home page
├── about.html        ← About page
├── projects.html     ← Projects page
└── images/
    └── (any images you use)
```

Each page must have the **same `<header>` with navigation** so users can move between pages.

---

## Page 1: index.html (Home)

Requirements:
- [ ] Full HTML document structure with proper `<head>` (charset, viewport, title, meta description)
- [ ] `<header>` with your name/logo and `<nav>` linking to all 3 pages
- [ ] `<main>` with a hero section:
  - Your name in `<h1>`
  - One-line tagline in `<p>`
  - A call-to-action link: "See my projects →" (links to projects.html)
- [ ] A brief "Featured Skills" section with 3–5 skills in a `<ul>`
- [ ] `<footer>` with copyright and GitHub link
- [ ] Open Graph meta tags (`og:title`, `og:description`)

---

## Page 2: about.html (About)

Requirements:
- [ ] Same `<header>` navigation as index.html (mark the About link with `aria-current="page"`)
- [ ] `<main>` with:
  - `<h1>` About Me
  - At least 3 paragraphs about yourself
  - A `<table>` listing your current or recent courses:

    | Course | Credits | Status |
    |--------|---------|--------|
    | Data Structures | 3 | In Progress |
    | Web Development | 3 | Completed |
    | ... | ... | ... |

  - An unordered list of hobbies or interests outside of tech
- [ ] Same `<footer>`

---

## Page 3: projects.html (Projects)

Requirements:
- [ ] Same `<header>` navigation (mark Projects with `aria-current="page"`)
- [ ] `<main>` with:
  - `<h1>` My Projects
  - At least 3 project `<article>` elements, each containing:
    - `<h2>` with the project name
    - `<p>` with a 2–3 sentence description
    - `<ul>` listing the technologies used
    - `<a>` link to GitHub (use `#` if no real repo yet)
    - A `<time>` element with the approximate date
- [ ] Same `<footer>`

---

## Navigation Requirements (All Pages)

The navigation must use anchor links that correctly go to each page:

```html
<nav aria-label="Main navigation">
  <a href="index.html">Home</a>
  <a href="about.html">About</a>
  <a href="projects.html">Projects</a>
</nav>
```

---

## GitHub Pages Deployment

### Step 1 — Create the repo

Option A: Create a special repo named `<your-username>.github.io`
- This will be your site at `https://<your-username>.github.io`

Option B: Create any repo (e.g., `portfolio`)
- This will be at `https://<your-username>.github.io/portfolio`

### Step 2 — Push your files

```bash
cd portfolio/
git init
git checkout -b main
git add .
git commit -m "Initial portfolio site"
git remote add origin https://github.com/<username>/<repo>.git
git push -u origin main
```

### Step 3 — Enable GitHub Pages

1. Go to your repo on GitHub
2. Click **Settings** tab
3. Click **Pages** in the left sidebar
4. Under "Source": select **Deploy from a branch**
5. Choose branch: **main**, folder: **/ (root)**
6. Click **Save**
7. Wait ~2 minutes, then visit the URL shown

### Step 4 — Verify

- [ ] All 3 pages load at your GitHub Pages URL
- [ ] Navigation links work between pages
- [ ] No broken images

---

## Commit Checklist

```
"Week 4: Add home page (index.html)"
"Week 4: Add about page"
"Week 4: Add projects page"
"Week 4: Deploy to GitHub Pages"
```

---

## Milestone: Submit Your Live URL

Once deployed, paste your GitHub Pages URL in a file called `MILESTONE.md` in the root of your course repo:

```markdown
# Module 2 Milestone

**Live site:** https://yourusername.github.io

**What I built:** A 3-page portfolio site with Home, About, and Projects pages.

**One thing I learned:** ...

**One thing I found hard:** ...
```

Commit and push that file. This is your Module 2 milestone!
