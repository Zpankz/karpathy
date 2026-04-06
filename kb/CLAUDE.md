# Knowledge Base Schema

This file defines the structure, conventions, and workflows for maintaining this LLM-powered knowledge base. It is the primary configuration document — read it at the start of every session.

## Directory Structure

```
kb/
├── CLAUDE.md          # This file — schema and conventions
├── raw/               # Source documents (immutable, never modified by LLM)
│   ├── assets/        # Images and attachments referenced by sources
│   └── *.md           # Source documents (articles, notes, transcripts, etc.)
├── wiki/              # LLM-maintained wiki (all files created/updated by LLM)
│   ├── index.md       # Master index of all wiki pages
│   ├── log.md         # Chronological log of all operations
│   ├── overview.md    # High-level overview and synthesis
│   ├── sources/       # One summary page per ingested source
│   ├── entities/      # Pages for people, organizations, tools, projects
│   ├── concepts/      # Pages for ideas, theories, patterns, methods
│   └── analyses/      # Query results, comparisons, deep dives filed for reuse
└── tools/             # Optional CLI tools and scripts
```

## File Conventions

### Frontmatter

Every wiki page MUST include YAML frontmatter:

```yaml
---
title: "Page Title"
type: source | entity | concept | analysis | overview
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: [tag1, tag2]
sources: [source-filename-1, source-filename-2]  # which raw sources informed this page
---
```

### Cross-References

Use standard markdown links with relative paths: `[Page Title](../entities/page-name.md)`.

When referencing other wiki pages, always use the relative path from the current file. This ensures links work in Obsidian and any markdown viewer.

### File Naming

- All lowercase, hyphens for spaces: `machine-learning.md`, `andrej-karpathy.md`
- Source summaries mirror the raw source filename: if the source is `raw/attention-is-all-you-need.md`, the summary is `wiki/sources/attention-is-all-you-need.md`
- Keep filenames short but descriptive

### Page Structure

Each page type has a standard structure:

**Source summary** (`wiki/sources/`):
- Frontmatter
- `## Summary` — 3-5 paragraph summary of the source
- `## Key Points` — bullet list of main takeaways
- `## Connections` — how this source relates to existing wiki content
- `## Quotes` — notable direct quotes (with context)

**Entity page** (`wiki/entities/`):
- Frontmatter
- Opening paragraph defining the entity
- `## Key Facts` — structured facts
- `## Relevance` — why this entity matters in context
- `## Sources` — which sources mention this entity

**Concept page** (`wiki/concepts/`):
- Frontmatter
- Opening paragraph defining the concept
- `## Details` — deeper explanation
- `## Related Concepts` — links to other concept pages
- `## Sources` — which sources discuss this concept

**Analysis page** (`wiki/analyses/`):
- Frontmatter
- `## Question` — what prompted this analysis
- `## Analysis` — the actual content
- `## Sources Used` — which wiki pages informed the answer

## Workflows

### Ingest

When the user adds a new source to `raw/` and asks to ingest it:

1. **Read** the source document fully
2. **Discuss** key takeaways with the user — ask what to emphasize
3. **Create** a source summary page in `wiki/sources/`
4. **Create or update** entity pages in `wiki/entities/` for people, orgs, tools mentioned
5. **Create or update** concept pages in `wiki/concepts/` for key ideas
6. **Update** `wiki/overview.md` if the source changes the big picture
7. **Update** `wiki/index.md` with entries for all new/modified pages
8. **Append** to `wiki/log.md` with a summary of what was done
9. **Flag contradictions** — if the new source contradicts existing wiki content, note it explicitly on the relevant pages and in the log

### Query

When the user asks a question:

1. **Read** `wiki/index.md` to identify relevant pages
2. **Read** the relevant wiki pages
3. **Synthesize** an answer with citations to wiki pages
4. **Optionally file** the answer as a new analysis page in `wiki/analyses/` if the user agrees it's worth keeping
5. **Update** `wiki/index.md` and `wiki/log.md` if a new page was created

### Lint

When the user asks to health-check the wiki:

1. **Check for contradictions** between pages
2. **Find orphan pages** — pages with no inbound links
3. **Find missing pages** — concepts or entities mentioned but lacking their own page
4. **Check for stale content** — claims that newer sources may have superseded
5. **Suggest** new questions to investigate or sources to add
6. **Report** findings and fix what can be fixed automatically

## Log Format

Each log entry follows this format for parseability:

```markdown
## [YYYY-MM-DD] operation | Subject

Brief description of what was done.

Pages created: [list]
Pages updated: [list]
```

Operations: `ingest`, `query`, `lint`, `update`, `reorganize`

## Guidelines

- **Never modify files in `raw/`** — sources are immutable
- **Always update the index and log** after any wiki change
- **Prefer updating existing pages** over creating new ones when the content overlaps
- **Flag uncertainty** — if something is unclear or contradictory, say so explicitly
- **Keep pages focused** — one entity/concept per page, split if a page grows too large
- **Maintain cross-references** — when updating a page, check if other pages should link to it
- **Use consistent terminology** — if the wiki calls something "transformer architecture", don't start calling it "transformer model" on a new page without noting the equivalence
