# obsidian-canvas — an AI agent skill for Obsidian Canvas boards

A Claude Code skill (it also works with other AI assistants) that builds **Obsidian Canvas** boards for you. It writes `.canvas` files in the open **JSON Canvas** format: project boards, mind maps, idea maps, strategy maps, decision trees and photo boards.

You ask for a board. The agent finds your notes, images and pages, lays them out in numbered, color-coded zones with arrows, checks the file and opens it in Obsidian. You don't arrange anything. You only add your own thoughts on top.

The story behind it: [I asked AI for a whiteboard. It kept handing me homework.](https://www.soferdani.com/notes/whiteboard-homework)

## What it does

- **Layout done for you.** It uses a "project board" pattern: header, numbered zones, an open-decisions zone in red, and a yellow "Your notes" card.
- **Live notes, not copies.** Note cards embed the real Markdown file. When the note changes, the board changes.
- **Images and web pages.** It handles logos, photos, screenshots and live pages.
- **Checked before handover.** `scripts/check_canvas.py` catches invalid JSON, duplicate ids, broken arrows, overlapping cards, cards that stick out of a group, and file cards that point to missing files.
- **Apple Freeform export.** Optionally, it renders the same board as one image you can drop into Freeform or slides.

## Try it

1. Copy this folder into `~/.claude/skills/`, or install the whole plugin (see the main README).
2. Open `examples/Example - Launch Board.canvas` in Obsidian to see the output style.
3. In your vault, say: *"Make a canvas board for my <project> note."*

## Check any canvas file

The script needs only Python 3, with no packages:

```
python scripts/check_canvas.py "My Board.canvas" --vault /path/to/vault
```

It exits with 0 when the file is clean and 1 when it finds errors. Every error is printed on its own line.

## Keywords

Obsidian Canvas · JSON Canvas · .canvas file · Claude Code skill · Agent Skills · AI whiteboard · mind map generator · visual project board · Obsidian AI · second brain

MIT license. By Dani Sofer · https://www.soferdani.com
