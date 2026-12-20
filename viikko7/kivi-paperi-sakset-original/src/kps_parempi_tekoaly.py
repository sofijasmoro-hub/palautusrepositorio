from kps_tekoaly import KPSTekoaly
from tekoaly_parannettu import TekoalyParannettu

MUISTIN_KOKO = 10


class KPSParempiTekoaly(KPSTekoaly):
    def __init__(self):
        super().__init__(TekoalyParannettu(MUISTIN_KOKO))

    def _toisen_siirto(self, ensimmaisen_siirto):
        siirto = super()._toisen_siirto(ensimmaisen_siirto)
        self._tekoaly.aseta_siirto(ensimmaisen_siirto)
        return siirto
