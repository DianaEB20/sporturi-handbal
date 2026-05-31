from flask import Flask, redirect
from app.lib.biblioteca_sporturi import (
    functie_1_handbal,
    functie_2_handbal,
)
app = Flask(__name__)


def pagina(titlu, continut):
    return f"""
    <html>
    <head>
        <title>{titlu}</title>
        <style>
            body {{
                font-family: Arial;
                background-color: #eaf4ff;
                padding: 30px;
            }}
            .container {{
                background: white;
                padding: 30px;
                border-radius: 10px;
                max-width: 900px;
                margin: auto;
            }}
            a {{
                background: #2563eb;
                color: white;
                padding: 10px;
                text-decoration: none;
                border-radius: 5px;
                margin-right: 10px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            {continut}
        </div>
    </body>
    </html>
    """


@app.route("/sporturi")
def sporturi():
    return pagina(
        "Sporturi",
        """
        <h1>Sporturi</h1>
        <p>Sportul ales este handbal.</p>
        <a href="/sporturi/handbal">Handbal</a>
        """
    )


@app.route("/sporturi/handbal")
def handbal():
    return pagina(
        "Handbal",
        """
        <h1>Handbal</h1>
        <p>Handbalul este un sport de echipă foarte popular în Europa.</p>

        <a href="/sporturi/handbal/functie_1_handbal">
            Reguli
        </a>

        <a href="/sporturi/handbal/functie_2_handbal">
            Competiții
        </a>

        <a href="/sporturi">
            Înapoi
        </a>
        """
    )


@app.route("/")
def index():
    return redirect("/sporturi")

@app.route("/sporturi/handbal/functie_1_handbal")
def ruta_functie_1_handbal():
    continut = "<h1>Reguli Handbal</h1>"
    continut += functie_1_handbal()
    continut += '<a href="/sporturi/handbal">Înapoi</a>'
    return pagina("Reguli", continut)


@app.route("/sporturi/handbal/functie_2_handbal")
def ruta_functie_2_handbal():
    continut = "<h1>Competiții Handbal</h1>"
    continut += functie_2_handbal()
    continut += '<a href="/sporturi/handbal">Înapoi</a>'
    return pagina("Competiții", continut)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5012)
