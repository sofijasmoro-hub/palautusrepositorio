from matchers import All, And, Not, Or, PlaysIn, HasAtLeast, HasFewerThan


class QueryBuilder:
    def __init__(self, matcher=None):
        self._matcher = matcher if matcher else All()

    def _with(self, matcher):
        return QueryBuilder(And(self._matcher, matcher))

    def plays_in(self, team):
        return self._with(PlaysIn(team))

    def has_at_least(self, value, attr):
        return self._with(HasAtLeast(value, attr))

    def has_fewer_than(self, value, attr):
        return self._with(HasFewerThan(value, attr))

    def and_query(self, query):
        return self._with(query.build())

    def not_(self):
        return QueryBuilder(Not(self._matcher))

    def one_of(self, *queries):
        return self._with(Or(*[query.build() for query in queries]))

    def build(self):
        return self._matcher
