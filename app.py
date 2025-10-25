import random
from datetime import datetime
from flask import Flask, render_template

# Create the Flask application instance
app = Flask(__name__)

# Route for the home page
@app.route('/')
def index():
    # 1. Current Date
    current_date = datetime.now().strftime("%d-%m-%Y")
    
    # 2. Current Time (using UTC for cloud server standard)
    current_time = datetime.utcnow().strftime("%H:%M:%S")
    
    # 3. Random number (1 to 6)
    random_num = random.randint(1, 6)
    
    # Render the template with the utility data
    return render_template(
        'index.html',
        date=current_date,
        time=current_time,
        random_number=random_num
    )

if __name__ == '__main__':
    # Local run only (Render uses gunicorn)
    app.run(debug=True)
    