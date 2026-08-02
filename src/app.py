from flask import Flask, request, jsonify
from flasgger import Swagger
from models import Expense
import service

app = Flask(__name__)

Swagger(app, template={
    "info": {
        "title": "Smart Expense Tracker API",
        "description": "REST API to manage personal expenses",
        "version": "1.0.0",
    },
    "consumes": ["application/json"],
    "produces": ["application/json"],
})


@app.route("/expenses", methods=["POST"])
def add_expense():
    """
    Add a new expense
    ---
    tags: [Expenses]
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required: [title, amount, category, date]
          properties:
            title:
              type: string
              example: Lunch
            amount:
              type: number
              example: 250
            category:
              type: string
              example: Food
            date:
              type: string
              format: date
              example: "2026-08-01"
    responses:
      201:
        description: Expense created
      400:
        description: Validation error
    """
    data = request.get_json(silent=True) or {}
    errors = Expense.validate(data)
    if errors:
        return jsonify({"errors": errors}), 400
    expense = service.add_expense(data)
    return jsonify(expense), 201


@app.route("/expenses", methods=["GET"])
def get_expenses():
    """
    Get all expenses, optionally filtered by category
    ---
    tags: [Expenses]
    parameters:
      - in: query
        name: category
        type: string
        required: false
        example: Food
    responses:
      200:
        description: List of expenses
    """
    category = request.args.get("category")
    return jsonify(service.get_expenses(category)), 200


@app.route("/expenses/total", methods=["GET"])
def get_total():
    """
    Get total expense amount, optionally filtered by category
    ---
    tags: [Expenses]
    parameters:
      - in: query
        name: category
        type: string
        required: false
        example: Food
    responses:
      200:
        description: Total amount
        schema:
          type: object
          properties:
            total:
              type: number
              example: 550.0
            category:
              type: string
              example: Food
    """
    category = request.args.get("category")
    return jsonify(service.get_total(category)), 200


@app.route("/expenses/summary/<int:year>/<int:month>", methods=["GET"])
def monthly_summary(year, month):
    """
    Get a monthly expense summary broken down by category
    ---
    tags: [Expenses]
    parameters:
      - in: path
        name: year
        type: integer
        required: true
        example: 2026
      - in: path
        name: month
        type: integer
        required: true
        example: 8
    responses:
      200:
        description: Monthly summary
        schema:
          type: object
          properties:
            year:
              type: integer
              example: 2026
            month:
              type: integer
              example: 8
            total:
              type: number
              example: 550.0
            count:
              type: integer
              example: 3
            by_category:
              type: object
              example: {"Food": 500.0, "Transport": 50.0}
      400:
        description: Invalid month
    """
    if not (1 <= month <= 12):
        return jsonify({"error": "Month must be between 1 and 12"}), 400
    return jsonify(service.monthly_summary(year, month)), 200


@app.route("/expenses/<expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    """
    Delete an expense by ID
    ---
    tags: [Expenses]
    parameters:
      - in: path
        name: expense_id
        type: string
        required: true
        example: 3f2a1b-...
    responses:
      200:
        description: Expense deleted
      404:
        description: Expense not found
    """
    if service.delete_expense(expense_id):
        return jsonify({"message": "Expense deleted"}), 200
    return jsonify({"error": "Expense not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
