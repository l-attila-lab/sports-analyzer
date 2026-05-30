class Team:
    def __init__(self, name, form_rating):
        self.name = name
        self.form_rating = form_rating

class Match:
    def __init__(self, home_team, away_team, odds_home, odds_draw, odds_away):
        self.home_team = home_team
        self.away_team = away_team
        self.odds_home = odds_home
        self.odds_draw = odds_draw
        self.odds_away = odds_away

    def get_favorite(self):
        if self.odds_home < self.odds_away:
            return self.home_team
        return self.away_team