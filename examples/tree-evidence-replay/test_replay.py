import unittest
from replay import *

class ReplayTests(unittest.TestCase):
    def test_revision_contract(self):
        for name,events,expected,reference in CASES:
            with self.subTest(name=name):
                self.assertEqual(snapshot(events,CUTOFF,True),expected)
    def test_stale_release_cannot_revive_withdrawn_tree(self):
        e=CASES[1][1]
        self.assertEqual(snapshot(e,10),{"A":304})
        self.assertEqual(snapshot(e,10,True),{})
    def test_cutoff_uses_publication(self):
        self.assertEqual(snapshot([E(1,1,11,303)],10,True),{})
        self.assertEqual(snapshot([E(1,1,11,303)],11,True),{"A":303})
    def test_revision_conflict_is_explicit(self):
        with self.assertRaises(ValueError):
            snapshot([E(1,1,2,300),E(1,1,3,301)],10,True)
    def test_stale_conflict_still_detected(self):
        with self.assertRaises(ValueError):
            snapshot([E(1,1,2,300),E(2,3,4,302),E(1,1,5,301)],10,True)
    def test_post_cutoff_invalid_record_is_irrelevant(self):
        self.assertEqual(snapshot([E(1,1,2,300),E(2,12,11,302)],10,True),{"A":300})
    def test_measurement_accuracy_is_separate(self):
        self.assertEqual(accuracy({"A":310},{"A":300}),1)
        self.assertEqual(accuracy({"A":311},{"A":300}),0)
        self.assertEqual(accuracy({"A":340},{"A":300}),0)

if __name__=="__main__": unittest.main()
