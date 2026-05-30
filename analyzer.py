class MatchAnalyzer:
    def __init__(self, matches):
        self.matches = matches

    def find_value_bets(self, threshold):
        value_bets = []
        
        for match in self.matches:
            favorite_odds = match.odds_home
            if match.odds_away < favorite_odds:
                favorite_odds = match.odds_away
                
            if favorite_odds >= threshold:
                value_bets.append(match)
                
        return value_bets