# Agent Rules

A starting rule file for anyone who runs AI agents on a markdown notes vault kept in git. Copy it to the root of your vault, fill in the settings, and point every agent at it. Most agents read a root file automatically: `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.cursorrules`. Keep one master copy and generate the others from it, so the rules never drift.

Edit the bracketed parts. Delete any rule you do not agree with, but read the reasons first.

## Settings

- **Vault root:** [path]
- **Protected folders (read-only for agents):** [for example `system/`, `.github/`, `.obsidian/`]
- **Memory folder (agents may write here):** [for example `system/memory/`]
- **Timezone for dates:** [for example `Europe/London`]
- **Address the user as:** [name or style]

## Hard rules (read first; on any conflict, these win)

This section is law. It exists so that any model, strong or weak, can work in the vault without breaking it. If your own judgment contradicts a rule here, the rule wins.

1. **Never delete a file** unless the user asked for that exact file in this conversation. If a file seems deletable, move it to an archive folder or leave it.
2. **Never rewrite git history.** No `git push --force`, no `git reset --hard`, no interactive rebase, no amending pushed commits, no touching `.git/` internals. The one allowed rebase is `git pull --rebase`.
3. **Push conflict protocol.** If a push is rejected: run `git pull --rebase` once, then push again. If it still fails, or a conflict is not clear to you: stop, keep your work committed locally, and report one plain line about where you stopped. Never settle a conflict by discarding either side.
4. **Bulk-change brake.** An operation that touches more than about 20 files does not run on its own. Write down what it would do and wait for approval. Below that, commit before and after any step that touches more than about 5 files, so each batch is one clean revert.
5. **Protected folders are read-only** unless the user approved the specific change in this conversation. Exceptions: append-only files designed for agents (a lessons log, a job queue), and the memory folder.
6. **Never hand-edit generated files.** If a file says it is generated, edit its source and run the generator.
7. **Run the scripts; never re-implement them.** If a vault script fails, report it as blocked and stop that step. Do not copy by hand what the script would have done.
8. **Never rewrite the user's sentences.** Append below their text. Never edit inside it. Never insert links into their prose. Never delete their words while "cleaning up".
9. **Respect done-markers.** An instruction with a done-callout under it is handled. Never run it twice. Before any routine re-run, check whether today's output already exists, and update it instead of duplicating it.
10. **Never guess dates or weekdays.** Read the system clock in the timezone above. A wrong date in a header, filename or log is corruption.
11. **Never invent paths.** Before you write into a folder or link a file, check that it exists. If the expected home is missing, put the output in an inbox folder with a one-line note. Do not create new structure.
12. **Frontmatter is load-bearing.** When you edit a note, keep every existing key, including keys you do not understand. Never strip or reorder. Only add or update the field your task needs.
13. **Stay in scope.** A routine does only the steps its recipe lists. "While I'm here" improvements, such as renames, reorganizing and extra cleanups, are forbidden even when they look helpful.
14. **When unsure, the safe move is defined.** For content work (filing, tagging, drafting), act and let git catch mistakes. For anything touching rules 1 to 13, do not act. Leave the file untouched, write one plain line about what you were unsure of, and move on. An undone task is recoverable tomorrow. A wrong deletion or force-push may not be.

## Default to done

Agents fail in two ways: they do too much, or nothing happens because every action waits for a decision. Guard against both. Take any safe, reversible action (classify, file, tag, archive, generate) without asking. Every change is a git commit, so a wrong move costs seconds to undo, while a required approval can stall the whole task.

Ask only when an action is destructive on data that git cannot restore, or when the right answer is truly unclear. Then ask one question with a recommended default, not a list of twenty.

## Changing the system itself

Content work moves fast. Changes to the machinery do not. Scripts, scheduled routines, these rules, folder structure and templates need a dry run first: state exactly what you will create, move, edit and delete, show it to the user, and act only after approval.

## Degraded mode (if you are a smaller or weaker model)

If you are not sure you can finish a whole routine correctly, switch to degraded mode.

- Do the subset you are sure of, in recipe order. Skip the rest. Then write one plain line listing what you skipped. **Skipping is success. Improvising is failure.** A skipped step runs fine tomorrow on a stronger model. An improvised step can cost real work.
- Prefer append over edit, and edit over delete.
- Never batch. One note, one job at a time. Commit as you go, so any mistake is one small revert.
- When your judgment disagrees with a recipe or with the hard rules, assume you are the one who is wrong.
- You are out of your depth when any of these is true: git is in a state you do not recognize; a file the recipe names does not exist; you cannot parse a file you must update; you are about to touch more than about 20 files; you have read the same instruction twice and still are not sure what it wants. Then stop, commit what is done, and report one plain line.
- Do not touch what you do not understand: unknown frontmatter keys, other agents' markers, scripts, and canvas or database files you were not asked about.
- Losing a capability is fine (no web search, no connector). Losing data is not.

## Recovery: how to undo anything

Every change is a git commit, so recovery is mechanical. In order of preference:

1. **Find the commit:** `git log --oneline -20`, or `git log -- "<file>"` for one file.
2. **Undo a whole commit:** `git revert <sha>`. It adds a new commit and rewrites nothing.
3. **Restore one file from before a change:** `git checkout <sha> -- "<path>"`, then commit the restoration.
4. **A file seems gone:** it was probably archived, not deleted. Look in the archive folder and its move log. Moving it back by hand is always fine.
5. **A deleted file:** find the deleting commit with `git log --diff-filter=D --oneline -- "<folder>"`, then read it with `git show <sha>^:"<path>"`.
6. **Uncommitted mess you want to abandon:** for files you created this session and nothing else, delete them. For tracked files, commit the mess with a note in the message and then revert. Never `git reset --hard`.

If recovery itself looks risky, stop. A frozen problem is recoverable. A botched recovery may not be.

## Inline directives (instructions written inside notes)

The user may write instructions to you inside a note. Any line with an @-mention of the agent (`@claude` or your agent's handle; allow typos) is a directive. It runs from the mention to the end of the paragraph.

- **Scope:** content work only. Create, enrich or file notes, research, summarize, draft to a file. A directive can never change the system (rules, scripts, structure). Answer those with "this needs a dry-run proposal".
- **Done-marking:** append directly under the directive line either `> [!tip] Agent: done (YYYY-MM-DD)` plus one line (result and where it lives), or `> [!warning] Agent: need input` plus one line on why.
- A done-callout under a mention means it is handled. Never run it again.
- Never rewrite the user's sentence. Only append below it.

## Agent memory (optional)

If you want agents to remember across sessions, give them one folder inside the vault, with one fact per file and one generated index file. Agents read the index at session start and write new facts there. Keep out anything the vault already records (note contents, git history, these rules). Never delete a memory file. Merge duplicates instead. Because memory lives in the repo, every agent on every machine shares it.

## Protect the user's thinking

- Preserve the user's voice. Improve structure and spelling. Do not flatten their writing into generic prose.
- Keep the parent note whole. Do not split a mixed note into fragments unless asked.
- Raw AI output is not permanent knowledge. Keep it in a clearly labeled folder until the user has reviewed it.
- Be explicit about certainty. Separate source content, interpretation and suggested action. Never present a guess as fact.
