import sqlite3

class DatabaseInitialization:

    def __init__(self,name:str):
        self.name = name

    def get_db(self):
        return sqlite3.connect(self.name)

    def create_db(self,):
        conn = self.get_db()
        conn.executescript(
            """
                CREATE TABLE IF NOT EXISTS campaigns (
                campaign_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL);
                
                CREATE TABLE IF NOT EXISTS prizes (
                prize_id INTEGER PRIMARY KEY,
                campaign_id INTEGER NOT NULL REFERENCES campaigns(campaign_id),
                name TEXT NOT NULL,
                stock INTEGER NOT NULL,
                gain_probability REAL NOT NULL
                );

                CREATE TABLE IF NOT EXISTS players(
                player_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                phone_number TEXT UNIQUE NOT NULL,
                campaign_id INTEGER  NOT NULL REFERENCES campaigns(campaign_id),
                prize_id INTEGER REFERENCES prizes(prize_id),
                played_on TEXT NOT NULL DEFAULT (date('now'))
                );
            """
        )
        conn.commit()
        conn.close()

    def fill_db(self,):
        conn = self.get_db()

        #Verify if the campaign table is already filled
        cursor=conn.execute("SELECT COUNT(*) FROM campaigns")
        row=cursor.fetchone()
        if row[0]>0:
            conn.close()
            return

        cur = conn.execute("INSERT INTO campaigns (name) VALUES (?)", ("YSB Game",))
        campaign_id = cur.lastrowid

        prizes = [
        ("T-shirt", 50, 0.30),
        ("Cap", 30, 0.15),
        ("Laptop", 5, 0.05),
        ]

        for name,stock,prob in prizes:
            conn.execute("INSERT INTO prizes (campaign_id, name, stock, gain_probability) VALUES (?, ?, ?, ?)",(campaign_id,name,stock,prob))
        conn.commit()
        conn.close()

    def get_campaign(self,campaign_id):
        conn=self.get_db()
        campaign=conn.execute("SELECT * FROM campaigns WHERE campaign_id = ?", (campaign_id,)).fetchone()
        conn.commit()
        conn.close()
        return campaign

    def get_campaign_prizes(self,campaign_id):
        conn = self.get_db()
        prizes=conn.execute(
        "SELECT name, stock FROM prizes WHERE campaign_id = ?", (campaign_id,)
        ).fetchall()
        conn.commit()
        conn.close
        return prizes


    def get_prizes_details(self,campaign_id):
        conn = self.get_db()
        prizes_details=conn.execute(
        "SELECT * FROM prizes WHERE campaign_id = ? AND stock > 0", (campaign_id,)
        ).fetchall()
        conn.commit()
        conn.close
        return prizes_details


    def get_already_played(self,campaign_id,phone):
        conn = self.get_db()
        player = conn.execute("SELECT name FROM players WHERE campaign_id=? AND phone_number=? AND played_on = date('now')",(campaign_id,phone)).fetchone()
        conn.commit()
        conn.close()
        return player

    def get_campaign_stats(self, campaign_id):
        conn = self.get_db()
        
        total_participations = conn.execute(
            "SELECT COUNT(*) FROM players WHERE campaign_id = ?", (campaign_id,)
        ).fetchone()[0]

        total_wins = conn.execute(
            "SELECT COUNT(*) FROM players WHERE campaign_id = ? AND prize_id IS NOT NULL", (campaign_id,)
        ).fetchone()[0]

        prizes_stock = conn.execute(
            "SELECT name, stock FROM prizes WHERE campaign_id = ?", (campaign_id,)
        ).fetchall()
        
        conn.close()
        return {
            "total_participations": total_participations,
            "total_wins": total_wins,
            "prizes_stock": prizes_stock
        }

    def update_prize_stock(self,campaign_id,prize_id):
        conn = self.get_db()
        conn.execute("UPDATE prizes SET stock=stock-1 WHERE prize_id=? AND campaign_id=?",(prize_id,campaign_id))
        conn.commit()
        conn.close()

    def add_players(self,campaign_id,name,phone,prize_id):
        conn =self.get_db()
        conn.execute("INSERT INTO players (campaign_id, name, phone_number, prize_id) VALUES (?, ?, ?, ?)",
        (campaign_id, name, phone, prize_id),)
        conn.commit()
        conn.close()


# db=DatabaseInitialization("YSB")
# db.create_db()
# db.fill_db()
        

    