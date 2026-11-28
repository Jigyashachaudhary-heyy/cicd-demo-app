from flask import Flask

application = Flask(__name__)

@application.route("/")
def home():
    return """
    <h1>Version 2 - CI/CD Auto Deployment Successful!</h1>
<p>This update was automatically deployed after a GitHub commit.</p>
    """

if __name__ == "__main__":
    application.run(host="0.0.0.0", port=5000)
