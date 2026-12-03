import random
from flask import Flask, jsonify, request
from flask_cors import CORS
from .db_initialization import DatabaseInitialization

app = Flask(__name__)
CORS(app)

@app.get("/campaigns/<int:campaign_id>")
def get_campaign(campaign_id):
    """Get Campaign Informations"""
    db = DatabaseInitialization("YSB")
    campaign = db.get_campaign(campaign_id)
    if campaign is None:
        return jsonify({"error": "Campaign not found"}), 404
    prizes = db.get_campaign_prizes(campaign_id)
    return jsonify({"campaign":campaign[1], "prizes": [{"prize": p[0], "stock": p[1]} for p in prizes]})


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
        return jsonify({"result":"already"})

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
    
    # Record loss as well to count participation
    db.add_players(campaign_id, name, phone, None)
    return jsonify({"result": "lost"})

@app.get("/campaigns/<int:campaign_id>/stats")
def get_stats(campaign_id):
    """Get campaign statistics"""
    db = DatabaseInitialization("YSB")
    campaign = db.get_campaign(campaign_id)
    if campaign is None:
        return jsonify({"error": "Campaign not found"}), 404

    stats = db.get_campaign_stats(campaign_id)

    return jsonify({
        "campaign": campaign[1],
        "total_participations": stats["total_participations"],
        "total_wins": stats["total_wins"],
        "stock_remaining": [{"prize": p[0], "stock": p[1]} for p in stats["prizes_stock"]]
    })



if __name__ == "__main__":
    app.run(debug=True)