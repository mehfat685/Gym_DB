# GymDB - Gymadministration

## 1. Projektbeskrivning

Det är en databas applikation för gymkedjor, vilket hanterar gym, gymkedjor, personal, medlemmar. träningspass och även bokningar.
Flera gymkedjor kan använda samma databas. Användarens roll bestämmer funktioner och uppgifter som är tillgängligt i applikationen.
Syftet med projektet är tillämpning av relationsdatabaser, SQL, CRUD, vyer, säkerhet, transaktioner samt backup.

## 2. Tekniker

- MYSQL 8.4 och docker compose
   
- python3.12 och MYSQL Connector/python
   
- DBeaver för databashantering och ER-diagram
   
- Pycharm för utveckling miljö


## 3. Databasstruktur
  
Database består av sju tabeller bland annat 
Gyms, GymBranches, Users, 
Members, TrainingClasses, TrainingSessions, Bookings.

Varje gymkedja kan ha filialer (1:N). En filial kan ha flera användare och tränningspass. En användare kan ha högst en profil som medlem och relationen mellan medlammar och tränningspass är många till många(M:N) och hanteras genom bokning, som har en sammansatt primärnykel(member_id, session_id).
Detta förhindrar dubbel bokningar för samma medlem och pass.

primärnycklar, främmande nycklar, unique och check används för att säkerställa data integritet. Användare och medlemar är i separata tabeller efterssom alla användare är inte gymmedlem.

För att se hela databasstrukturen finns ER diagram och schema.sql befogade i projekt filen. queries.sql består av exempel på CRUD, where, like, sortering, paginering, join och group by. 
Databasen har fem vyer för medlems information, tillgängliga platser, bokningar och statistiks samt en begränsad rapportvy.

## 4. Installation och körning

För att kunna köra projektet behövs installation av Docker Desktop, Python, DBeaver. sedan öppna powershell och gå i ditt projekts huvud mapp genom cd. 
starta Docker desktop och i powershell skriv "docker compose up -d " och sedan "docker composeps". 
Öppna DBeaver och skapa ett nytt koppling till 127.0.0.1, port 3317, som root. Test lösnordet finns i compose.yaml.

Efter anslutningen kör SQL filer i DBeaver i ordning som anges nedan. 
- schema.sql- den skapar databasen.
- data.sql - den lägger in testdata i databasen. 
- views.sql - den skapar applikations vyer.
- security.sql - den skapar databaskonton, rapportvyn och rättigheter.
 
Instruktionen är för första installationen, kör inte data.sql varje gång. queries.sql är en separat samling exempel.
 Sedan skapa app/config.json först från exempelkonfigurationen på det sättet skriv "copy-Item .\app\config.example.json .\app\config.json" i powershell och sedan installera python genom powershell skriv dessa kommando "python -m venv .venv" ".\.venv\Scripts\Activate.ps1" "python -m pip install -r requirements.txt".
Kontrollera värdena i config.json:host 127.0.0.1 port 3317 och användare gym_app och lösnordet enligt security.sql. Applikationen använder gymdb och använd inte root i applikationen.
Starta applikation "python app/main.py". logga in med följande epost address. De är testdata. 
superadmin - superadmin@example.com  , admin erik@example.com, staff oscar@example.com, member adam@example.com  , test lösnordet är GymTest2026!. Se data.sql för ursprungliga testdata.

## 5. Användarroller

- superadmin: hanterar gymkedjor, filialer och administratörer samt ser statistik.
- admin: hanterar filialer , personal, medlemmar och träningspass inom sin egen gymkedja.
- staff: registrerar medlemmar, hanterar pass, ser bokningar på sin filial.
- Member: ser och kan uppdatera egna kontaktuppgifter, bokar och avbokar samt ser egna bokningar.

## 6. Säkerhets och transaktioner

Lösnord lagras som saltade hashvärden med PBKDF2-HMAC-SHA256.
Användaren skickas som parametrar(%s) i SQL-frågor för att motverka sql injektion. 

Applikationskontot gym_app har begränsade rättigheter. gym_report_reader får endast läsa rapportvyn, som använder en låst vyvägare (gym_view_owner) med begränsade kolumnrättigheter.
Roots används för administration, backup och restore.
Transaktioner använder Commit och rollback. vid bokning låses tränningspasset med Select för update innan kapacitet och befintliga bokning kontrolleras. Ett exempel på hanterat fel är om en medlem försöker boka ett fullt pass nekas bokningen.

## 7. Backup och återställning

Back testas på en separat MYSQL instans som lektion 8 och mest av koden är från kurs material och lärarens zip filer. 
Originaldatabasen använder port 3317 och återställningsservern port är 3318 med separata datavolymer.
starta återställningsservern och kontrollera att den är healthy.
- docker compose up -d restore
- docker compose ps
- python backup_restore.py backup
- python backup_restore.py restore
- python backup_restore.py verify

backup skapar backup/GymDB.sql med mysqldump.
restore återställer databasen på den tomma målservern och återskapar vyägaren med hjälp av de två SQL-filerna 12_restore-agare-FORE.sql och 13_restore_grants_EFTER.sql. 
verify jämför resultatet från sju tabeller och fem vyer samt kontrollerar att inga bokningar saknar en giltig medlem eller ett träningspass. 
Befintliga backupfiler skrivs inte över och en fylld måldatabas accepteras inte. ändra inte data mellan backup och verifering. App och rapportläsar konton måste återskapas separat med relevanta rättigheter från security.sql vid fullständig återställning.

## 8. Testning och begränsningar

projektet testats lokalt med använderroller, medlemsuppdatering, nekad bokning av fullt pass, databaskonton samt backup, restore och verify. Alla tabeller och vyer matchade och inga föräldralösa bokningar hittades.

Det är ett utbildningsprojekt med terminalgränssnitt. Roll och filialkontroll sker i python. lösnords inmatning kan vara synlig i terminalen. Veriferierng jämför data och vyresultat men inte alla schemadefinitioner och rättigheter. Lokala konfigurationer och backupfiler ska inte publiceras. De angivna lösnorden är endast för testmiljön.
Stoppa systemet utan att radera data med hjälp av kommandot: docker compose stop

