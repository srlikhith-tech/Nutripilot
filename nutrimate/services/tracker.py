from datetime import date, timedelta
from database import get_db

def today():
    return date.today().isoformat()

def totals(day=None):
    r = get_db().execute("SELECT COALESCE(SUM(kcal),0) k, COALESCE(SUM(p),0) p, COALESCE(SUM(c),0) c, "
                         "COALESCE(SUM(f),0) f FROM log WHERE day=?", (day or today(),)).fetchone()
    return dict(r)

def water(day=None):
    r = get_db().execute("SELECT glasses FROM water WHERE day=?", (day or today(),)).fetchone()
    return r["glasses"] if r else 0

def add_water(delta):
    w = max(0, water() + delta)
    db = get_db()
    db.execute(
        "INSERT INTO water(day, glasses) VALUES(?, ?) ON CONFLICT(day) DO UPDATE SET glasses = excluded.glasses",
        (today(), w),
    )
    db.commit()
    return w

def add_log(slot, name, kcal, p=0, c=0, f=0):
    db = get_db()
    db.execute("INSERT INTO log(day,slot,name,kcal,p,c,f) VALUES(?,?,?,?,?,?,?)",
               (today(), slot, name, kcal, p, c, f)); db.commit()

def delete_log(i):
    db = get_db(); db.execute("DELETE FROM log WHERE id=?", (i,)); db.commit()

def entries(day=None):
    return get_db().execute("SELECT * FROM log WHERE day=? ORDER BY id DESC", (day or today(),)).fetchall()

def last_days(n=7):
    out = []
    for i in range(n - 1, -1, -1):
        d = (date.today() - timedelta(days=i)).isoformat()
        out.append(dict(day=d, label=d[5:], kcal=round(totals(d)["k"]), p=round(totals(d)["p"]), water=water(d)))
    return out
