import os, json, urllib.request
from datetime import datetime
from config import ANTHROPIC_MODEL
from data.foods import SPLIT
from services import nutrition as nu, tracker as tr

def _slot_now():
    h = datetime.now().hour
    return "breakfast" if h < 11 else "lunch" if h < 16 else "snack" if h < 18 else "dinner"

def _llm(msg, s, t, eaten):
    key = s.get("api_key") or os.environ.get("ANTHROPIC_API_KEY", "")
    if not key:
        return None
    body = json.dumps({"model": ANTHROPIC_MODEL, "max_tokens": 400,
        "system": f"You are NutriMate, a concise nutrition coach. User goal={s['goal']}, diet={s['diet']}, "
                  f"allergies={s['allergies'] or 'none'}, target={t['kcal']} kcal, eaten={eaten}. "
                  "Be practical and safe; you are not a doctor.",
        "messages": [{"role": "user", "content": msg}]}).encode()
    req = urllib.request.Request("https://api.anthropic.com/v1/messages", body,
        {"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.loads(r.read())["content"][0]["text"]
    except Exception as e:
        return f"(AI service unavailable: {e})"

def reply(msg, s):
    m = msg.lower().strip()
    t, tot = nu.targets(s), tr.totals()
    left = round(t["kcal"] - tot["k"])
    if m in ("hi", "hello", "hey") or m.startswith(("hi ", "hello", "hey ")):
        return f"Hi {s['name']}! Ask me what to eat, calories left, protein, water or BMI."
    if "calorie" in m and any(k in m for k in ("left", "remaining", "today")):
        return f"You've eaten {round(tot['k'])} of {t['kcal']} kcal. " + (f"{left} kcal left." if left > 0 else f"{-left} kcal over target.")
    if "protein" in m:
        return f"Protein target {t['p']} g; you're at {round(tot['p'])} g. Try eggs, paneer, dal, chicken, tofu, curd or whey."
    if "bmi" in m:
        return f"Your BMI is {t['bmi']} ({t['bmi_cat']}). It's only a rough guide."
    if "water" in m or "hydrat" in m:
        return f"You've had {tr.water()} of {s['water_goal']} glasses today."
    if "plan" in m:
        return "Open the Meal Plan page and press Regenerate for a fresh personalised day."
    if any(k in m for k in ("eat", "suggest", "recommend", "hungry", "snack", "lunch", "dinner", "breakfast")):
        slot = next((x for x in SPLIT if x in m), _slot_now())
        top = nu.suggest(s, slot, left)
        return f"For {slot}, try: " + " or ".join(f"{f['name']} ({f['kcal']} kcal, {f['p']} g protein)" for f in top) + "."
    return _llm(msg, s, t, round(tot["k"])) or \
        "I can help with calories, protein, BMI, water and meal ideas. Add an API key in Settings for open-ended questions."
