from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>DevOps Assignment - Docker App</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                text-align: center;
                padding: 50px;
                background-color: #f0f0f0;
            }
            .container {
                background-color: white;
                padding: 40px;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                max-width: 600px;
                margin: 0 auto;
            }
            h1 {
                color: #333;
                margin-bottom: 20px;
            }
            p {
                color: #666;
                font-size: 18px;
                line-height: 1.6;
            }
            .highlight {
                color: #007bff;
                font-weight: bold;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Hello World!</h1>
            <p>Welcome to the <span class="highlight">DevOps Assignment</span> Docker containerized application.</p>
            <p>This Python Flask application is running inside a Docker container and demonstrates containerization practices.</p>
            <p><strong>Container ID:</strong> {{ container_id }}</p>
        </div>
    </body>
    </html>
    '''.replace('{{ container_id }}', 'Running in Docker Container')

@app.route('/health')
def health():
    return {'status': 'healthy', 'service': 'flask-app'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
