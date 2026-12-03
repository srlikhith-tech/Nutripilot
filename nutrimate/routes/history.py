from flask import Blueprint, render_template
from database import get_settings
from services import nutrition as nu, tracker as tr
bp = Blueprint("history", __name__, url_prefix="/history")

@bp.route("/")
def index():
    days = tr.last_days(7); t = nu.targets(get_settings())
    logged = [d["kcal"] for d in days if d["kcal"]]
    return render_template("history.html", page="history", days=days, t=t,
                           avg=round(sum(logged) / len(logged)) if logged else 0,
                           peak=max([d["kcal"] for d in days] + [t["kcal"]]))
