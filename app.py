from flask import Flask, request

app = Flask(__name__)

# Route 1: The Home Page
@app.route('/')
def home():
    return """
    <html>
        <body>
            <h1>Welcome to my Secure Web App</h1>
            <p>This is a static page served by Flask.</p>
            <a href="/greet?name=Stan">Click here to be greeted</a>
        </body>
    </html>
    """

# Route 2: The Greeting Page
@app.route('/greet')
def greet():
    # Get the 'name' parameter from the URL, default to 'Guest'
    user_name = request.args.get('name', 'Guest')
    return f"<h1>Hello, {user_name}!</h1><p>You just sent a GET request.</p>"

# Start the server
if __name__ == '__main__':
    app.run(debug=True)