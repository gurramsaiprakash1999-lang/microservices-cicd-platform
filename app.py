from flask import Flask, jsonify, render_template_string
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import time
import socket

app = Flask(__name__)

REQUEST_COUNT = Counter('app_requests_total', 'Total HTTP Requests Served by Microservice')

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Enterprise Microservices Platform</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background-color: #0b0f19; color: #e2e8f0; font-family: system-ui, sans-serif; }
        .card-custom { background: #1e293b; border: 1px solid #334155; border-radius: 12px; }
        .badge-live { background-color: #10b981; color: white; padding: 6px 14px; border-radius: 20px; }
    </style>
</head>
<body>
    <div class="container py-5">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <h2>🚀 Enterprise Microservices CI/CD Platform</h2>
            <span class="badge-live">Version 1.0.0 - Rolling Deployment Active</span>
        </div>
        <div class="row g-4">
            <div class="col-md-6">
                <div class="card-custom p-4">
                    <h5>Pod Hostname</h5>
                    <h3 class="text-info">{{ hostname }}</h3>
                </div>
            </div>
            <div class="col-md-6">
                <div class="card-custom p-4">
                    <h5>Microservice Status</h5>
                    <h3 class="text-success">HEALTHY (200 OK)</h3>
                </div>
            </div>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    REQUEST_COUNT.inc()
    return render_template_string(HTML_TEMPLATE, hostname=socket.gethostname())

@app.route('/health')
def health():
    return jsonify(status="UP", timestamp=time.time()), 200

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
