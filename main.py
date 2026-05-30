from api_client import SportsApiClient
from analyzer import MatchAnalyzer

def main():
    client = SportsApiClient("https://api.sport.com")
    matches = client.fetch_upcoming_matches()
    
    analyzer = MatchAnalyzer(matches)
    value_bets = analyzer.find_value_bets(2.0)
    
    print("--- Value Bets ---")
    for bet in value_bets:
        fav = bet.get_favorite()
        print(bet.home_team.name + " vs " + bet.away_team.name + " | Fav: " + fav.name)

if __name__ == "__main__":
    main()