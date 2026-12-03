from flask import Blueprint, render_template, request, jsonify
from database import get_settings
from agent import agent
bp = Blueprint("agent", __name__, url_prefix="/agent")

@bp.route("/")
def index():
    return render_template("agent.html", page="agent")

@bp.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    return jsonify(reply=agent.reply(data.get("message", ""), get_settings()))
