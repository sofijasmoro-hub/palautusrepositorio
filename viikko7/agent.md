# Tehtävä 5: web-käyttöliittymä agentin avulla

**Päätyikö agentti toimivaan ratkaisuun?** Kyllä. Agentti teki Flask-käyttöliittymän kolmelle pelimuodolle ja käytti olemassa olevia luokkia (pelitehdas, Tuomari, tekoälyt). Varmistin toimivuuden Robot Framework -testeillä, jotka menivät kaikki läpi (9 testiä).

**Kuinka paljon jouduin ohjaamaan?** Vähän. Agentti teki samalla kertaa sekä käyttöliittymän että viiden voiton säännön. Robot-testit piti pyytää erikseen.

**Kuinka hyviä testit olivat?** Testit kattoivat ottelun päättymisen, piste-eron, tasapelit ja historian. Katselmointi kuitenkin huomasi, että tekoälytestit ovat kapeita ja virheellisen syötteen testit puuttuvat.

**Onko koodi ymmärrettävää, ja miten agentti muutti aiempaa koodiani?** Pääosin. Agentti ei muuttanut edellisen tehtävän pelirakennetta, vaan teki uuden tiedoston web.py. Se kutsuu kuitenkin peliluokan sisäistä _toisen_siirto-metodia, mikä kytkee web-kerroksen pelin toteutukseen.

**Oliko oma muutos helppoa?** Ehtoon piti lisätä vähintään 3 voittoa ja kahden voiton johto. Tein tämänkin muutoksen tekoälyn avulla.

**Noudattiko agentti prompt-tiedostoa?** Kyllä. Se listasi ensin kaikki tiedostot, luki jokaisen, ei muuttanut tiedostoja ja raportoi jokaisen näkökulman omassa osiossaan rivinumeroineen. Prompt-tiedostoa ei tarvinnut muuttaa.

**Mitä katselmointi löysi?** Debug-tila päällä, kovakoodattu istuntoavain, rajatta kasvava pelivarasto sekä puutteita testeissä. Löydökset olivat aiheellisia. Korjasin debug-tilan pois.

**Mitä opin?** Opin, että katselmointikomennolla agentin saa käymään koko projektin läpi järjestelmällisesti, ja että agentin koodista löytyy tietoturvaongelmia, joita en olisi itse huomannut.
