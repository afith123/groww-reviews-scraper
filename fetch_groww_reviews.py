"""Collect the last 12 weeks of public Google Play reviews for Groww into a CSV.

Google Colab:
    pip install google-play-scraper

Then run this file. Usernames are not saved.
"""
import csv
from datetime import datetime, timedelta

from google_play_scraper import Sort, reviews


CUTOFF = datetime.now() - timedelta(weeks=12)
rows, token = [], None

for page in range(300):  # safety limit: 300 x 200 reviews
    batch, token = reviews(
        "com.nextbillion.groww",
        lang="en",
        country="in",
        sort=Sort.NEWEST,
        count=200,
        continuation_token=token,
    )
    if not batch:
        break

    for review in batch:
        text = " ".join((review["content"] or "").split())
        if review["at"] >= CUTOFF and len(text.split()) >= 5:
            rows.append(
                [review["reviewId"], review["at"].date().isoformat(), review["score"], text]
            )

    print(
        f"page {page + 1}: {len(rows)} reviews kept, "
        f"back to {batch[-1]['at'].date()}"
    )
    if batch[-1]["at"] < CUTOFF or token is None or token.token is None:
        break

with open("groww_reviews.csv", "w", newline="", encoding="utf-8") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(["review_id", "date", "rating", "text"])
    writer.writerows(rows)

if rows:
    print(
        f"Saved groww_reviews.csv: {len(rows)} reviews, "
        f"{min(row[1] for row in rows)} to {max(row[1] for row in rows)}"
    )
else:
    print("No reviews collected. Run again in a few minutes.")
