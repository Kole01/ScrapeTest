from bs4 import BeautifulSoup
import requests
import re
import csv

url = 'https://wiki.warframe.com/w/Warframes'
source = requests.get(url).text
soup = BeautifulSoup(source, 'html.parser')

warframes = soup.find('div', {'data-title': 'All '})

warframeNames=[]
with open('Frames.csv', 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Warframe Name', 'Owned', 'Mastered', 'Helminth'])

    for count, row in enumerate(warframes.find_all('a')):
        if count % 2 == 0:
            warframeNames += row
    
    warframeNames.sort()
    for name in warframeNames:
        if 'Prime' in name:
            writer.writerow([name, False, False, 'Prime'])
        else: 
            writer.writerow([name, False, False, False])