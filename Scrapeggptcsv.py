from bs4 import BeautifulSoup
import requests
import re
import csv

url = 'https://wiki.warframe.com/w/Weapons'
source = requests.get(url).text
soup = BeautifulSoup(source, 'html.parser')

# Locate the weapon sections
sections = {
    'Primary': soup.find('div', {'data-title': 'Primary'}),
    'Secondary': soup.find('div', {'data-title': 'Secondary'}),
    'Melee': soup.find('div', {'data-title': 'Melee'}),
    'Archwing': soup.find('div', {'data-title': 'Archwing'}),
    'Robotic': soup.find('div', {'data-title': 'Robotic'}),
    'Modular': soup.find('div', {'data-title': 'Modular'})
}

def clean_text(text):
    text = text or ""
    text = text.replace(u'\xa0', ' ')  # non-breaking space
    text = re.sub(r'\s+', ' ', text)   # collapse whitespace
    return text.strip()

with open('Weapons.csv', 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Category', 'Type', 'FireMode', 'Name', 'Owned', 'Mastered'])

    for category, section in sections.items():
        if section is None:
            continue

        last_type = ""  # store the last non-empty type

        for row in section.find_all('tr'):
            th_text = clean_text(row.th.get_text()) if row.th else ""
            td_text = clean_text(row.td.get_text()) if row.td else ""

            # Use previous type if none in this row
            weapon_type = th_text if th_text else last_type
            if th_text:
                last_type = th_text

          
            # Write any weapon links
            for a_tag in row.find_all('a'):
                weapon = clean_text(a_tag.get_text())
                if weapon and weapon != th_text and weapon != td_text:
                    writer.writerow([category, weapon_type, td_text, weapon, False, False])
