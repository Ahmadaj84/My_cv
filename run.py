from flask import Flask, render_template

# Create a Flask application instance
app = Flask(__name__)

# Define a route for the home page
@app.route('/')
def home():
    # Render the index.html template
    return render_template('index.html')

# Define a route for the home page
@app.route('/cv2')
def cv2():
    # Render the c-v-page-2 template
    return render_template('c-v-page-2.html')

@app.route('/portfolio')
def portfolio():
    # Render the portfolio.html
    return render_template('portfolio.html')

# Run the Flask application if this file is executed directly
if __name__ == '__main__':
    app.run(debug=True)
