"""NutriMate - Personal Diet & Meal Agent.  Run: pip install -r requirements.txt && python app.py"""
import os
from flask import Flask
import config, database
from routes import dashboard, plan, log, water, calculator, history, agent_page, settings


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = config.SECRET_KEY
    database.init_db()
    app.teardown_appcontext(database.close_db)
    app.context_processor(lambda: dict(S=database.get_settings()))
    for m in (dashboard, plan, log, water, calculator, history, agent_page, settings):
        app.register_blueprint(m.bp)
    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() in ("1", "true", "yes")
    app.run(host="0.0.0.0", port=port, debug=debug)
