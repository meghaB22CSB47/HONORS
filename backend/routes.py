from flask import Blueprint, request, jsonify
from backend.blockchain.blockchain import blockchain

api = Blueprint("api", __name__)


@api.route("/api/logs", methods=["POST"])
def add_log():
    data = request.json

    log_entry = {
        "event_type": data.get("event_type"),
        "severity": data.get("severity"),
        "source": data.get("source"),
        "description": data.get("description")
    }

    block = blockchain.add_block(log_entry)

    return jsonify({
        "message": "Log added successfully",
        "block": block.to_dict()
    }), 201


@api.route("/api/stats", methods=["GET"])
def stats():
    return jsonify({
        "total_blocks": len(blockchain.chain),
        "chain_valid": blockchain.is_chain_valid()
    })


@api.route("/api/chain", methods=["GET"])
def chain():
    return jsonify([block.to_dict() for block in blockchain.chain])