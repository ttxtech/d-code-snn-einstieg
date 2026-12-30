import unittest

from hypothesis import given, strategies as st

from platzhalter import unveraendert


class PlatzhalterTest(unittest.TestCase):
    @given(st.integers())
    def test_unveraendert_gibt_jeden_wert_zurueck(self, wert):
        self.assertEqual(unveraendert(wert), wert)
