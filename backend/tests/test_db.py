import unittest
import sqlite3
import os
from backend.db_initialization import DatabaseInitialization

class TestDatabase(unittest.TestCase):
    def setUp(self):
        # Use a separate test database to avoid messing up the main one
        self.db_name = "test_ysb.db"
        self.db_manager = DatabaseInitialization(self.db_name)
        self.db_manager.create_db()
        self.db_manager.fill_db()

    def tearDown(self):
        try:
            if os.path.exists(self.db_name):
                os.remove(self.db_name)
        except PermissionError:
            pass 

    def test_campaign_creation(self):
        # Verify the default campaign is created correctly
        campaign = self.db_manager.get_campaign(1)
        self.assertIsNotNone(campaign)
        self.assertEqual(campaign[1], "YSB Game")

    def test_prize_stock_reduction(self):
        # Verify that winning a prize decrements the stock
        prizes = self.db_manager.get_prizes_details(1)
        prize = prizes[0]
        prize_id = prize[0]
        initial_stock = int(prize[3])
        
        self.db_manager.update_prize_stock(1, prize_id)
        
        updated_prizes = self.db_manager.get_prizes_details(1)
        actual_stock = int(next(p[3] for p in updated_prizes if p[0] == prize_id))
        self.assertEqual(actual_stock, initial_stock - 1)

    def test_player_registration(self):
        # Verify a player can be successfully registered
        self.db_manager.add_players(1, "Test User", "123456789", 1)
        player = self.db_manager.get_already_played(1, "123456789")
        self.assertIsNotNone(player)
        self.assertEqual(player[0], "Test User")

    def test_duplicate_player_prevention(self):
        # Verify the system handles duplicate phone number entries
        self.db_manager.add_players(1, "User 1", "123", 1)
        self.db_manager.add_players(1, "User 2", "123", 1)
        players = self.db_manager.get_already_played(1, "123")
        self.assertIsNotNone(players)

if __name__ == "__main__":
    unittest.main()

