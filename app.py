from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

if __name__ == '__main__':
    print('Starting main app on http://localhost:8000')
    print('Make sure to also run proxy_server.py on port 3001')
    app.run(host='0.0.0.0', port=8000, debug=True)
