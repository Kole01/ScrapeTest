from bs4 import BeautifulSoup
import requests
import re
import csv


def clean_text(text):
    text = text or ""
    text = text.replace(u'\xa0', ' ')  # non-breaking space
    text = re.sub(r'\s+', ' ', text)   # collapse whitespace
    return text.strip()

url = 'https://wiki.warframe.com/w/Sentinel'
source = requests.get(url).text
soup = BeautifulSoup(source, 'html.parser')
sentinels = soup.find('div', {'data-title': 'Base Stats'})


with open('Sentinels.csv', 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Sentinel Name', 'Owned', 'Mastered'])

    for count, row in enumerate(sentinels.find_all('td')):
        if count%8==0:
            for anotherCount, sentinelName in enumerate(row.find_all('a')):
                if anotherCount % 2 == 1:
                    writer.writerow([clean_text(sentinelName.get_text()), False, False])
        