from flask import Flask, jsonify, request
from .db_initialization import DatabaseInitialization

app = Flask(__name__)

@app.get("/campaigns/<int:campaign_id>")
def get_campaign(campaign_id):
    """Get Campaign Informations"""
    db = DatabaseInitialization("YSB")
    campaign = db.get_campaign(campaign_id)
    if campaign is None:
        return jsonify({"error": "Campaign not found"}), 404
    prizes = db.get_campaign_prizes(campaign_id)
    return jsonify({"campaign":campaign, "prizes": [p for p in prizes]})

if __name__ == "__main__":
    app.run(debug=True)