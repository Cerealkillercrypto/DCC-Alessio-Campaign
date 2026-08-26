import json, tempfile, unittest
from pathlib import Path
import chaos_engine

class TestEngine(unittest.TestCase):
    def test_dice(self):
        rng,_=chaos_engine.rng_with_seed(1)
        out=chaos_engine.roll_dice("2d6+3",rng)
        self.assertEqual(len(out["rolls"]),2)
        self.assertEqual(out["total"],sum(out["rolls"])+3)

    def test_weighted(self):
        rng,_=chaos_engine.rng_with_seed(1)
        out=chaos_engine.weighted_choice([{"id":1,"weight":1}],rng)
        self.assertEqual(out["id"],1)

if __name__=="__main__":
    unittest.main()
