# IMDb Movie Ratings Scraper

This project includes a simple web scraper written in **Python** using **BeautifulSoup** and **Requests** to extract the top movie titles and ratings from IMDb. Note: Scraping IMDb is subject to the website's terms and restrictions; this script is provided for educational purposes.

## Files

- `scraper.py` — Python script that requests the IMDb Top 250 page, parses the HTML, and writes the first 10 movie titles and ratings to `scraped_movies.csv`.
- `movies.csv` — Example dataset with a few movie titles, ratings and genres (for demonstration and offline analysis).

## How to run

```
python scraper.py
```

## Next Steps

- Extend the scraper to capture genres and additional metadata.
- Analyze the scraped data to find correlations between genres and ratings.

