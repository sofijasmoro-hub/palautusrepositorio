# Tekoäly ja minä

**Miten tekoälyn käyttöni muuttui kurssin aikana?**
Kurssin alussa käytin tekoälyä lähinnä ohjeiden selittäjänä: pyysin sitä kertomaan vaihe vaiheelta, mitä Git-komentoja pitää ajaa ja mitä virheilmoitukset tarkoittavat. Myöhemmin tekoäly alkoi kirjoittaa myös koodia, ja viikolta 2 alkaen käytin OpenCodea agenttina, joka muokkasi tiedostoja ja ajoi komentoja itse. Samalla huomasin, että tärkein työni muuttui koodin kirjoittamisesta sen tarkistamiseen: luin git diffin, ajoin testit ja arvioin, tekikö agentti sen, mitä pyysin.

**Missä tekoäly auttoi eniten, ja missä siitä oli haittaa?**
Eniten apua oli jumitilanteissa, kuten SSH-oikeuksissa, push-konflikteissa ja Pylint-virheissä, joissa tekoäly selitti nopeasti, mistä on kyse. Agentti oli hyvä myös toistuvassa työssä, esimerkiksi testien toisteisuuden poistamisessa. Haittaa oli siitä, että agentti teki välillä virheitä, jotka näyttivät uskottavilta: se hiljensi Pylint-varoituksen disable-kommentilla korjaamisen sijaan, laittoi testit kansioon, josta pytest ei löytänyt niitä, ja eräässä refaktoroinnissa koodin toiminta muuttui huomaamatta, koska testit eivät kattaneet muutosta. Lisäksi kiireessä tekoälyn avulla eteneminen oli niin helppoa, etten aina ehtinyt ymmärtää kaikkea, mitä tein.

**Mitkä ohjelmistotuotannon käytänteet ovat tärkeimpiä agentteja käytettäessä?**
Automaattiset testit ovat tärkein suojakaide, koska ne paljastavat, rikkoiko agentti jotain. Versionhallinta on toinen: kun commitoi usein, agentin huonon muutoksen voi perua helposti. Kolmas on katselmointi, eli agentin muutokset pitää lukea samalla tavalla kuin kollegan pull request. Myös staattinen analyysi, kuten Pylint, ja CI auttavat huomaamaan ongelmat automaattisesti. Opin myös, että agentille kannattaa antaa selkeä ohjetiedosto ja pyytää suunnitelma ennen toteutusta.

**Minkälaiset pelisäännöt sopisin tiimin kanssa?**
Ehdottaisin, että jokainen agentin tekemä muutos katselmoidaan pull requestissa kuten muukin koodi ja että tekijä on vastuussa koodista, vaikka agentti olisi kirjoittanut sen. Agentti ei saa muuttaa testejä, jotta ne menisivät läpi, ellei sitä erikseen pyydetä. Tekoälyn käyttö kerrotaan pull requestin kuvauksessa, ja salaisuuksia tai henkilötietoja ei anneta tekoälylle.

**Miten tekoälyn käyttö vaikutti keskusteluun tiimin kanssa?**
Tekoäly vähensi tarvetta kysyä tiimiltä pieniä teknisiä asioita, koska vastauksen sai nopeasti itse. Toisaalta se tarkoitti, että osa ratkaisuista syntyi ilman yhteistä keskustelua, ja siksi on tärkeää käydä isommat suunnitteluratkaisut läpi tiimin kanssa eikä vain agentin kanssa.
