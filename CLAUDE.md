# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Rules

- Ask me up to 3 questions before you build anything new.
- Test every change at phone size before you say it's done.
- Commit after each step that works.
- Commit straight to `main`; don't make a new branch.
- Use plain words, never "elevate" or "seamless".
- Log every decision we make in `decisions.md`, with the date and why.

## Who does what

The main session plans, briefs and reviews. Two subagents in `.claude/agents/` do the rest:

- **Web research** goes to `web-researcher` (Haiku). It only searches and reads the web. For several subjects, start one for each, in parallel.
- **Coding** goes to `implementer` (Sonnet). It writes, changes and tests code, but doesn't commit.
- **Keep small jobs in the main session:** quick lookups and tiny edits, such as one fact from a known page or a one-line fix.

For each job you hand over:

1. **Plan first.** Settle the approach, and ask me any questions, before you hand it over. Subagents can't ask me.
2. **Write a clear brief.** Give the goal, the files or topics, facts and decisions so far, limits, and what "done" looks like. Subagents don't see our chat.
3. **Review what comes back.** Don't just pass on the report. For research, open the sources behind the main claims. For code, read the diff and check the page at phone size.
4. **Then finish it.** Send problems back with a clear fix, or fix tiny ones yourself. Commit and log decisions only after the review.

## Overview

A small personal site in plain HTML, CSS and JavaScript. There are no dependencies, build step, linter or automated tests; check changes in a browser. Open `index.html` directly, or serve the folder:

```sh
python3 -m http.server 8000
```

## Architecture

- **Pages:** `index.html` is the main page. `reading.html` and `running.html` are minimal subpages with only a `<main>` and a link back; they have no header, menu or theme button. There is no templating, so shared markup must be edited in each page.
- **Scripts:** `theme.js` goes in the `<head>` of every page, without `defer` or `async`, so a saved dark mode applies before the first paint. `site.js` is loaded only by `index.html`, at the end of `<body>`. It looks up the menu, nav, theme button and form without null checks, so it throws on a page that lacks them.
- **Theme:** dark mode is a `dark` class on `<html>` (not `<body>`, which doesn't exist yet when `theme.js` runs), saved in `localStorage` under `theme` as `dark` or `light`. `theme.js` reads it and `site.js` writes it, so keep the two in sync. Storage access is wrapped in `try` because it can be blocked.
- **Colours:** all colours are CSS variables in `style.css`, defined in both `:root` and `:root.dark`. Add new ones to both.
- **Mobile menu:** at 700px and below the nav is hidden unless it has the `open` class. Change its state only through `setMenu()` in `site.js`, which keeps the class, `aria-expanded` and button label together. The dropdown's `top: 66px` in `style.css` is hard-coded to the header height.
- **Contact form:** it sends nothing. The form is `novalidate`; `site.js` does the validation and shows messages in `#status`.
