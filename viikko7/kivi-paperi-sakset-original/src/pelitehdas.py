from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_parempi_tekoaly import KPSParempiTekoaly

PELIT = {
    "a": KPSPelaajaVsPelaaja,
    "b": KPSTekoaly,
    "c": KPSParempiTekoaly,
}


def luo_peli(tyyppi):
    peliluokka = PELIT.get(tyyppi)
    return peliluokka() if peliluokka else None
