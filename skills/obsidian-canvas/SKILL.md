---
name: obsidian-canvas
description: Create and edit Obsidian Canvas boards (.canvas files, the open JSON Canvas format) for visual thinking - project boards, mind maps, idea maps, strategy maps, decision trees and photo boards. Lays out text cards, live embedded notes, images and web pages in color-coded zones with arrows, checks the file before saving (valid JSON, no overlapping cards, no dead links), and can also render the board as one image for Apple Freeform or slides. Use when the user wants a canvas, a board, a whiteboard, a mind map, a visual overview of a project, or to "map this out" in Obsidian.
---

# Obsidian Canvas

Build Obsidian `.canvas` files. A canvas is a JSON file that Obsidian opens as an infinite whiteboard. Cards can be plain text, live vault notes, images, or web pages. The format is the open JSON Canvas spec (jsoncanvas.org).

The agent does the layout. The user should never get a pile of cards to arrange. They get a finished board and only add their own thoughts on top.

## Settings (edit for your setup)

- **Board folder:** save the canvas next to the project it maps. Exploratory boards go to your inbox folder.
- **Image folder:** `attachments/<Board name>/` (any folder inside the vault; images the canvas shows must live inside the vault).
- **Freeform export folder:** `~/Documents/Freeform Boards/<Board name>/` (outside the vault).
- **Commit:** if the vault is a git repo, commit the canvas and its images together, in one commit.

## When to use

- A visual overview of a project, venture or client ("put everything about X on one board")
- Brainstorm or mind map around one idea
- A process, funnel or timeline
- A 2×2 matrix or a decision tree
- A photo or mood board

## File format

```json
{ "nodes": [ ... ], "edges": [ ... ] }
```

Every node has `id`, `type`, `x`, `y`, `width`, `height`, and optional `color`. Coordinates are pixels. `y` grows downward. Obsidian does not auto-layout, so you must place every card.

### Node types

| Type | Key field | Use it for |
|---|---|---|
| `text` | `"text": "markdown"` | Short cards: a claim, a step, a question, a sticky note |
| `file` (note) | `"file": "path/Note.md"` | A **live** note. Edits in the card change the note |
| `file` (image) | `"file": "path/photo.png"` | Photos, logos, screenshots, rendered maps. Same node type, image path |
| `link` | `"url": "https://..."` | A live web page inside the board |
| `group` | `"label": "Zone name"` | A colored zone that holds other cards |

`file` paths are relative to the vault root. Add `"subpath": "#Heading"` to show one section of a note.

```json
{"id":"logo","type":"file","x":0,"y":0,"width":560,"height":170,"file":"attachments/Acme Board/Logo.png"}
```

### Edges

```json
{"id":"e1","fromNode":"a","fromSide":"right","toNode":"b","toSide":"left","toEnd":"arrow","label":"optional"}
```

Sides: `top`, `right`, `bottom`, `left`. Add an edge only when the link means something (a flow, a cause, "this answers that").

### Colors

| Code | Color | Meaning |
|---|---|---|
| `"1"` | Red | Open, blocked, a decision is needed |
| `"2"` | Orange | Watch, in progress |
| `"3"` | Yellow | Proposed, a question, the user's sticky notes |
| `"4"` | Green | Decided, done, proven |
| `"5"` | Cyan | Context, background, footnotes |
| `"6"` | Purple | Anchors: the title, the key rule |

Use color for meaning. A reader should understand the status of a card from its color alone.

## Layouts

### Project board (default for "put X on a board")

```
┌ HEADER ─────────────────────────────────────────────┐
│ [logo]  [title card]  [screenshot]  [live web page] │
└─────────────────────────────────────────────────────┘
┌ 1 · How it works (orange) ──────────────────────────┐
│ [step]→[step]→[step]→[step]       [key rule]        │
│                                   [live note]       │
└─────────────────────────────────────────────────────┘
┌ 2 · Who is involved (cyan) ─────────────────────────┐
│ [live list note]  [photo][photo][photo]  [proof]    │
│ [person/lead cards linking to notes]                │
└─────────────────────────────────────────────────────┘
┌ 3 · Your call (red) ────────────────────────────────┐
│ [decision][decision][decision]  [YOUR NOTES]  [hub] │
└─────────────────────────────────────────────────────┘
┌ 4 · Deep dive (purple) ─────────────────────────────┐
│ [map image][map image][map image] ...               │
└─────────────────────────────────────────────────────┘
```

Rules for this layout:
- Number the zones. The reader reads top to bottom.
- Put the open decisions in their own red zone. This is the part the user must act on.
- Always add one yellow **"✍️ Your notes"** card. It invites the user to write on the board.
- Prefer live `file` cards for notes that change (a lead list, a hub note). Use `text` cards for short summaries.
- Text cards hold 2 to 5 lines. Longer content goes in a live note card.

### Other layouts

- **Hub (mind map):** the core idea at (0,0). Branches 500–700 px away. Edges from the center.
- **Flow:** cards in a row, `x` step 330–550, right→left edges.
- **2×2 matrix:** four groups around a center, plus two axis label cards.
- **Cluster map:** groups as topics, labeled edges between groups.

### Spacing

- Gap between cards: at least 40 px. Gap between groups: 100 px.
- A group starts 40 px left of its first card and 60 px above it (room for the label).
- Image cards keep the image's aspect ratio. A 1200×800 image is placed as 960×640, not 960×400.

## Workflow

1. **Purpose.** What must the board help the user see or decide? Pick a layout.
2. **Collect.** Find the notes, images and pages that belong on the board. Read the hub note of the project first. Never invent paths: list the folder and check each file.
3. **Images.** Copy images into the image folder. Use short, plain names ("Logo.png", "Photo — Name.jpg").
4. **Write the canvas.** For a board with more than ~15 cards, write a small script that builds the JSON. Do not write it by hand. The script computes the coordinates from rows and columns, so cards line up.
5. **Check.** Run `python scripts/check_canvas.py <file.canvas> --vault <vault root>` from this skill's folder. It checks that the JSON is valid, that ids are unique, that every edge points to a real node, that no cards overlap, that cards sit inside their group, and that every file exists. Fix every error before you report.
6. **Open.** `open "obsidian://open?vault=<vault name>&file=<url-encoded path>"`.
7. **Report.** Give the file path, a table of the zones, and three tips: double-click to add a card, drag a note from the sidebar, drag from a card edge to draw an arrow.

## Optional: export for Apple Freeform or slides

Freeform has no API and no file format an agent can write. So give the user one finished image, not loose files to arrange.

1. Render each card or summary as a small HTML page and take a screenshot with headless Chrome:
   `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --screenshot=out.png --window-size=1200,800 --force-device-scale-factor=2 file:///path/card.html`
2. Compose all cards into one HTML grid with the same zones as the canvas, and render it as one tall PNG (for example 3700 px wide). Add `--allow-file-access-from-files` when the page loads local images.
3. Save it as `00 BOARD — drop this one.png` in the export folder. Put the single pieces in a `Loose pieces/` subfolder.
4. Look at the result before you report. Check for cropped images and cut-off rows.

The user drags one file into Freeform and draws on top with the pen or with sticky notes.

## Gotchas

- Obsidian shows an image only if it is inside the vault.
- A file card with a wrong path shows an empty, broken card. Run the check script.
- `[[wikilinks]]` work inside text cards. Use `[[Note|label]]` to keep cards short.
- Do not edit a canvas while Obsidian has it open with unsaved moves. Obsidian can overwrite your change. Ask the user to close the tab first, or re-read the file just before you write.
- A canvas with more than ~150 cards gets slow. Split it into boards that link to each other.
