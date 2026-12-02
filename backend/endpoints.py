import random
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


@app.post("/campaigns/<int:campaign_id>/play")
def play(campaign_id):
    name = request.json["name"]
    phone = request.json["phone"]

    db = DatabaseInitialization("YSB")
    campaign = db.get_campaign(campaign_id)
    if campaign is None:
        return jsonify({"error": "Campaign not found"}), 404
    
    already = db.get_already_played(campaign_id,phone)
    if already:
        return jsonify({"error":"You have already played"})

    prizes = db.get_prizes_details(campaign_id)

    won_prize=None
    for prize in prizes:
        if random.random() < prize[4]:
            won_prize=prize
            db.update_prize_stock(campaign_id,prize[0])
            db.add_players(campaign_id,name,phone,prize[0])
            break

    if won_prize:
        return jsonify({"result": "won", "prize": won_prize[2]})
    return jsonify({"result": "lost"})


if __name__ == "__main__":
    app.run(debug=True)