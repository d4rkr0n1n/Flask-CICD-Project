from flask import Flask

# Create the Flask application instance
app = Flask(__name__)

# Define the homepage route
@app.route('/')
def home():
    return "<h1>Welcome to the Homepage!</h1>"

# Define the about page route
@app.route('/about')
def about():
    return "<h2>This is the About Us page.</h2>"

# Define a route that takes a variable
@app.route('/user/<name>')
def show_user_profile(name):
    # The 'name' variable is passed to the function
    return f"<h3>Hello, {name}!</h3>"

# This block ensures the server runs when the script is executed
if __name__ == '__main__':
    app.run(debug=True)