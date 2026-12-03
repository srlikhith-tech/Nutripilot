import random
from data.foods import FOODS, SPLIT

def diet_ok(food, diet):
    if diet == "vegan": return food["diet"] == "vegan"
    if diet == "veg": return food["diet"] in ("veg", "vegan")
    return True

def parse_allergies(text):
    return [x.strip().lower() for x in (text or "").split(",") if x.strip()]

def is_safe(food, allergies):
    return not any(a in food["al"] or a in food["name"].lower() for a in allergies)

def targets(s):
    """Mifflin-St Jeor BMR -> TDEE -> goal calories & macros."""
    w, h, a = float(s["weight"]), float(s["height"]), float(s["age"])
    bmr = 10*w + 6.25*h - 5*a + (5 if s["sex"] == "male" else -161)
    tdee = bmr * float(s["activity"])
    kcal = max(1200, round(tdee + {"lose": -500, "maintain": 0, "gain": 400}[s["goal"]]))
    protein = round(w * (1.6 if s["goal"] == "maintain" else 2.0))
    fat = round(kcal * .25 / 9)
    carbs = max(0, round((kcal - protein*4 - fat*9) / 4))
    bmi = round(w / ((h/100)**2), 1)
    cat = "Underweight" if bmi < 18.5 else "Healthy" if bmi < 25 else "Overweight" if bmi < 30 else "Obese range"
    return dict(bmr=round(bmr), tdee=round(tdee), kcal=kcal, p=protein, c=carbs, f=fat, bmi=bmi, bmi_cat=cat)

def generate_plan(s, seed=None):
    rnd = random.Random(seed)
    t, al = targets(s), parse_allergies(s["allergies"])
    plan = []
    for slot, share in SPLIT.items():
        goal = t["kcal"] * share
        pool = [f for f in FOODS if f["slot"] == slot and diet_ok(f, s["diet"]) and is_safe(f, al)]
        if not pool: continue
        pool.sort(key=lambda f: abs(f["kcal"] - goal))
        pick = rnd.choice(pool[:3])
        m = round(min(1.8, max(.6, goal / pick["kcal"])) * 4) / 4
        plan.append(dict(slot=slot, name=pick["name"], portion=m, kcal=round(pick["kcal"]*m),
                         p=round(pick["p"]*m), c=round(pick["c"]*m), f=round(pick["f"]*m)))
    return plan

def suggest(s, slot, kcal_left, n=2):
    al = parse_allergies(s["allergies"])
    pool = [f for f in FOODS if f["slot"] == slot and diet_ok(f, s["diet"]) and is_safe(f, al)]
    pool.sort(key=lambda f: abs(f["kcal"] - max(150, kcal_left * SPLIT[slot])))
    return pool[:n]
