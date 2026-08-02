from flask import Flask, request, jsonify
from models import Expense
import service

app = Flask(__name__)


@app.route("/expenses", methods=["POST"])
def add_expense():
    data = request.get_json(silent=True) or {}
    errors = Expense.validate(data)
    if errors:
        return jsonify({"errors": errors}), 400
    expense = service.add_expense(data)
    return jsonify(expense), 201


@app.route("/expenses", methods=["GET"])
def get_expenses():
    category = request.args.get("category")
    return jsonify(service.get_expenses(category)), 200


@app.route("/expenses/total", methods=["GET"])
def get_total():
    category = request.args.get("category")
    return jsonify(service.get_total(category)), 200


@app.route("/expenses/summary/<int:year>/<int:month>", methods=["GET"])
def monthly_summary(year, month):
    if not (1 <= month <= 12):
        return jsonify({"error": "Month must be between 1 and 12"}), 400
    return jsonify(service.monthly_summary(year, month)), 200


@app.route("/expenses/<expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    if service.delete_expense(expense_id):
        return jsonify({"message": "Expense deleted"}), 200
    return jsonify({"error": "Expense not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
