# app.py
from flask import Flask

# create flask app
app = Flask(__name__)

# create home page route
@app.route('/')
def home():
    return '''
    <html>
        <head>
            <title>My Simple Flask Page</title>
        </head>
        <body style="font-family: Arial; text-align: center; margin-top: 100px;">
            <h2>Welcome to My First Flask Web Page!</h2>
            <p>This page is running using Flask and Python (.py file).</p>
            <a href="/about">Go to About Page</a>
        </body>
    </html>
    '''

# another route
@app.route('/about')
def about():
    return '''
    <html>
        <head><title>About Page</title></head>
        <body style="font-family: Arial; text-align: center; margin-top: 100px;">
            <h2>About Page</h2>
            <p>This is a simple Flask demo with two pages.</p>
            <a href="/">Back to Home</a>
        </body>
    </html>
    '''

# run app
if __name__ == '__main__':
    app.run(debug=True)
