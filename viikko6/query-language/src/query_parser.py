import re

from query_builder import QueryBuilder


_TOKEN_PATTERN = re.compile(
    r"(?P<whitespace>\s+)|(?P<operator>>=|[=<])|(?P<number>-?\d+)"
    r"|(?P<identifier>[A-Za-z_][A-Za-z0-9_]*)|(?P<invalid>\S)"
)


class _Parser:
    def __init__(self, query):
        self._tokens = self._tokenize(query)
        self._position = 0

    def _tokenize(self, query):
        tokens = []
        position = 0

        while position < len(query):
            match = _TOKEN_PATTERN.match(query, position)
            if match is None:
                raise ValueError(f"Invalid query near {query[position:]!r}")

            position = match.end()
            kind = match.lastgroup
            if kind == "whitespace":
                continue
            if kind == "invalid":
                raise ValueError(f"Invalid token {match.group()!r}")
            tokens.append((kind, match.group()))

        return tokens

    def _peek(self, value=None):
        if self._position >= len(self._tokens):
            return False
        if value is None:
            return True
        return self._tokens[self._position] == ("identifier", value)

    def _consume(self, kind=None, value=None):
        if not self._peek():
            raise ValueError("Unexpected end of query")

        token = self._tokens[self._position]
        if kind is not None and token[0] != kind:
            raise ValueError(f"Expected {kind}, got {token[1]!r}")
        if value is not None and token[1] != value:
            raise ValueError(f"Expected {value!r}, got {token[1]!r}")

        self._position += 1
        return token[1]

    def parse(self):
        if not self._tokens:
            raise ValueError("Query cannot be empty")

        result = self._parse_or()
        if self._peek():
            raise ValueError(f"Unexpected token {self._tokens[self._position][1]!r}")
        return result.build()

    def _parse_or(self):
        branches = [self._parse_and()]
        while self._peek("or"):
            self._consume("identifier", "or")
            branches.append(self._parse_and())

        if len(branches) == 1:
            return branches[0]
        return QueryBuilder().one_of(*branches)

    def _parse_and(self):
        result = self._parse_not()
        while self._peek("and"):
            self._consume("identifier", "and")
            result = result.and_query(self._parse_not())
        return result

    def _parse_not(self):
        if self._peek("not"):
            self._consume("identifier", "not")
            return self._parse_not().not_()
        return self._parse_condition()

    def _parse_condition(self):
        attribute = self._consume("identifier")
        operator = self._consume("operator")

        if attribute == "team" and operator == "=":
            team = self._consume("identifier")
            return QueryBuilder().plays_in(team)

        if attribute != "team" and operator in (">=", "<"):
            value = int(self._consume("number"))
            if operator == ">=":
                return QueryBuilder().has_at_least(value, attribute)
            return QueryBuilder().has_fewer_than(value, attribute)

        raise ValueError(f"Unsupported condition: {attribute} {operator}")


def parse(query):
    """Build a matcher from a query string."""
    if not isinstance(query, str):
        raise ValueError("Query must be a string")
    return _Parser(query).parse()
