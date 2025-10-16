from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    if request.method == 'POST':
        date1_str = request.form['date1']
        date2_str = request.form['date2']

        try:
            # Convert input strings to datetime objects
            date1 = datetime.strptime(date1_str, '%Y-%m-%d')
            date2 = datetime.strptime(date2_str, '%Y-%m-%d')

            # Calculate the difference in days
            diff = abs((date2 - date1).days)
            result = f"The difference between {date1_str} and {date2_str} is {diff} days."
        except ValueError:
            result = "Invalid date format. Please use YYYY-MM-DD."

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
