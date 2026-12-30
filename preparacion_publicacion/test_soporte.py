"""Pruebas de dominio y soporte de la copia propuesta."""
import math
import unittest
from preparacion_publicacion.diagnostico_logs_corregido import calcular_deformacion_observacional

class Soporte(unittest.TestCase):
    def test_kl_p_incondicional_vs_truncada_es_infinita(self):
        for corte in (-4.0, -3.0, -2.0, 0.0):
            with self.subTest(corte=corte):
                x = calcular_deformacion_observacional(0.0, 1.0, corte)
                self.assertTrue(math.isinf(x.delta_obs_kl_pura))
                self.assertGreater(x.masa_superviviente, 0.0)
                self.assertLess(x.masa_superviviente, 1.0)

    def test_dominio(self):
        for args in ((0.0, 0.0, 1.0), (0.0, 1.0, float('inf'))):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    calcular_deformacion_observacional(*args)
