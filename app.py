import requests
from bs4 import BeautifulSoup

def decodemessage (url):
    response = requests.get(url)
    soup = BeautifulSoup (response.content, 'html.parser')

    rows = soup.find_all('tr')
    table_data = []

    for row in rows:
        columns = row.find_all ('td')
        column_data = [col.text.strip () for col in columns]
        if column_data:
           table_data.append (column_data)

        positions = {}
        for line in table_data[1:]:
            if len (line) == 3 and line[0].isdigit () and line[2].isdigit():
               x, char, y = int (line[0]), line[1], int(line[2])
               positions[x, y] = char

        max_x = max(x for x, y in positions.keys())
        max_y = max(y for x, y in positions.keys())

        grid = [[ ' ' for _ in range (max_x + 1)] for _ in range (max_y + 1)]

        for (x, y), char in positions.items():
             grid[max_y - y][x] = char
        # print grid 
        for row in grid:
             print (''.join(row))

