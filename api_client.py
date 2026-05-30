from models import Match, Team

class SportsApiClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def fetch_upcoming_matches(self):
        # TODO: kesobb atirni valodi api hivasra
        matches = []
        matches.append(Match(Team("Real Madrid", 85), Team("Barcelona", 82), 2.10, 3.40, 3.20))
        matches.append(Match(Team("Manchester City", 92), Team("Arsenal", 88), 1.85, 3.60, 4.10))
        
        return matches