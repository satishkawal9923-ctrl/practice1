  name: Build
  run: npm run build

from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
        <!DOCTYPE html>
        <html>
        <head>
            <title>My Python Frontend</title>
            <style>
                body { font-family: Arial, sans-serif; background-color: #f4f4f4; text-align: center; }
                h1 { color: #333; }
                button { padding: 10px 20px; margin-top: 20px; }
            </style>
        </head>
        <body>
            <h1>Welcome to My Python Frontend Page</h1>
            <p>This page is served using Flask!</p>
            <button onclick="alert('Button clicked!')">Click Me</button>
        </body>
        </html>
    """)

if __name__ == "__main__":
    app.run(debug=True)
