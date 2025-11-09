import re
import csv

# Read the Lua-style file
with open("arcanes.txt", "r", encoding="utf-8") as f:
    content = f.read()

# Split each arcane entry (assumes each arcane starts with ["Arcane Name"] = {)
arcane_entries = re.findall(r'\["(.+?)"\]\s*=\s*\{(.*?)\n\s*\}', content, re.DOTALL)



with open('Arcanes.csv', 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Arcane Name', 'Type', 'MaxRank', 'Rank'])
    # Loop through each arcane entry
    for arcane_name, arcane_body in arcane_entries:

        # Extract Name
        name_match = re.search(r'\bName\b\s*=\s*"(.+?)"', arcane_body)
        name = name_match.group(1)

        # Extract MaxRank
        maxrank_match = re.search(r'MaxRank\s*=\s*(\d+)', arcane_body)
        maxrank = int(maxrank_match.group(1))

        # Extract Type
        type_match = re.search(r'Type\s*=\s*"(.+?)"', arcane_body)
        arcaneType = type_match.group(1)

        #TestPrint
        #print({"Name": name, "Type" : arcaneType ,"MaxRank": maxrank})

        writer.writerow([name,arcaneType,maxrank, 0])