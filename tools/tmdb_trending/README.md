# TMDb Trending Scraper

Edit [tmdb_config.json](/c:/Users/somay/OneDrive/Desktop/MB-Dock+Tera/movie_platform/tools/tmdb_trending/tmdb_config.json) and set:

- `"preference": "today"` for Trending Today
- `"preference": "week"` for Trending This Week

Run:

```powershell
py -3 .\tools\tmdb_trending\tmdb_trending.py
```

The script prints JSON with each item's rank, title, media type, TMDb score, date, and URL.
