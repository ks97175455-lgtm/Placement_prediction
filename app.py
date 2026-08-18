from flask import Flask, render_template
import os

from load_data import (
    get_data_summary,
    get_duplicate_count
)

app = Flask(__name__, template_folder="Templates", static_folder="Static")


@app.route("/")
def index():
    return render_template(
        "dashboard.html",
        active="dashboard"
    )


@app.route("/data-loading")
def data_loading():
    error = None
    summary = None
    duplicate_count = None

    try:
        # Get basic dataset information and duplicates
        summary = get_data_summary()
        duplicate_count = get_duplicate_count()
    except FileNotFoundError as e:
        error = str(e)
    except Exception as e:
        error = f"Unexpected error: {e}"

    return render_template(
        "data_loading.html",
        active="data_loading",
        summary=summary,
        Duplicate_count=duplicate_count,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)