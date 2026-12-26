"""python3 tools/test_heb_search.py  (offline: the archive is stubbed)"""
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import heb_search as HS  # noqa: E402

PAGE = """Psalms Chapter 70
א-ב\xa0\xa0לַמְנַצֵּחַ, לְדָוִד לְהַזְכִּיר. \xa0 אֱלֹהִים לְהַצִּילֵנִי; יְהוָה, לְעֶזְרָתִי חוּשָׁה.
1 For the Leader.  2 O God.
ג\xa0\xa0יֵבֹשׁוּ וְיַחְפְּרוּ, מְבַקְשֵׁי נַפְשִׁי: \xa0\xa0 יִסֹּגוּ אָחוֹר.
3 Let them be ashamed."""


class JoinedVerses(unittest.TestCase):
    def test_joined_line_gives_two_verses_and_keeps_numbering(self):
        with mock.patch.object(HS, "fetch", return_value=b""), \
             mock.patch.object(HS, "resolve", return_value=("mechon", "", "")), \
             mock.patch.object(HS, "verses", return_value=PAGE):
            got = HS.chapter_verses("Psalms", 70)
        self.assertEqual([n for n, _ in got], [1, 2, 3])
        self.assertEqual(HS.bare(got[0][1]), "למנצח לדוד להזכיר")
        self.assertTrue(HS.bare(got[1][1]).startswith("אלהים להצילני"))
        self.assertTrue(HS.bare(got[2][1]).startswith("יבשו"))


if __name__ == "__main__":
    unittest.main()
