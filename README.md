# fernwood-monorepo

Fernwood Studios runs a small woodworking school. Everything lives here: the booking API and the background worker (Python), the shared helpers and the UI widgets (Node), and the docs.

Every pull request currently runs every test in the repository, which takes about 25 minutes, and people have stopped reading the results. The plan: work out which packages a change touches, run only those (and whatever depends on them), and skip the rest.
