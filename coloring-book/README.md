# coloring-book

Turns a theme into a coloring book, as a PDF to print.

| At a glance | |
| --- | --- |
| **You give** | A repository for the books, and a theme. Pages, paper, layout and age are up to you |
| **You get** | A pull request with `<theme>/book.pdf` and the picture of each page |
| **It asks you** | Nothing while it works. You merge the book |
| **It does alone** | Buys pictures, and redraws pages that fail its review, at most twice |
| **It costs** | $8.25 of Claude usage for five sheets, redrawn twice, plus under a cent for each picture (December 2026) |

## Start

Needs `GITHUB_TOKEN`, and `OPENROUTER_API_KEY` from
[OpenRouter](https://openrouter.ai/settings/keys) with some credit.
[Running a factory](../RUNNING.md) shows how to add it and start a task. The repository must
have at least one file, such as a README.

```text
Sea animals
Trucks and diggers for a three-year-old, 8 pages, thick lines
Birds of India, A4 landscape, left half colored, right half to color
```

## How it works

1. **`draw`** chooses the scenes, gets the pictures from an image model, builds the PDF and opens
   a pull request.
2. **`review`** opens every page and checks it against your request. Weak pages go back to `draw`.
3. **`handoff`** sends you the link, and says what is still wrong, if anything.

**`improve`** runs apart from tasks: a weekly [improvement round](../RUNNING.md#improvement-rounds).

## Good to know

- **Your request wins.** What it leaves open becomes 5 pages in A4 portrait, black outlines on white.
- **A book can arrive with faults.** After two redraws you get it as it is, with the list.
- **Look for drawing mistakes** before you print, such as a sixth finger. The review catches most.
- **You merge its improvements.** It never merges them itself.

## Look closer

- [What fails a page](workers/review/worker.md)
- [How pictures become sharp pages](workers/draw/skills/make-pages/SKILL.md)
- [Every route](factory.yaml)
- [How finished work is graded](scorers/task-outcome/scorer.md)
