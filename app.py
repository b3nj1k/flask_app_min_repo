from flask import Flask, jsonify, render_template

def create_app():
    app = Flask(__name__)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.get("/")
    def index():
        return render_template("index.html")

    return app

# Global app object for Gunicorn: `app:app`
app = create_app()

if __name__ == "__main__":
    # For local dev only; in production we use Gunicorn (started by systemd).
    app.run(host="0.0.0.0", port=5000, debug=False)
