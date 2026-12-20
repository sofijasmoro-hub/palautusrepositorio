"""Flask-käyttöliittymä kivi-paperi-sakset-pelille."""

from contextlib import redirect_stdout
from io import StringIO
from threading import Lock
from uuid import uuid4

from flask import Flask, redirect, render_template_string, request, session, url_for

from kivi_paperi_sakset import SALLITUT_SIIRROT
from pelitehdas import luo_peli
from tuomari import Tuomari

VOITTOIHIN = 3
VOITTOJOHTO = 2
SIIRTOJEN_NIMET = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}
PELIMUODOT = {
    "a": "Ihminen vastaan ihminen",
    "b": "Ihminen vastaan tekoäly",
    "c": "Ihminen vastaan parannettu tekoäly",
}

app = Flask(__name__)
app.secret_key = "kivi-paperi-sakset-web-session"
pelit = {}
pelit_lukko = Lock()

SIVU = """
<!doctype html>
<html lang="fi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Kivi, paperi, sakset</title>
  <style>
    :root { color-scheme: light; font-family: system-ui, sans-serif; }
    body { margin: 0; min-height: 100vh; display: grid; place-items: center;
      background: #f3f5f9; color: #202938; }
    main { width: min(90vw, 620px); box-sizing: border-box; padding: 2rem;
      background: white; border-radius: 18px; box-shadow: 0 12px 40px #17243a18; }
    h1 { margin-top: 0; }
    .score { display: flex; justify-content: space-around; text-align: center;
      background: #f3f5f9; border-radius: 14px; padding: 1rem; }
    .score strong { display: block; font-size: 2rem; }
    .moves, .modes { display: flex; flex-wrap: wrap; gap: .7rem; margin: 1rem 0; }
    button, select { font: inherit; border: 0; border-radius: 10px; padding: .8rem 1rem; }
    button { background: #3157d5; color: white; cursor: pointer; }
    button:hover { background: #2445b5; }
    select { background: #eef1f8; }
    .notice { padding: .8rem; border-radius: 10px; background: #eef4ff; }
    ol { padding-left: 1.5rem; }
    .muted { color: #687386; }
  </style>
</head>
<body>
<main>
  <h1>✊ Kivi, paperi, sakset</h1>
  <p class="muted">Ottelu päättyy, kun pelaajalla on vähintään {{ goal }} voittoa ja {{ lead }} voiton johto.</p>

  <form method="post" action="{{ url_for('uusi_peli') }}">
    <label for="mode">Pelimuoto</label>
    <div class="modes">
      <select id="mode" name="mode">
        {% for key, name in modes.items() %}
        <option value="{{ key }}" {% if state and state.mode == key %}selected{% endif %}>{{ name }}</option>
        {% endfor %}
      </select>
      <button type="submit">Uusi peli</button>
    </div>
  </form>

  {% if state %}
    <div class="score">
      <div><strong>{{ state.referee.ekan_pisteet }}</strong>Pelaaja 1</div>
      <div><strong>{{ state.referee.tasapelit }}</strong>Tasapelit</div>
      <div><strong>{{ state.referee.tokan_pisteet }}</strong>{% if state.mode == 'a' %}Pelaaja 2{% else %}Tietokone{% endif %}</div>
    </div>

    {% if state.winner %}
      <p class="notice">{{ state.winner }} voitti ottelun! Aloita uusi peli pelimuodon valinnasta.</p>
    {% else %}
      <form method="post" action="{{ url_for('pelaa') }}">
        <p><strong>Valitse siirtosi:</strong></p>
        <div class="moves">
          {% for key, name in moves.items() %}
          <button type="submit" name="first_move" value="{{ key }}">{{ name }}</button>
          {% endfor %}
        </div>
        {% if state.mode == 'a' %}
          <label for="second_move">Pelaajan 2 siirto:</label>
          <select id="second_move" name="second_move" required>
            {% for key, name in moves.items() %}<option value="{{ key }}">{{ name }}</option>{% endfor %}
          </select>
        {% endif %}
      </form>
    {% endif %}

    {% if state.last_result %}<p class="notice">{{ state.last_result }}</p>{% endif %}
    {% if state.history %}
      <h2>Kierrosten historia</h2>
      <ol>{% for item in state.history|reverse %}<li>{{ item }}</li>{% endfor %}</ol>
    {% endif %}
  {% else %}
    <p class="muted">Valitse pelimuoto ja aloita uusi peli.</p>
  {% endif %}
</main>
</body>
</html>
"""


def _oma_peli():
    peli_id = session.get("peli_id")
    return pelit.get(peli_id)


@app.get("/")
def etusivu():
    return render_template_string(
        SIVU,
        state=_oma_peli(),
        modes=PELIMUODOT,
        moves=SIIRTOJEN_NIMET,
        goal=VOITTOIHIN,
        lead=VOITTOJOHTO,
    )


@app.post("/uusi-peli")
def uusi_peli():
    mode = request.form.get("mode", "")
    peli = luo_peli(mode)
    if peli is not None:
        peli_id = str(uuid4())
        with pelit_lukko:
            pelit[peli_id] = {
                "mode": mode,
                "game": peli,
                "referee": Tuomari(),
                "history": [],
                "last_result": "",
                "winner": None,
            }
        session["peli_id"] = peli_id
    return redirect(url_for("etusivu"))


@app.post("/pelaa")
def pelaa():
    with pelit_lukko:
        state = _oma_peli()
        if state is None or state["winner"]:
            return redirect(url_for("etusivu"))

        first_move = request.form.get("first_move", "")
        if first_move not in SALLITUT_SIIRROT:
            return redirect(url_for("etusivu"))

        if state["mode"] == "a":
            second_move = request.form.get("second_move", "")
            if second_move not in SALLITUT_SIIRROT:
                return redirect(url_for("etusivu"))
        else:
            # Käytetään valitun peliluokan omaa tekoälyä ja sen muistia.
            with redirect_stdout(StringIO()):
                second_move = state["game"]._toisen_siirto(first_move)

        referee = state["referee"]
        old_first_score = referee.ekan_pisteet
        old_second_score = referee.tokan_pisteet
        referee.kirjaa_siirto(first_move, second_move)

        if referee.ekan_pisteet > old_first_score:
            result = "Pelaaja 1 voitti kierroksen."
        elif referee.tokan_pisteet > old_second_score:
            result = ("Pelaaja 2 voitti kierroksen." if state["mode"] == "a"
                      else "Tietokone voitti kierroksen.")
        else:
            result = "Kierros päättyi tasapeliin."

        state["history"].append(
            f"{SIIRTOJEN_NIMET[first_move]} – {SIIRTOJEN_NIMET[second_move]}: {result}"
        )
        state["last_result"] = result

        if (referee.ekan_pisteet >= VOITTOIHIN
                and referee.ekan_pisteet - referee.tokan_pisteet >= VOITTOJOHTO):
            state["winner"] = "Pelaaja 1"
        elif (referee.tokan_pisteet >= VOITTOIHIN
                and referee.tokan_pisteet - referee.ekan_pisteet >= VOITTOJOHTO):
            state["winner"] = "Pelaaja 2" if state["mode"] == "a" else "Tietokone"

    return redirect(url_for("etusivu"))


if __name__ == "__main__":
    app.run(port=5001, debug=True)
