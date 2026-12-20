
from flask import Flask, render_template, jsonify

from os_module.process_summary import get_process_summary
from os_module.process_statistics import get_process_statistics
from os_module.execution_logs import get_execution_logs
from os_module.process_filter import get_processes_by_status
from os_module.process_timing import get_process_execution_times

from dbms_module.transactions import get_all_transactions


app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/api/processes")
def processes():
    try:
        return jsonify(get_process_summary())
    except Exception as error:
        return jsonify({"error": str(error)}), 500


@app.route("/api/statistics")
def statistics():
    try:
        return jsonify(get_process_statistics())
    except Exception as error:
        return jsonify({"error": str(error)}), 500


@app.route("/api/logs")
def logs():
    try:
        return jsonify(get_execution_logs())
    except Exception as error:
        return jsonify({"error": str(error)}), 500


@app.route("/api/transactions")
def transactions():
    try:
        return jsonify(get_all_transactions())
    except Exception as error:
        return jsonify({"error": str(error)}), 500


@app.route("/api/processes/filter/<status>")
def filter_processes(status):
    try:
        valid_statuses = [
            "READY", "RUNNING", "WAITING", "COMPLETED", "FAILED"
        ]

        status = status.upper()

        if status not in valid_statuses:
            return jsonify({"error": "Invalid process status"}), 400

        return jsonify(get_processes_by_status(status))

    except Exception as error:
        return jsonify({"error": str(error)}), 500


@app.route("/api/process-timing")
def process_timing():
    try:
        return jsonify(get_process_execution_times())
    except Exception as error:
        return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    app.run(debug=True)
