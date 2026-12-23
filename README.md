# Reddit Scraper: export Reddit comments to CSV with Python

Export Reddit posts and their nested comments to a CSV file, one row per comment. No Reddit account or Reddit API key needed.

This is example code for **[Reddit Scraper on Apify](https://apify.com/fascinating_sphere/reddit-scraper)**, a hosted Reddit API alternative that I built. The scraper itself runs on Apify and costs **$0.01 per URL**, with a post's comments included. URLs that fail aren't charged.

## Quick start

You need Python 3.11 or newer and an [Apify](https://apify.com) account.

```bash
pip install "apify-client>=3"
export APIFY_TOKEN="your-token"
python reddit_to_csv.py "https://www.reddit.com/r/IAmA/comments/z1c9z/" -o comments.csv
```

You can pass several post URLs at once.

| Option | What it does |
|---|---|
| `-o`, `--output` | CSV file to write (default `comments.csv`) |
| `--depth` | Levels of nested replies to keep, 0–50 (default 10) |

## CSV columns

`post_id`, `post_title`, `id`, `parent_id`, `depth`, `author`, `score`, `created_utc`, `status`, `permalink`, `body`

Use `parent_id` to rebuild the reply tree. `status` is `live`, `deleted`, `removed` or `collapsed`.

## What else Reddit Scraper returns

- **Reddit users:** karma, account age, and recent posts and comments
- **Subreddits:** subscribers, description, rules and hot posts
- **Formats:** JSON, CSV or Excel, from the Apify website or API

## Use cases

Market research, sentiment analysis, brand and product research, academic research, and datasets for LLM or RAG projects.

## Limits

- Very large threads come back partially. On Barack Obama's AMA, the scraper returned 479 of 22,711 comments. The script prints both numbers for each post.
- There's no keyword search. You provide the URLs.
- Private, quarantined and banned communities can't be scraped.

Only collect what you need, and check Reddit's terms and privacy laws such as GDPR before storing or publishing people's comments.

## Learn more

- [Step-by-step tutorial: export a Reddit thread with nested comments to CSV](https://dev.to/shantanu_jain/how-to-export-a-reddit-thread-with-nested-comments-to-csv-python-1ien)
- [Reddit Scraper on the Apify Store](https://apify.com/fascinating_sphere/reddit-scraper)
- [Report a problem or request a field](https://apify.com/fascinating_sphere/reddit-scraper/issues)
