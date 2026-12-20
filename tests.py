import unittest
import scraper

class TestScraper(unittest.TestCase):

    def test_get_decimal(self):
        cases = [('335', 335.0), ('25.8', 25.8), ('-6', -6.0), ('-', 0.0), ('', 0.0) ]
        for text, target in cases:
            res = scraper.get_decimal(text)
            print(f'get_decimal of {text} should give {target} and we got {res}')
            self.assertAlmostEqual(res, target, places=1)

    def test_no_stats_table(self):
        players = scraper.get_players('<html><body><p>No stats here</p></body></html>', 'QB')
        print(f'A page with no table gave {players}')
        self.assertEqual(players, [])



if __name__ == '__main__':
    unittest.main()