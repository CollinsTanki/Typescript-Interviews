import requests
from bs4 import BeautifulSoup


def decode_message(url):

    # Fetch webpage
    response = requests.get(url)

    # Parse HTML
    soup = BeautifulSoup(response.content, "html.parser")

    # Find all rows
    rows = soup.find_all("tr")

    # Store table data
    table_data = []

    # Extract columns
    for row in rows:

        columns = row.find_all("td")

        column_data = [col.text.strip() for col in columns]

        if column_data:
            table_data.append(column_data)

    # Store coordinates
    positions = {}

    # Process table data
    for line in table_data[1:]:

        if (
            len(line) == 3
            and line[0].isdigit()
            and line[2].isdigit()
        ):

            x = int(line[0])
            char = line[1]
            y = int(line[2])

            positions[(x, y)] = char

    # Validate positions
    if not positions:
        print("No valid data found.")
        return

    # Find grid size
    max_x = max(x for x, y in positions.keys())
    max_y = max(y for x, y in positions.keys())

    # Create empty grid
    grid = [
        [' ' for _ in range(max_x + 1)]
        for _ in range(max_y + 1)
    ]

    # Fill grid
    for (x, y), char in positions.items():
        grid[max_y - y][x] = char

    # Print decoded message
    print("\nDecoded Message:\n")

    for row in grid:
        print(''.join(row))


# Google Docs published URL
url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"

decode_message(url)