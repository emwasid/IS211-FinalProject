import requests
import sqlite3
import time
from bs4 import BeautifulSoup

CBS_URL = 'https://www.cbssports.com/fantasy/football/stats/'
HEADERS = {'User-Agent': 'Mozilla/5.0 (IS211 Final Project)'}
POSITIONS = ["QB", "RB", "WR", "TE"]

def load_page(url):
    response = requests.get(url, headers=HEADERS, timeout=10)
    if response.status_code != 200:
        print(f'The page did not load because {response.status_code}.')
        return None
    return response.text

def get_decimal(text):
    text = text.strip()
    try:
        return float(text)
    except ValueError:
        return 0.0



def get_players(html, position):
    soup = BeautifulSoup(html, 'html.parser')
    player_list = []

    for table in soup.find_all('table'):
        if "fpts" not in table.get_text().lower():
            continue

        for row in table.find_all('tr'):
            cells = row.find_all('td')
            if len(cells) < 5:
                continue

            name = ""
            for link in cells[0].find_all('a'):
                if "/players/" in link.get('href', ''):
                    name =link.get_text(strip=True)
            if name == '':
                continue

            words = cells[0].get_text(' ', strip=True).split()
            team = words[-1]

            games = int(get_decimal(cells[1].get_text()))
            points = get_decimal(cells[-2].get_text())
            points_per_game = get_decimal(cells[-1].get_text())

            player = {
                'name': name,
                'position': position,
                'team': team,
                'games': games,
                'points': points,
                'points_per_game': points_per_game
            }

            #print(f'{name} ({position}, {team}): {points} points in {games} games ')
            player_list.append(player)

        break # use only first table
    return player_list

def save_players(player_list):
    connection = sqlite3.connect('fantasy.db')
    cursor = connection.cursor()

    cursor.execute('delete from players')

    for player in player_list:
        values = (player['name'], player['position'], player['team'], player['games'], player['points'], player['points_per_game'])
        cursor.execute('insert into players (name, position, team, games, points, points_per_game) values (?, ?, ?, ?, ?, ?)', values)

    connection.commit()
    connection.close()

def start_scraper():
    player_list = []
    for p in POSITIONS:
        html = load_page(f'{CBS_URL}{p}/2026/ytd/stats/ppr/')
        if html is None:
            print("Stopping")
            return

        players = get_players(html, p)
        print(f'{p}: {len(players)} players found')
        player_list.extend(players)

        time.sleep(1)

    if len(player_list) == 0:
        print("No players found, so db was not changed")
        return

    save_players(player_list)
    print(f"Saved {len(player_list)} players to db")

if __name__ == '__main__':
    print('Running the scraper')
    start_scraper()
