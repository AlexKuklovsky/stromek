import os
import logging
from datetime import datetime
from typing import Any, List

from flask import Flask, render_template, request

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def create_app() -> Flask:
    """Create and configure the Flask application.

    The route is registered here so the returned app is ready to run or
    to be used by a WSGI server / test harness.
    """
    app = Flask(__name__)

    @app.route("/", methods=("GET",))
    def index() -> Any:
        # Read selections from the query string so multiple checkboxes
        # produce multiple `decorations` values: ?decorations=balls&decorations=chain
        selections: List[str] = request.args.getlist("decorations")
        logger.info(f"Řádek 25: selections = {selections}")

        # Build list of overlay image paths based on selections
        overlays: List[str] = []
        for dec in selections:
            logger.debug(f"Kontroluji dekoraci: {dec}")
            if dec in ("balls", "chain", "candles"):
                overlay_path = f"images/{dec}.png"
                overlays.append(overlay_path)
                logger.info(f"Přidáno overlay: {overlay_path}")
            else:
                logger.warning(f"Neznámá dekorace ignorována: {dec}")

        logger.info(f"Finální overlays seznam: {overlays}")

        if selections:
            message = "Vybral(a) jste: " + ", ".join(selections)
        else:
            message = "Vyberte dekorace pro stromek."

        logger.info(f"Vykresluji template s: selections={selections}, overlays={overlays}")

        return render_template(
            "index.html",
            title="Stromek",
            message=message,
            selections=selections,
            overlays=overlays,
            current_year=datetime.now().year,
        )

    return app


if __name__ == "__main__":
    # Read simple runtime configuration from environment variables so
    # running locally and in production is easy to control.
    host = os.environ.get("FLASK_RUN_HOST", "127.0.0.1")
    port = int(os.environ.get("FLASK_RUN_PORT", 5000))
    debug_env = os.environ.get("FLASK_DEBUG", None)
    debug = True if debug_env is None else debug_env.lower() in ("1", "true", "yes")

    app = create_app()
    app.run(host=host, port=port, debug=debug)