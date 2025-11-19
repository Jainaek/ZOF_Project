# app.py
from flask import Flask, render_template, request
import ZOF_CLI  # import all six methods

app = Flask(__name__)

# Example fixed-point functions dictionary
fixed_point_functions = {
    "x^2 - 3": lambda x: (3 + x**2)**0.5,  # example: x = sqrt(3 + x^2)
    # Add more fixed-point functions here if needed
}

@app.route("/", methods=['GET', 'POST'])
def index():
    result = ""
    if request.method == 'POST':
        method = request.form.get('method', '').strip()
        coeffs_text = request.form.get('coeffs', '').strip()
        guess_text = request.form.get('guess', '').strip()
        delta_text = request.form.get('delta', '').strip()
        tol_text = request.form.get('tol', '').strip()
        max_iter_text = request.form.get('max_iter', '').strip()
        fixed_func_name = request.form.get('fixed_func', '').strip()

        # Convert coefficients to list of floats
        coeffs = []
        if coeffs_text:
            try:
                coeffs = [float(x.strip()) for x in coeffs_text.split(',') if x.strip()]
            except:
                result = "Invalid coefficients. Please enter numbers separated by commas."

        # Convert guesses to floats
        guesses = []
        if guess_text:
            try:
                guesses = [float(x.strip()) for x in guess_text.split(',') if x.strip()]
            except:
                result = "Invalid guess values. Please enter numbers separated by commas."

        # Delta for Modified Secant
        delta = float(delta_text) if delta_text else 0.01

        # Tolerance
        tol = float(tol_text) if tol_text else 0.0001

        # Max iterations
        max_iter = int(max_iter_text) if max_iter_text else 50

        # Only attempt method if no input errors
        if not result:
            try:
                if method == "bisection":
                    if len(guesses) < 2:
                        result = "Bisection requires two initial guesses (a,b)."
                    else:
                        result = ZOF_CLI.bisection_method(coeffs, guesses[0], guesses[1], tol, max_iter)

                elif method == "regula_falsi":
                    if len(guesses) < 2:
                        result = "Regula Falsi requires two initial guesses (a,b)."
                    else:
                        result = ZOF_CLI.regula_falsi_method(coeffs, guesses[0], guesses[1], tol, max_iter)

                elif method == "secant":
                    if len(guesses) < 2:
                        result = "Secant requires two initial guesses (x0,x1)."
                    else:
                        result = ZOF_CLI.secant_method(coeffs, guesses[0], guesses[1], tol, max_iter)

                elif method == "newton":
                    if len(guesses) < 1:
                        result = "Newton-Raphson requires one initial guess (x0)."
                    else:
                        result = ZOF_CLI.newton_raphson_method(coeffs, guesses[0], tol, max_iter)

                elif method == "fixed_point":
                    if fixed_func_name not in fixed_point_functions:
                        result = "Select a valid fixed-point function."
                    elif len(guesses) < 1:
                        result = "Fixed Point Iteration requires one initial guess."
                    else:
                        g = fixed_point_functions[fixed_func_name]
                        result = ZOF_CLI.fixed_point_method(g, guesses[0], tol, max_iter)

                elif method == "modified_secant":
                    if len(guesses) < 1:
                        result = "Modified Secant requires one initial guess (x0)."
                    else:
                        result = ZOF_CLI.modified_secant_method(coeffs, guesses[0], delta, tol, max_iter)

                else:
                    result = "Invalid method selected."

            except Exception as e:
                result = f"Error during computation: {str(e)}"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)

