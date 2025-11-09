from bs4 import BeautifulSoup
import requests
import csv

source = requests.get('https://wiki.warframe.com/w/Weapons').text
soup = BeautifulSoup(source, 'html.parser')

file = open('PrimaryWeapons.txt', 'w')
#csv_file = open('PrimaryWeapons.csv','w')
#csv_writer = csv.writer(csv_file)
#csv_writer.writerow(['Primary Weapon', 'Secondary Weapon', 'Melee Weapon', 'Archwing','Robotic','Modular'])

PrimaryWeapons = soup.find('div', {'data-title' : 'Primary'})
SecondaryWeapons = soup.find('div', {'data-title' : 'Secondary'})
MeleeWeapons = soup.find('div', {'data-title' : 'Melee'})
ArhcwingWeapons = soup.find('div', {'data-title' : 'Archwing'})
RoboticWeapons = soup.find('div', {'data-title' : 'Robotic'})
ModularWeapons = soup.find('div', {'data-title' : 'Modular'})
#print(PrimaryWeapons.prettify())
#PrimaryWeaponClass = PrimaryWeapons.a.text
#print(PrimaryWeaponClass)
#PrimaryWeaponFire = PrimaryWeapons.td.text
#print(PrimaryWeaponFire)
with open('PrimaryWeapons.txt', 'a'):


    for tableRow in PrimaryWeapons.find_all('tr'):
        if(tableRow.th):
            print(tableRow.th.text)
            file.write(tableRow.th.text)
            file.write('\n')
        if(tableRow.td):
            print('\t' + tableRow.td.text)
            file.write('\t' + tableRow.td.text)
            file.write('\n')
        if(tableRow.find_all('span')):
            for span in tableRow.find_all('a'):
                print('\t\t'+ span.text)
                file.write('\t\t'+ span.text)
                file.write('\n')
    