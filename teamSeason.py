class TeamSeason:
    
    diff = 0
    
    def __init__(
        self,
        team_name,
        year,
        wins,
        losses,
        overtime_losses,
        win_percentage,
        goals_for,
        goals_against
    ):
        
        self.team_name = team_name
        self.year = year
        self.wins = wins
        self.losses = losses
        self.overtime_losses = overtime_losses
        self.win_percentage = win_percentage
        self.goals_for = goals_for
        self.goals_against = goals_against
        
        self.diff = self.get_win_differential(wins, losses)
    
    
    def get_win_differential(self, num_of_wins, num_of_losses):
        return num_of_wins - num_of_losses
    
    
    def find_winning_record(self, wins, losses):
        if wins > losses: 
            return True
        else: 
            return False
        
        
    def to_dictionary(self):
        return {
            "Team Name": self.team_name,
            "Year": self.year,
            "Wins": self.wins,
            "Losses": self.losses,
            "Overtime Losses": self.overtime_losses,
            "Win Percentage": self.win_percentage,
            "Goals For": self.goals_for,
            "Goals Against": self.goals_against,
            "Win Differential": self.diff,
            "Winning Record": self.find_winning_record(self.wins, self.losses)
        }