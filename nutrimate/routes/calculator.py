from flask import Blueprint, render_template, request
from database import get_settings
from services import nutrition as nu
bp = Blueprint("calculator", __name__, url_prefix="/calculator")

@bp.route("/", methods=["GET", "POST"])
def index():
    s = get_settings()
    if request.method == "POST":
        s.update({k: v for k, v in request.form.items() if v})
    try:
        t = nu.targets(s)
    except (ValueError, ZeroDivisionError):
        t = None
    return render_template("calculator.html", page="calculator", f=s, t=t)
