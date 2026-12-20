*** Settings ***
Library         FlaskGameLibrary
Suite Setup     Reset Game Client
Test Setup      Reset Game Client

*** Test Cases ***
Etusivulla voi valita kaikki pelimuodot
    Page Should Contain Text    Ihminen vastaan ihminen
    Page Should Contain Text    Ihminen vastaan tekoäly
    Page Should Contain Text    Ihminen vastaan parannettu tekoäly

Ihmisten välinen kierros lisätään historiaan
    Open Game    a
    Play Round    k    s
    Page Should Contain Text    Pelaaja 1 voitti kierroksen.
    History Should Have Rounds    1

Ottelu päättyy viiteen voittoon ja historia sisältää kaikki kierrokset
    Open Game    a
    FOR    ${round}    IN RANGE    5
        Play Round    k    s
    END
    Page Should Contain Text    Pelaaja 1 voitti ottelun!
    History Should Have Rounds    5
    Play Round    k    s
    History Should Have Rounds    5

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
