# Kyselykieli

Kyselykielellä voi muodostaa pelaajahakuja ja käyttää niitä matcherina:

```python
from query_parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")
matches = [player for player in players if matcher.test(player)]
```

`parse` palauttaa olion, jonka `test(player)` kertoo, täyttääkö pelaaja kyselyn. Virheellinen tai tyhjä kysely aiheuttaa `ValueError`-poikkeuksen.

## Syntaksi

Kysely koostuu yhdestä tai useammasta ehdosta. Ehdot yhdistetään pienaakkosilla kirjoitetuilla `and`- ja `or`-operaattoreilla. `not` kieltää sitä seuraavan ehdon.

```text
<kysely>      ::= <or-kysely>
<or-kysely>   ::= <and-kysely> ("or" <and-kysely>)*
<and-kysely>  ::= <not-ehto> ("and" <not-ehto>)*
<not-ehto>    ::= "not" <not-ehto> | <ehto>
<ehto>        ::= "team" "=" <joukkue>
                | <attribuutti> ">=" <kokonaisluku>
                | <attribuutti> "<" <kokonaisluku>
```

Etusijajärjestys on `not`, sitten `and`, sitten `or`. Saman tason operaatiot käsitellään vasemmalta oikealle. Sulkeita ei tueta.

### Esimerkkejä

```text
team = NYR
goals >= 10
goals < 20
not team = NYR
team = NYR and goals >= 10 and goals < 20
team = NYR or team = BOS and goals >= 10
```

Viimeinen esimerkki tulkitaan näin: `team = NYR or (team = BOS and goals >= 10)`, koska `and` sitoo vahvemmin kuin `or`. Vastaavasti `not team = NYR or goals >= 10` tarkoittaa `(not team = NYR) or goals >= 10`.

Joukkue ja attribuutti ovat tunnisteita, jotka alkavat kirjaimella tai alaviivalla ja voivat sisältää kirjaimia, numeroita ja alaviivoja. Vertailuarvot ovat kokonaislukuja; myös negatiivinen luku on sallittu. Avainsanat, attribuutit ja operaattorit ovat kirjainkoon suhteen tarkkoja.

Tuetut ehto-operaattorit ovat täsmälleen `team = joukkue`, `<attribuutti> >= luku` ja `<attribuutti> < luku`. Muita vertailuja, kuten `goals = 10` tai `goals > 10`, ei tueta.

## Toteutuksen rakenne

`src/query_parser.py` sisältää tokenizerin ja rekursiivisen laskeutuvan parserin. Tokenizer tunnistaa tunnisteet, kokonaisluvut, vertailuoperaattorit ja välilyönnit. Parserin menetelmät jäsentävät kieliopin etusijajärjestyksessä: `_parse_or` kutsuu `_parse_and`-metodia, joka puolestaan kutsuu `_parse_not`-metodia. Ehtojen muodostus delegoidaan `QueryBuilder`ille.

```mermaid
flowchart TD
    A[parse kyselymerkkijono] --> B[Tokenizer]
    B --> C[_parse_or]
    C --> D[_parse_and]
    D --> E[_parse_not]
    E --> F[_parse_condition]
    F --> G{Ehdon tyyppi}
    G -->|team =| H[QueryBuilder.plays_in]
    G -->|>=| I[QueryBuilder.has_at_least]
    G -->|<| J[QueryBuilder.has_fewer_than]
    E -->|not| K[QueryBuilder.not_]
    D -->|and| L[QueryBuilder.and_query]
    C -->|or| M[QueryBuilder.one_of]
    H --> N[Matcher]
    I --> N
    J --> N
    K --> N
    L --> N
    M --> N
```

`QueryBuilder` kokoaa kyselyn olemassa olevista matcher-luokista. Se käyttää `PlaysIn`-, `HasAtLeast`-, `HasFewerThan`-, `Not`-, `And`- ja `Or`-matchereita; vertailujen ja pelaajan ominaisuuksien tarkistamisen logiikka pysyy matcher-luokissa.

```mermaid
classDiagram
    class parse {
        +parse(query) matcher
    }
    class _Parser {
        +parse() QueryBuilder
        -_parse_or()
        -_parse_and()
        -_parse_not()
        -_parse_condition()
    }
    class QueryBuilder {
        +plays_in(team)
        +has_at_least(value, attr)
        +has_fewer_than(value, attr)
        +not_()
        +and_query(query)
        +one_of(queries)
        +build()
    }
    class Matcher {
        +test(player)
    }
    parse --> _Parser : luo
    _Parser --> QueryBuilder : kokoaa ehdot
    QueryBuilder --> Matcher : rakentaa
```

Parserin yksikkötestit löytyvät tiedostosta `tests/test_query_parser.py`. Ne voi suorittaa projektin juurihakemistossa:

```sh
PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v
```
