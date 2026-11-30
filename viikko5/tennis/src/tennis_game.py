SCORE_NAMES = ["Love", "Fifteen", "Thirty", "Forty"]
DEUCE_THRESHOLD = 3
ENDGAME_THRESHOLD = 4
WINNING_MARGIN = 2


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_points = 0
        self.player2_points = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_points += 1
        else:
            self.player2_points += 1

    def get_score(self):
        if self._is_tie():
            return self._tie_score()
        if self._is_endgame():
            return self._endgame_score()
        return self._normal_score()

    def _is_tie(self):
        return self.player1_points == self.player2_points

    def _is_endgame(self):
        return max(self.player1_points, self.player2_points) >= ENDGAME_THRESHOLD

    def _tie_score(self):
        if self.player1_points >= DEUCE_THRESHOLD:
            return "Deuce"
        return f"{SCORE_NAMES[self.player1_points]}-All"

    def _endgame_score(self):
        leader = self._leading_player()
        if self._point_difference() >= WINNING_MARGIN:
            return f"Win for {leader}"
        return f"Advantage {leader}"

    def _leading_player(self):
        if self.player1_points > self.player2_points:
            return self.player1_name
        return self.player2_name

    def _point_difference(self):
        return abs(self.player1_points - self.player2_points)

    def _normal_score(self):
        player1_score = SCORE_NAMES[self.player1_points]
        player2_score = SCORE_NAMES[self.player2_points]
        return f"{player1_score}-{player2_score}"
