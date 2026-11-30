from flask import Flask, request, Response
import os

app = Flask(__name__)

students = {
    "BFS/001": {"name": "SAMUEL", "class": "JSS2", "balance": 75000},
    "BFS/002": {"name": "HAPPINESS", "class": "JSS2", "balance": 50000},
    "BFS/003": {"name": "DAVID", "class": "JSS1", "balance": 0},
}

@app.route('/ussd', methods=['GET', 'POST'])
@app.route('/ussd/', methods=['GET', 'POST'])
def ussd():
    try:
        # AT can send as form, JSON, or URL - accept all 3
        text = ""
        if request.form:
            text = request.form.get("text", "")
        if not text and request.args:
            text = request.args.get("text", "")
        if not text:
            try:
                data = request.get_json(silent=True)
                if data:
                    text = data.get("text", "")
            except:
                pass
        if text is None:
            text = ""
        text = str(text).strip()

        parts = text.split("*") if text else []

        if text == "":
            response = "CON Welcome to H&S NURSERY AND PRIMARY SCHOOL\n1. Check Fees Balance\n2. Pay Fees"
        elif len(parts) == 1 and parts[0] == "1":
            response = "CON Enter Student ID\ne.g. BFS/001"
        elif len(parts) == 2 and parts[0] == "1":
            student_id = parts[1].upper().strip()
            student = students.get(student_id)
            if student:
                if student["balance"] == 0:
                    response = f"END {student['name']} ({student_id})\nClass: {student['class']}\nFees: PAID - Balance 0. Thank you!"
                else:
                    response = f"END {student['name']} ({student_id})\nClass: {student['class']}\nFees Balance: N{student['balance']:,}\nPlease pay at school office."
            else:
                response = "END Student ID not found. Please check and try again."
        elif len(parts) == 1 and parts[0] == "2":
            response = "END To pay fees, please visit H&S School office. Thank you!"
        else:
            response = "END Invalid choice. Please try again."

        return Response(response, status=200, mimetype='text/plain')
    except Exception as e:
        # Never return 500 - AT shows "technical problems" on 500
        print(f"USSD ERROR: {e}")
        return Response("CON Welcome to H&S NURSERY AND PRIMARY SCHOOL\n1. Check Fees Balance\n2. Pay Fees", status=200, mimetype='text/plain')

@app.route('/')
def home():
    return "H&S School USSD is working!"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
