---
description: Katselmoi koko projektin koodin
agent: plan
---

Katselmoi koko projektin koodi. Älä rajaa katselmointia git diffiin tai viimeisimpiin muutoksiin.

Työskentelytapa:
1. Muodosta ensin luettelo projektin kaikista lähdekoodi- ja testitiedostoista ja käy jokainen läpi.
2. Tee katselmointi itse, älä delegoi sitä aliagentille.
3. Älä muuta tiedostoja katselmoinnin aikana.

Tarkastele ainakin:
- suunnitteluperiaatteet: toisteisuus ja turhat riippuvuudet
- testien kattavuus ja laatu
- tietoturva: debug=True, kovakoodatut salaisuudet, käyttäjän syötteen validointi

Raportin muoto:
- jokainen näkökulma omassa osiossaan; jos huomautettavaa ei ole, kerro se perusteluineen
- jokaisesta löydöksestä tiedosto, rivit ja korjausehdotus
- lopussa luettelo kaikista läpikäydyistä tiedostoista
