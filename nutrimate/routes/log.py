from flask import Blueprint, render_template, request, redirect, url_for
from data.foods import FOODS
from services import tracker as tr
bp = Blueprint("log", __name__, url_prefix="/log")

@bp.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        f = request.form
        tr.add_log(f.get("slot", "snack"), f["name"], float(f.get("kcal") or 0),
                   float(f.get("p") or 0), float(f.get("c") or 0), float(f.get("f") or 0))
        return redirect(f.get("next") or url_for("log.index"))
    return render_template("log.html", page="log", rows=tr.entries(), foods=FOODS)

@bp.route("/delete/<int:i>", methods=["POST"])
def delete(i):
    tr.delete_log(i)
    return redirect(url_for("log.index"))
