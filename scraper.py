import requests
from bs4 import BeautifulSoup
import csv

# Example: scrape top movies from IMDb (limited to demonstration due to website restrictions)
url = 'https://www.imdb.com/chart/top/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
movies_list = []
for row in soup.select('tbody.lister-list tr')[:10]:
    title = row.find('td', class_='titleColumn').a.text
    rating = row.find('strong').text
    genre = 'N/A'
    movies_list.append([title, rating, genre])

with open('scraped_movies.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Title','Rating','Genre'])
    writer.writerows(movies_list)
print('Scraping complete. Data saved to scraped_movies.csv.')
