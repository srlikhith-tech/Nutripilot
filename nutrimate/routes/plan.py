import random
from flask import Blueprint, render_template, request
from database import get_settings
from services import nutrition as nu
bp = Blueprint("plan", __name__, url_prefix="/plan")

@bp.route("/")
def index():
    s = get_settings(); seed = request.args.get("seed", type=int) or random.randint(1, 10**6)
    p = nu.generate_plan(s, seed)
    return render_template("plan.html", page="plan", plan=p, t=nu.targets(s), total=sum(x["kcal"] for x in p))
