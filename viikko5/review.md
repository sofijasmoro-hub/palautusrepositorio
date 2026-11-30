# Tehtävä 5: katselmointi agentilla

Katselmoin tennis_refactoring-haaran muutokset OpenCoden Plan-agentilla.

**Mitä huomioita agentti teki?**
Agentti löysi kaksi asiaa. Ensinnäkin refaktorointi oli muuttanut ohjelman toimintaa: tuloksessa käytettiin konstruktorille annettuja pelaajien nimiä, vaikka alkuperäinen koodi tulosti aina "player1" ja "player2". Toiseksi agentti huomautti, että tuntemattoman pelaajan nimellä kutsuttu won_point kasvattaa pelaajan 2 pisteitä.

**Olivatko ehdotetut muutokset hyviä?**
Ensimmäinen löydös oli aiheellinen. Refaktoroinnin ei pitäisi muuttaa ohjelman toimintaa, joten korjasin koodin tulostamaan alkuperäiset tunnisteet. Toinen löydös koski käytöstä, joka oli jo alkuperäisessä koodissa, joten jätin sen ennalleen.

**Kuinka hyödyllinen katselmointi oli?**
Hyödyllinen. Agentti antoi täsmälliset rivinumerot ja korjausehdotukset.

**Huomasiko agentti jotain, minkä olisin jättänyt huomaamatta? Jäikö siltä jotain huomaamatta?**
Toimintamuutos jäi testeiltä huomaamatta, koska testit käyttävät nimiä player1 ja player2. En olisi itse todennäköisesti huomannut sitä. Toisaalta agentti esitti toisen löydöksen uutena ongelmana, vaikka sama käytös oli jo alkuperäisessä koodissa.

**Miltä agentin kommentit tuntuivat verrattuna tiimikaverin palautteeseen?**
Agentin kommentit olivat suoria. Kun katselmoija on ihminen, kannattaa kommentoida koodia eikä tekijää, perustella ehdotukset ja kertoa myös, mikä on hyvin. Silloin palautteen vastaanottaminen on helpompaa.
