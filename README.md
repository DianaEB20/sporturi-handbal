# Handbal - Buligan Diana

## Dezvoltator

- **Nume:** Buligan Diana
- **Grupa:** 442D
- **Element alocat:** Handbal

## Descriere generală

Aplicația prezintă informații despre handbal folosind Flask.

Sunt implementate următoarele rute:

- /sporturi
- /sporturi/handbal
- /sporturi/handbal/functie_1_handbal
- /sporturi/handbal/functie_2_handbal

## Funcții

### functie_1_handbal()

Afișează reguli de bază ale handbalului:
- număr de jucători
- durata unui meci

### functie_2_handbal()

Afișează competiții importante:
- Campionatul Mondial
- Liga Campionilor


## Testare

Pentru rularea testelor:

```bash
pytest
```

Rezultat:

```text
4 passed
```

## Capturi de ecran

### Pagina Sporturi
![Sporturi](doc/screenshots/sporturi.png)

### Pagina Handbal
![Handbal](doc/screenshots/handbal.png)

### Reguli
![Reguli](doc/screenshots/reguli.png)

### Competiții
![Competitii](doc/screenshots/competitii.png)

### Teste pytest
![Pytest](doc/screenshots/pytest.png)

### Docker
![Docker](doc/screenshots/docker.png)

## Concluzii

- **Dezvoltare modulară:** aplicație Flask cu separarea datelor și logicii în fișiere dedicate.
- **Portabilitate:** Docker asigură rularea consistentă indiferent de mediu.
- **Automatizare:** Jenkins poate automatiza testarea și deploy-ul aplicației.
- **Asigurarea calității:** pytest și pylint sunt utilizate pentru verificarea codului.

## Bibliografie

- https://flask.palletsprojects.com/
- https://docs.docker.com/
- https://www.jenkins.io/doc/
- https://docs.pytest.org/
- https://pylint.readthedocs.io/
