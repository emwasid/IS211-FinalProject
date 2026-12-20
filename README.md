# IS211-FinalProject

IS 211 Final Project (custom option) by Mohammed Wasid

## What it does

I created this Flask Web app that shows the top fantasy football players for the 2026 NFL season. 
Also a scraper pulls the stats for the top 100 QBs, RBs, WRs and TEs from CBS Sports and saves them in a SQLite database.
After logging in, you can see the Top 10 players overall, the Top 10 at each position, and a My Team page.
The My Team page is where you can pick the players on your own fantasy team.
Your players are highlighted yellow on the Top 10 pages.
My Team also adds up your team's total points.

## Steps to Run:

1. Install packages: "pip install flask requests beautifulsoup4"
2. Run 'python app.py' and open http://127.0.0.1:5000
3. Log in with username 'league_manager@email.com' and password 'password'

I already added fantasy.db in the repo with the stats in it. The app works right now.

## Steps on how to get new stats
1. 'python init_db.py' makes the empty tables. Only run it the first time because it also clears My Team.
2. 'python scraper.py' this pulls the newest stats from CBS Sports and replaces old data.

## How does this work?

- **scraper.py** uses requests to download the CBS Sports Fantasy stats page for each position (QB, RB, WR, TE) and BeautifulSoup to read the stats table. 
For each row it gets the player's name from the link, the team from the end of the player cell, 
games played from the 2nd column, and fantasy points and points per game from the last 2 columns. 
get_decimal() turns the text into numbers, and a dash (no stat) becomes a 0. 
save_players() function deletes the old rows in the players table and inserts the new ones. 
I made it wait 1 second between pages so it doesn't hit CBS Sports too fast.
- **app.py** is the Flask app. Every page checks and makes sure you are logged in first (using session). 
The Top 10 pages use SQL to do the ranking ('order by points desc limit 10', 
also 'where position = ?' for one position). 
The My Team page uses a join to match the names on my team with their stats.
- **tests.py** is my test file. 
It has unit tests (unittest, like my Week 6 tests): get_decimal() should turn text into numbers 
and a dash into a 0, and get_players() should give an empty list for a page with no stats table. 
This does not need an internet connection. 
This can be run using 'python tests.py'.

## The Database

fantasy.db has 2 tables (schema.sql)

- **players**: id, name, position, team, games, points, points_per_game. 
One row for each player scraped from CBS Sports.
- **my_team**: id, player_name. One row for each player on my fantasy team.

my_team saves the player's name instead of the id. 
The players table gets emptied and filled again every time the scraper runs, 
so the ids change, but the names stay the same. 
The My Team page joins the 2 tables with 'my_team.player_name = players.name'.

## All of my files
- app.py: the Flask app
- scraper.py: scrapes CBS Sports and saves the players
- init_db.py and schema.sql together make the database
- tests.py: unit tests for the scraper
- templates/: login.html, top10.html and my_team.html
- fantasy.db: the database with the 2026 stats

## Data Source

CBS Sports Fantasy Football stats, 2026 season so far with PPR scoring.
The scraper reads 4 pages, one for each position:

- QB: https://www.cbssports.com/fantasy/football/stats/QB/2026/ytd/stats/ppr/
- RB: https://www.cbssports.com/fantasy/football/stats/RB/2026/ytd/stats/ppr/
- WR: https://www.cbssports.com/fantasy/football/stats/WR/2026/ytd/stats/ppr/
- TE: https://www.cbssports.com/fantasy/football/stats/TE/2026/ytd/stats/ppr/

## Why I made this

I picked a fantasy football app because I love football, and I would like to use it for my own league 
or even just to look at rankings in general. 
The hardest part was probably the scraping. 
Getting the scraper to find the right table and pull the right cells from each row took the most work. 
If I had more time, I would try to connect this to my own fantasy league. 
That may be possible with a public league, but my league is private, so I would need to figure out how to log in to it first. 
I might also add some CSS and make it look nicer.
