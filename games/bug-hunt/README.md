# Bug hunt

A one-page browser game. Each round shows a short Python function and its spec, and you click the line that breaks the spec. Eight rounds, three misses allowed; every bug you catch is pinned into a specimen tray.

Open `index.html` in a browser. No build step, no dependencies (it loads two Google Fonts and falls back to system fonts without them).

The bugs are the kinds the `task-reviewer` agent is tested on in `evals/`.
