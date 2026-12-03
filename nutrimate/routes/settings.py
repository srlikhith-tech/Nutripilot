from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from database import get_settings, save_settings
from services import nutrition as nu
bp = Blueprint("settings", __name__, url_prefix="/settings")

@bp.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        save_settings({k: v.strip() for k, v in request.form.items()})
        return redirect(url_for("settings.index", saved=1))
    return render_template("settings.html", page="settings", t=nu.targets(get_settings()), saved=request.args.get("saved"))

@bp.route("/theme", methods=["POST"])
def theme():
    data = request.get_json(silent=True) or {}
    if "theme" in data:
        save_settings({"theme": data["theme"]})
    return jsonify(ok=True)
