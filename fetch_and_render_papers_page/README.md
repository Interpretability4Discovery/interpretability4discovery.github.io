# Fetch and render the Presented Papers page

- `fetch_accepted.py`: fetches the accepted papers from OpenReview (read-only) and saves them to a JSON file.
- `render_papers.py`: splits the papers into two poster sessions (spotlights first) and writes `papers.html`.

Run from the repo root (keep the JSON outside the repo):

```
OPENREVIEW_USERNAME=<username> OPENREVIEW_PASSWORD=<password> python3 -I fetch_and_render_papers_page/fetch_accepted.py /path/outside/repo/accepted.json
python3 -I fetch_and_render_papers_page/render_papers.py /path/outside/repo/accepted.json .
```
