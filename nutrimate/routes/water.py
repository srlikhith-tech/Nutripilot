from flask import Blueprint, render_template, jsonify
from database import get_settings
from services import tracker as tr
bp = Blueprint("water", __name__, url_prefix="/water")

@bp.route("/")
def index():
    return render_template("water.html", page="water", glasses=tr.water(),
                           goal=int(get_settings()["water_goal"]), days=tr.last_days(7))

@bp.route("/add/<int:d>", methods=["POST"])
def add(d):
    return jsonify(glasses=tr.add_water(d))
