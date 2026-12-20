from flask import Flask, jsonify, request
import os
import socket
from datetime import datetime, timezone

app = Flask(__name__)

# Deployment version — set APP_VERSION in Azure App Service settings,
# or it falls back to an env var / default.
APP_VERSION = os.environ.get("APP_VERSION", "1.0.0")

# Hostname of the container / App Service instance (useful for debugging)
INSTANCE_NAME = os.environ.get("WEBSITE_INSTANCE_ID", socket.gethostname())


def get_client_ip():
    """
    Return the visitor's IP address.
    On Azure App Service the real client IP is usually in X-Forwarded-For.
    """
    xff = request.headers.get("X-Forwarded-For", "")
    if xff:
        # X-Forwarded-For can be a comma-separated list; first entry is the client
        return xff.split(",")[0].strip()
    return request.remote_addr or "unknown"


@app.route("/")
def home():
    client_ip = get_client_ip()
    user_agent = request.headers.get("User-Agent", "unknown")
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    # Responsive HTML — works on PC and phone
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Azure CI/CD - Flask App</title>
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI",
                             Roboto, Helvetica, Arial, sans-serif;
                margin: 0;
                padding: 20px;
                background: #f5f7fa;
                color: #1f2937;
            }}
            .card {{
                max-width: 640px;
                margin: 0 auto;
                background: #ffffff;
                border-radius: 12px;
                padding: 24px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.08);
            }}
            h1 {{
                font-size: 1.5rem;
                margin: 0 0 8px 0;
                color: #0078d4;
            }}
            p {{ margin: 8px 0; line-height: 1.5; }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin-top: 16px;
                font-size: 0.95rem;
            }}
            td {{
                padding: 8px 6px;
                border-bottom: 1px solid #e5e7eb;
                vertical-align: top;
                word-break: break-word;
            }}
            td.label {{
                color: #6b7280;
                width: 38%;
                white-space: nowrap;
            }}
            td.value {{ font-weight: 500; }}
            .badge {{
                display: inline-block;
                padding: 2px 8px;
                border-radius: 999px;
                background: #dbeafe;
                color: #1e40af;
                font-size: 0.8rem;
                font-weight: 600;
            }}
            @media (max-width: 480px) {{
                .card {{ padding: 16px; }}
                h1 {{ font-size: 1.25rem; }}
                td.label {{ width: 45%; }}
            }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Hello Azure CI/CD!</h1>
            <p>Python Flask application is running.</p>

            <table>
                <tr>
                    <td class="label">Your IP address</td>
                    <td class="value">{client_ip}</td>
                </tr>
                <tr>
                    <td class="label">App version</td>
                    <td class="value"><span class="badge">v{APP_VERSION}</span></td>
                </tr>
                <tr>
                    <td class="label">Instance</td>
                    <td class="value">{INSTANCE_NAME}</td>
                </tr>
                <tr>
                    <td class="label">Server time</td>
                    <td class="value">{now}</td>
                </tr>
                <tr>
                    <td class="label">Your device</td>
                    <td class="value">{user_agent}</td>
                </tr>
            </table>

            <p style="margin-top:16px;">
                <a href="/api">/api</a> &nbsp;|&nbsp;
                <a href="/health">/health</a>
            </p>
        </div>
    </body>
    </html>
    """


@app.route("/api")
def api():
    return jsonify({
        "message": "Hello from Azure",
        "status": "running",
        "client_ip": get_client_ip(),
        "version": APP_VERSION,
        "instance": INSTANCE_NAME,
        "server_time": datetime.now(timezone.utc).isoformat(),
    })


@app.route("/health")
def health():
    """Simple health check endpoint for Azure App Service."""
    return jsonify({"status": "healthy", "version": APP_VERSION}), 200


if __name__ == "__main__":
    # For local testing only. On Azure, the platform sets the port via PORT
    # and runs the app through gunicorn, so this block is not used there.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)