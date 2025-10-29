#!/usr/bin/env python3
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return '''
    <h1>LTV Analytics Platform - Test</h1>
    <p>The app is working!</p>
    <a href="/upload">Go to Upload</a>
    '''

@app.route('/upload')
def upload():
    return '''
    <h1>Upload Test Page</h1>
    <p>Upload functionality test</p>
    <form method="POST" enctype="multipart/form-data" action="/upload">
        <input type="file" name="file" accept=".csv,.xlsx">
        <button type="submit">Upload</button>
    </form>
    '''

if __name__ == '__main__':
    print("Starting test version...")
    app.run(host='0.0.0.0', port=8080, debug=False)
