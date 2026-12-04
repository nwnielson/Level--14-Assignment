import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from teamSeason import TeamSeason

# Begin on the first page of the website.
current_url = "https://www.scrapethissite.com/pages/forms/"

# Empty list to store the teams in
teams = []

# Keeps track of page #
page_number = 1

# Loops as long as there are remaining pages to scrape
while current_url is not None:
    
    print(f"Scraping page {page_number}...")
    
    # Request the site, and error out if not available
    response = requests.get(current_url, timeout = 10)
    response.raise_for_status()
    
    # Convert the HTML into a searchable Beautiful Soup object
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Find all the teams on the current page
    team_rows = soup.select("table.table tr.team")
    
    # Loops through the rows and scrapes data
    for team_row in team_rows:
        # Find the team name, year, wins, losses, OT losses, goals for, and goals against
        name = team_row.select_one("td.name").get_text(strip=True)
        year = int(team_row.select_one("td.year").get_text(strip=True))
        wins = int(team_row.select_one("td.wins").get_text(strip=True))
        losses = int(team_row.select_one("td.losses").get_text(strip=True))
        
        ot_losses_text = team_row.select_one("td.ot-losses").get_text(strip=True)
        if ot_losses_text:
            ot_losses = int(ot_losses_text)
        else:
            ot_losses = 0
        
        win_percentage = float(team_row.select_one("td.pct").get_text(strip=True))
        goals_for = int(team_row.select_one("td.gf").get_text(strip=True))
        goals_against = int(team_row.select_one("td.ga").get_text(strip=True))
        
        team = TeamSeason(name, year, wins, losses, ot_losses, win_percentage, goals_for, goals_against)
        teams.append(team)
        
    # Look for the Next link on the current page.
    next_link = soup.select_one("a[aria-label='Next']")
    
    # If a Next link exists, prepare to visit it.
    if next_link:
        current_url = urljoin(current_url, next_link["href"])
        page_number += 1
        
    # If there is no Next link, scraping is complete.
    else:
        current_url = None

# Create dictionary for the team objects
team_data = []

for team in teams:
    team_data.append(
        team.to_dictionary()
    )
    
# Create a Pandas DataFrame.
teams_df = pd.DataFrame(team_data)


# Save all team seasons to a CSV file.
teams_df.to_csv(
    "hockey_team_statistics.csv",
    index=False
)