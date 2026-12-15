# Contributing

Thanks for looking. This is a curated list of MCP servers for construction software and data. Add one by sending a
pull request that adds a single row to `sources/servers.csv`, or by opening the
[new entry form](../../issues/new?template=suggest_server.md). Licence, language and last commit are read from the
GitHub API, so you only supply the entry and an honest caveat.

## What gets in

- **Open source or source-available MCP servers** that connect an AI assistant to construction software or data:
  BIM and CAD, project management, scheduling, estimating, codes and safety.
- **A real repository.** It must contain the server it describes, with a README, not only a link to a download or a product page. An empty repository or a one-line stub is not listed.
- **A caveat you would say to a colleague.** What is it *not* good for? What catches people out: age, licence,
  scope, language, what runs locally?
- **Say if you work on it.** Entries by their authors are welcome and are labelled.

## What does not

- Repositories that exist to sell or redirect downloads of commercial software.
- Servers with no code, no README, or that only wrap a generic database or web search.
- Claims with no way to check them. If a project publishes tool counts or capabilities, say they are the author's own.

## Rows

`name,kind,url,category,what_it_does,caveat`. Use `github` for a repository and `link` for a specification, registry or vendor documentation page (including the docs of a vendor's hosted server that has no public repository). Do not edit the generated table in `README.md`: run `python3 scripts/refresh.py` (set `GITHUB_TOKEN` to
avoid rate limits), then `python3 scripts/validate.py`, and commit the results.

## House rules

- **Honest over impressive.** Say what is untested or approximate.
- **No confidential material.** No real project, client or price data in examples.
- **Licence.** By contributing you agree your work is released under this repository's licence (see `LICENSE`).

See also the [code of conduct](CODE_OF_CONDUCT.md).
