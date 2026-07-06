from flask import Flask, request, render_template
import math

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('calculator.html', result=None)

@app.route('/calculate', methods=['POST'])
def calculate():
    expression = request.form.get("expression", "")
    try:
        result = eval(expression, {"__builtins__": None}, {"math": math})
    except Exception:
        result = "Error"
    return render_template('calculator.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
