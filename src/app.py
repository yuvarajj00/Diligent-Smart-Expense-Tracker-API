from flask import Flask, request, jsonify
from src.models import Expense
from src import service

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


@app.route("/expenses/<expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    if service.delete_expense(expense_id):
        return jsonify({"message": "Expense deleted"}), 200
    return jsonify({"error": "Expense not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
