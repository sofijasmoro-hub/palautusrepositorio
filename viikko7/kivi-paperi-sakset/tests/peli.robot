*** Settings ***
Library         FlaskGameLibrary
Suite Setup     Reset Game Client
Test Setup      Reset Game Client

*** Test Cases ***
Etusivulla näkyvät pelimuodot ja ottelun päättymisehto
    Page Should Contain Text    Ihminen vastaan ihminen
    Page Should Contain Text    Ihminen vastaan tekoäly
    Page Should Contain Text    Ihminen vastaan parannettu tekoäly
    Page Should Contain Text    vähintään 3 voittoa ja 2 voiton johto

Ihmisten välinen kierros lisätään historiaan
    Open Game    a
    Play Round    k    s
    Page Should Contain Text    Pelaaja 1 voitti kierroksen.
    History Should Have Rounds    1

Kolme voittoa ja kahden voiton johto päättää ottelun
    Open Game    a
    FOR    ${round}    IN RANGE    3
        Play Round    k    s
    END
    Page Should Contain Text    Pelaaja 1 voitti ottelun!
    History Should Have Rounds    3
    Play Round    k    s
    History Should Have Rounds    3

Kolme voittoa ja yhden voiton johto ei vielä päätä ottelua
    Open Game    a
    FOR    ${round}    IN RANGE    2
        Play Round    k    s
    END
    FOR    ${round}    IN RANGE    2
        Play Round    k    p
    END
    Play Round    k    s
    Game Should Still Be Active
    History Should Have Rounds    5
    Play Round    k    s
    Page Should Contain Text    Pelaaja 1 voitti ottelun!
    History Should Have Rounds    6

Tasatilanne jatkuu kunnes voittoero on kaksi
    Open Game    a
    FOR    ${round}    IN RANGE    2
        Play Round    k    s
        Play Round    k    p
    END
    Play Round    k    s
    Play Round    k    p
    Game Should Still Be Active
    History Should Have Rounds    6
    Play Round    k    s
    Game Should Still Be Active
    History Should Have Rounds    7
    Play Round    k    s
    Page Should Contain Text    Pelaaja 1 voitti ottelun!
    History Should Have Rounds    8

Pelaaja 2 voi voittaa kahden voiton johdolla
    Open Game    a
    FOR    ${round}    IN RANGE    2
        Play Round    k    p
    END
    Play Round    k    s
    Game Should Still Be Active
    History Should Have Rounds    3
    Play Round    k    p
    Page Should Contain Text    Pelaaja 2 voitti ottelun!
    History Should Have Rounds    4

Tasapeli kasvattaa tasapelien määrää mutta ei voittopisteitä
    Open Game    a
    Play Round    k    k
    Page Should Contain Text    Kierros päättyi tasapeliin.
    Page Should Contain Text    Tasapelit</div>
    History Should Have Rounds    1

Tavallinen tekoäly pelaa kierroksen
    Open Game    b
    Play Round    k
    Page Should Contain Text    Tietokone voitti kierroksen.
    History Should Have Rounds    1

Parannettu tekoäly pelaa kierroksen
    Open Game    c
    Play Round    p
    Page Should Contain Text    Pelaaja 1 voitti kierroksen.
    History Should Have Rounds    1
