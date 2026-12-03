from flask import Blueprint, render_template
from database import get_settings
from services import nutrition as nu, tracker as tr
bp = Blueprint("dashboard", __name__)

@bp.route("/")
def index():
    s = get_settings(); t = nu.targets(s); tot = tr.totals()
    return render_template("dashboard.html", page="dashboard", t=t, tot=tot,
                           pct=min(100, round(tot["k"] / t["kcal"] * 100)), water=tr.water())
