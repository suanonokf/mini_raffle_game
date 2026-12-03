import unittest
from backend.endpoints import app
import json

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_get_campaign_success(self):
        # Verify campaign details are returned correctly
        response = self.app.get('/campaigns/1')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['campaign'], "YSB Game")

    def test_get_campaign_not_found(self):
        # Verify 404 error for non-existent campaigns
        response = self.app.get('/campaigns/999')
        self.assertEqual(response.status_code, 404)

    def test_play_success(self):
        # Verify participation process for new players
        payload = {"name": "Test Player", "phone": "999999999"}
        response = self.app.post('/campaigns/1/play', 
                                 data=json.dumps(payload), 
                                 content_type='application/json')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('result', data)
        self.assertIn(data['result'], ['won', 'lost'])

    def test_play_already_played(self):
        # Verify restriction on duplicate daily participation
        payload = {"name": "Player 1", "phone": "111222333"}
        self.app.post('/campaigns/1/play', 
                     data=json.dumps(payload), 
                     content_type='application/json')
        
        response = self.app.post('/campaigns/1/play', 
                                 data=json.dumps(payload), 
                                 content_type='application/json')
        data = json.loads(response.data)
        self.assertIn('result', data)
        self.assertEqual(data['result'], "already")

    def test_get_stats(self):
        # Verify campaign statistics are returned correctly
        response = self.app.get('/campaigns/1/stats')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('total_participations', data)
        self.assertIn('stock_remaining', data)

if __name__ == "__main__":
    unittest.main()
