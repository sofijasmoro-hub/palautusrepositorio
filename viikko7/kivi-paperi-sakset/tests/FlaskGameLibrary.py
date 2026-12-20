"""Robot Framework -avainsanat Flask-pelisovelluksen testaamiseen."""

from html.parser import HTMLParser

from web import app


class _ListItemCounter(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = 0

    def handle_starttag(self, tag, attrs):
        if tag == "li":
            self.items += 1


class FlaskGameLibrary:
    """Aja käyttöliittymän HTTP-reitit Flaskin testiasiakkaan läpi."""

    ROBOT_LIBRARY_SCOPE = "TEST SUITE"

    def reset_game_client(self):
        self.client = app.test_client()
        response = self.client.get("/")
        assert response.status_code == 200
        self.page = response.get_data(as_text=True)

    def open_game(self, mode):
        response = self.client.post("/uusi-peli", data={"mode": mode})
        assert response.status_code == 302
        self._load_page()

    def play_round(self, first_move, second_move=None):
        data = {"first_move": first_move}
        if second_move:
            data["second_move"] = second_move
        response = self.client.post("/pelaa", data=data)
        assert response.status_code == 302
        self._load_page()

    def page_should_contain_text(self, expected):
        assert expected in self.page, f"Sivulta ei löytynyt tekstiä: {expected}"

    def game_should_still_be_active(self):
        assert 'name="first_move"' in self.page, "Ottelu ei enää hyväksy siirtoja"

    def history_should_have_rounds(self, expected_count):
        parser = _ListItemCounter()
        parser.feed(self.page)
        actual_count = parser.items
        assert actual_count == int(expected_count), (
            f"Kierroksia listassa {actual_count}, odotettiin {expected_count}"
        )

    def _load_page(self):
        response = self.client.get("/")
        assert response.status_code == 200
        self.page = response.get_data(as_text=True)
