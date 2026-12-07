# Tehtävä 7: suunnittele ensin, toteuta sitten

**Ensimmäinen suunnitelma ja muutokset:** Plan-agentti teki viisivaiheisen suunnitelman, joka noudatti reunaehtoja: parse-funktio käyttää QueryBuilderia, and sitoo vahvemmin kuin or, virheistä nostetaan ValueError ja työ testataan vaiheittain. Pyysin lisäämään not-operaation, jolloin agentti lisäsi QueryBuilderiin Not-matcheria käyttävän metodin.

**Noudattiko agentti suunnitelmaa?** Kyllä. Se teki parserin tiedostoon src/query_parser.py, lisäsi QueryBuilderiin metodit not_ ja and_query ja kirjoitti viisi testiä. Testit olivat kuitenkin kansiossa tests/, joten jouduin lisäämään pytestille pythonpath-asetuksen.

**Oliko koodi selkeää?** Pääosin. Parseri on jaettu metodeihin etusijajärjestyksen mukaan, mikä on helppo seurata. Säännöllisellä lausekkeella tehty tokenizer oli vaikeampi ymmärtää, mutta agentin dokumentaatio Mermaid-kaavioineen auttoi.

**Opinko jotain uutta?** Opin, että suunnitelma helpottaa agentin työn arviointia, ja opin rekursiivisesti laskeutuvan parserin idean. Lisäksi huomasin, että testit kannattaa ajaa itse projektin omalla komennolla.
