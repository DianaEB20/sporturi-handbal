REGULI = [
    {
        "nume": "Număr jucători",
        "descriere": "O echipă are 7 jucători pe teren."
    },
    {
        "nume": "Durata",
        "descriere": "Meciul durează 60 de minute."
    }
]

COMPETITII = [
    (
        "Campionatul Mondial",
        "Cea mai importantă competiție internațională."
    ),
    (
        "Liga Campionilor",
        "Competiția principală a cluburilor europene."
    )
]


def functie_1_handbal():
    html = "<h2>Reguli de bază</h2>"

    for regula in REGULI:
        html += (
            f"<p><b>{regula['nume']}</b>: "
            f"{regula['descriere']}</p>"
        )

    return html


def functie_2_handbal():
    html = "<h2>Competiții importante</h2><ul>"

    for titlu, descriere in COMPETITII:
        html += f"<li><b>{titlu}</b>: {descriere}</li>"

    html += "</ul>"

    return html
