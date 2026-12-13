# Groww Google Play Review Collector

This script collects up to the last 12 weeks of public Groww reviews from Google
Play and writes them to `groww_reviews.csv`.

## Run in Google Colab

1. Open [Google Colab](https://colab.research.google.com/).
2. Install the scraper:

   ```python
   !pip install google-play-scraper
   ```

3. Upload `fetch_groww_reviews.py` to the Colab session.
4. Run:

   ```python
   %run fetch_groww_reviews.py
   ```

The script saves `groww_reviews.csv` in the Colab working directory. Only review
IDs, dates, ratings, and review text are saved; usernames are not included.
