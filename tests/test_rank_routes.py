import unittest
from src.rank_routes import rank_routes

class TestRankRoutes(unittest.TestCase):
    def test_overweight_rejected(self):
        data=[{"id":"A","weight":11,"distance":10,"time":1,"cost":5}]
        result=rank_routes(data,10)
        self.assertEqual(result["ranked"],[])
        self.assertEqual(result["rejected"][0]["reason"],"weight_limit")
    def test_empty(self):
        self.assertEqual(rank_routes([],10)["ranked"],[])
    def test_ranked(self):
        data=[{"id":"A","weight":5,"distance":100,"time":4,"cost":100},{"id":"B","weight":5,"distance":80,"time":3,"cost":90}]
        result=rank_routes(data,10)
        self.assertEqual(result["ranked"][0]["id"],"B")
if __name__ == "__main__": unittest.main()
