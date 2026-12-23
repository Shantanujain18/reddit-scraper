"""Export Reddit threads to CSV, one row per comment.

Usage: python reddit_to_csv.py URL [URL ...] [-o comments.csv]
Needs an Apify API token in the APIFY_TOKEN environment variable.
"""
import argparse
import csv
import os
import sys

from apify_client import ApifyClient

ACTOR = "fascinating_sphere/reddit-scraper"
FIELDS = ["post_id", "post_title", "id", "parent_id", "depth", "author",
          "score", "created_utc", "status", "permalink", "body"]


def flatten(comments, parent_id=None):
    """Yield every comment in a nested tree, parents before replies."""
    for c in comments:
        yield {**{k: c.get(k) for k in FIELDS}, "parent_id": parent_id}
        yield from flatten(c.get("replies") or [], c.get("id"))


def main():
    ap = argparse.ArgumentParser(description="Export Reddit threads to CSV.")
    ap.add_argument("urls", nargs="+", help="Reddit post URLs ($0.01 each)")
    ap.add_argument("-o", "--output", default="comments.csv")
    ap.add_argument("--depth", type=int, default=10, help="reply levels to keep, 0-50")
    args = ap.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set the APIFY_TOKEN environment variable first.")

    client = ApifyClient(token)
    run = client.actor(ACTOR).call(run_input={
        "startUrls": [{"url": u} for u in args.urls],
        "commentsDepth": args.depth,
    })
    if run is None:
        sys.exit("The run did not start.")

    count = 0
    with open(args.output, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for item in client.dataset(run.default_dataset_id).iterate_items():
            if item.get("type") != "post":
                print(f"Skipped {item.get('url')}: not a post")
                continue
            for row in flatten(item.get("comments") or []):
                row["post_id"], row["post_title"] = item.get("id"), item.get("title")
                writer.writerow(row)
                count += 1
            print(f"{item.get('title')}: {item.get('comment_count')} of "
                  f"{item.get('num_comments')} comments")
    print(f"Wrote {count} comments to {args.output}")


if __name__ == "__main__":
    main()
