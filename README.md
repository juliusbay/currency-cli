**Currency CLI**

Et simpelt Command Line Interface værktøj til valutaomregning ved brug af ExchangeRate API.

Programmet kan modtage en API-nøgle via kommandolinjen eller læse den fra en .env fil.

**Installation**

1. Klon repository:

git clone git@github.com:juliusbay/currency-cli.git

cd currency-cli
______________________________________________
2. Opret virtuelt miljø:

python -m venv venv
______________________________________________
3. Aktivér miljøet:

Mac/Linux:
source venv/bin/activate

Windows:
venv\Scripts\activate
______________________________________________
4. Installer dependencies:

pip install -r requirements.txt
______________________________________________

5. API nøgle

Du kan angive din API nøgle på to måder.

Mulighed 1 – Via kommandolinjen

python main.py --key DIN_API_NØGLE 100 USD EUR

Mulighed 2 – Via .env fil (anbefalet)

Opret en fil i root der hedder:

.env

Indsæt:

API_KEY=DIN_API_NØGLE (skal genereres fra https://www.exchangerate-api.com/)

Kør derefter programmet:

python main.py 100 USD EUR

Eksempel

python main.py 250 USD DKK

Programmet returnerer den omregnede værdi baseret på den aktuelle valutakurs.
______________________________________________

6. Virtuelt miljø

Projektet bruger et virtuelt miljø for at isolere dependencies.

For at aktivere miljøet hver gang du arbejder på projektet:

Mac/Linux:
source venv/bin/activate

Windows:
venv\Scripts\activate
______________________________________________
7. Dependencies

Projektet bruger følgende pakker:

requests

python-dotenv

Disse installeres via requirements.txt.
