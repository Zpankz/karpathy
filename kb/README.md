# LLM Knowledge Base

A personal knowledge base maintained by an LLM agent, following the [LLM Knowledge Base pattern](https://karpathy.ai/blog/knowledge.html).

## How It Works

Instead of retrieving from raw documents at query time (like RAG), the LLM **incrementally builds and maintains a persistent wiki** — a structured, interlinked collection of markdown files that compounds knowledge over time.

Three layers:

- **`raw/`** — Source documents. Immutable. The LLM reads but never modifies these.
- **`wiki/`** — LLM-generated markdown. Summaries, entities, concepts, analyses. The LLM owns this layer entirely.
- **`CLAUDE.md`** — The schema. Tells the LLM how the wiki is structured and what workflows to follow.

## Quick Start

1. Drop a source document (markdown) into `raw/`
2. Tell the LLM: "Ingest `raw/my-article.md`"
3. The LLM reads it, creates a summary, updates entity/concept pages, and maintains cross-references
4. Browse the wiki in Obsidian (or any markdown viewer)

## Operations

- **Ingest** — Process a new source into the wiki
- **Query** — Ask questions against the accumulated knowledge
- **Lint** — Health-check the wiki for contradictions, orphans, and gaps

## Tools

- `tools/search.py` — Simple keyword search across wiki pages

## Tips

- Open the `kb/` directory as an Obsidian vault for the best browsing experience
- Use Obsidian Web Clipper to capture articles as markdown into `raw/`
- The wiki is just markdown files in git — you get version history for free
