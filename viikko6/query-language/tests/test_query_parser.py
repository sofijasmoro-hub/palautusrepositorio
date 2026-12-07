import unittest

from player import Player
from query_parser import parse


class QueryParserTest(unittest.TestCase):
    def setUp(self):
        self.nyr_player = Player("NYR player", "NYR", 15, 4)
        self.other_player = Player("Other player", "BOS", 8, 2)

    def test_parses_team_and_numeric_conditions(self):
        matcher = parse("team = NYR and goals >= 10 and goals < 20")

        self.assertTrue(matcher.test(self.nyr_player))
        self.assertFalse(matcher.test(self.other_player))

    def test_parses_not_condition(self):
        matcher = parse("not team = NYR")

        self.assertFalse(matcher.test(self.nyr_player))
        self.assertTrue(matcher.test(self.other_player))

    def test_and_has_higher_precedence_than_or(self):
        matcher = parse("team = NYR or team = BOS and goals >= 10")

        self.assertTrue(matcher.test(self.nyr_player))
        self.assertFalse(matcher.test(self.other_player))

    def test_not_binds_to_the_following_condition(self):
        matcher = parse("not team = NYR or goals >= 10 and goals < 20")

        self.assertTrue(matcher.test(self.nyr_player))
        self.assertTrue(matcher.test(self.other_player))

    def test_rejects_invalid_queries(self):
        invalid_queries = (
            "",
            "team =",
            "goals = 10",
            "team NYR",
            "team = NYR xor goals >= 10",
            "goals >= 10 and",
            "goals > 10",
        )

        for query in invalid_queries:
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)


if __name__ == "__main__":
    unittest.main()
