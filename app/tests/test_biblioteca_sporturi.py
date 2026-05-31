from app.lib import biblioteca_sporturi as bs


def test_functie_1_returneaza_html():
    rezultat = bs.functie_1_handbal()
    assert len(rezultat) > 0
    assert "<h2>" in rezultat


def test_functie_1_contine_reguli():
    rezultat = bs.functie_1_handbal()
    assert "Număr jucători" in rezultat
    assert "Meciul durează" in rezultat


def test_functie_2_returneaza_lista():
    rezultat = bs.functie_2_handbal()
    assert "<ul>" in rezultat
    assert "</ul>" in rezultat


def test_functie_2_contine_competitii():
    rezultat = bs.functie_2_handbal()
    assert "Campionatul Mondial" in rezultat
    assert "Liga Campionilor" in rezultat
