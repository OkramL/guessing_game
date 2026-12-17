# Arva ära mäng (OOP ja SQLite)

## 1. Rakenduse kirjeldus

Tegemist on objektorienteeritud programmeerimise (OOP) põhimõtetel loodud konsoolipõhise äraarvamise mänguga.

Arvuti genereerib juhusliku täisarvu vahemikus 1–100 (kaasa arvatud). Mängija ülesanne on arvuti mõeldud arv ära arvata. Mängijale antakse teada, kas sisestatud arv on liiga suur, liiga väike või õige.

Rakenduse peamenüüs on kolm valikut:

1. Alusta mängu
2. Edetabel
3. Välju mängust

Praeguses versioonis on mängu põhiloogika valmis, kuid edetabeli funktsionaalsus puudub.

## 2. Olemasolevad failid

| Fail | Kirjeldus |
| --- | --- |
| `main.py` | Rakenduse käivitamine ja peamenüü |
| `game.py` | Klass `Game` ja mängu loogika |
| `README.md` | Rakenduse ja ülesande kirjeldus |

Täpsem informatsioon klasside, meetodite ja funktsioonide kohta on olemas programmikoodis docstring'idena.

## 3. Ülesanne

Sinu ülesanne on täiendada olemasolevat rakendust, kasutades objektorienteeritud programmeerimise põhimõtteid ning SQLite'i andmebaasi. Ülesande lahendamiseks tuleb olemasolevat programmikoodi muuta ja täiendada ning luua vajalikud uued klassid, meetodid ja failid. Olemasolev mängu funktsionaalsus peab seejuures säilima.

### 3.1. Katsete loendamine

- Iga korrektselt sisestatud täisarv vahemikus 1–100 loetakse üheks katseks.
- Teksti, tühja sisestust, murdarvu ning väljaspool lubatud vahemikku olevat arvu katseks ei loeta. Näiteks `tere`, `12.5`, `0` ja `101` ei suurenda katsete arvu.
- Õige arvu sisestamine loetakse samuti katseks.
- Mängu lõppemisel kuvatakse katsete koguarv.
- Uue mängu alustamisel algab katsete loendamine nullist.

Näiteks:

```text
Sisesta number: 50
Liiga suur!
Sisesta number: tere
Palun sisesta täisarv!
Sisesta number: 25
Liiga väike!
Sisesta number: 37
Õige! Arvasid numbri ära!
Arvasid numbri ära 3 katsega.
Mäng lõppes!
```

### 3.2. Petukoodi lisamine

Lisa mängule petukood `backdoor`. Kui mängija sisestab numbri asemel teksti `backdoor`, kuvatakse talle arvuti mõeldud salajane arv.

- Mäng ei lõppe automaatselt.
- Mängija peab mängu lõpetamiseks õige arvu ise sisestama.
- Petukoodi sisestamist ei loeta äraarvamiskatseks.
- Mäng peab jätma meelde, et mängija kasutas petukoodi.
- Petukoodi kasutanud mängija tulemust edetabelisse ei salvestata.

Näiteks:

```text
Sisesta number: 50
Liiga suur!
Sisesta number: backdoor
Arvuti mõeldud number on 37.
Sisesta number: 37
Õige! Arvasid numbri ära!
Arvasid numbri ära 2 katsega.
Kasutasid petukoodi.
Sinu tulemust edetabelisse ei lisata.
Mäng lõppes!
```

Uue mängu alustamisel ei tohi eelmise mängu petukoodi kasutamine uut mängu mõjutada.

### 3.3. Andmebaasi loomine

Loo programmi **DB Browser for SQLite** abil SQLite'i andmebaas mängutulemuste salvestamiseks.

Andmebaasi failinimi: `guessing_game.db`

Salvesta andmebaas projekti kausta ning loo selles tabel edetabeli jaoks. Iga mängutulemuse kohta peab olema võimalik salvestada vähemalt järgmine informatsioon:

- Tulemuse unikaalne ID.
- Mängija nimi.
- Katsete arv.
- Mängu lõpetamise kuupäev ja kellaaeg.

Tabeli nime, veergude nimed ja sobivad andmetüübid vali ise.

> [!IMPORTANT]
> Andmebaas ja tabel tuleb luua DB Browser for SQLite abil, mitte Pythoni programmikoodiga. Pythonis tuleb realiseerida ühenduse loomine olemasoleva andmebaasiga ning tulemuste salvestamine ja lugemine.

Kuupäev ja kellaaeg salvesta andmebaasi kujul `AAAA-KK-PP HH:MM:SS`, näiteks `2026-12-17 10:15:32`. Kasutajale tuleb kuupäev ja kellaaeg kuvada kujul `PP.KK.AAAA HH:MM:SS`, näiteks `17.12.2026 10:15:32`.

### 3.4. Mängutulemuse salvestamine

Kui mängija arvab õige arvu ära ilma petukoodi kasutamata, küsitakse temalt nime. Seejärel salvestatakse mängija tulemus andmebaasi.

Mängija nimi ei tohi olla tühi ega koosneda ainult tühikutest.

Näiteks:

```text
Õige! Arvasid numbri ära!
Arvasid numbri ära 5 katsega.
Sisesta oma nimi: Mari
Sinu tulemus lisati edetabelisse.
Mäng lõppes!
```

Kui mängija kasutas mängu jooksul petukoodi, siis tema nime ei küsita ning tulemust andmebaasi ei salvestata.

### 3.5. Edetabeli kuvamine

Muuda peamenüü teine valik (Edetabel) toimivaks. Edetabeli valimisel loetakse tulemused SQLite'i andmebaasist ning kuvatakse kasutajale kümme parimat tulemust (TOP 10).

Edetabelis kuvatakse:

- Koht edetabelis.
- Mängija nimi.
- Katsete arv.
- Kuupäev ja kellaaeg kujul `PP.KK.AAAA HH:MM:SS`.

Parem tulemus on see, mille puhul kasutati vähem katseid. Võrdse katsete arvu korral kuvatakse varasem tulemus eespool.

Näiteks:

```text
----------------- EDETABEL ------------------
Koht Nimi          Katsed  Kuupäev ja kellaaeg
1.   Mari               3  17.12.2026 10:15:32
2.   Jüri               4  17.12.2026 10:20:15
3.   Kati               5  17.12.2026 10:25:41
4.   Peeter             7  17.12.2026 10:30:12
---------------------------------------------
```

Kui andmebaasis ei ole ühtegi tulemust, kuvatakse kasutajale vastav teade. Pärast edetabeli kuvamist peab kasutaja jõudma tagasi peamenüüsse.

### 3.6. Klasside loomine

Täienda olemasolevat klassi `Game` ning loo vähemalt üks uus klass. Uute klasside arv, nimed, atribuudid ja meetodid otsusta ise.

- Igal klassil peab olema kindel ülesanne.
- Andmebaasiga seotud tegevused peavad asuma selleks ettenähtud klassis.
- Iga klass peab asuma eraldi Pythoni failis.
- Igal meetodil peab olema võimalikult konkreetne ülesanne.
- Väldi sama programmikoodi kordamist erinevates kohtades.
- Fail `main.py` peab jääma eelkõige rakenduse juhtimiseks.

### 3.7. Andmebaasi turvalisus ja vigade käsitlemine

- Kasuta Pythoni moodulit `sqlite3`.
- Kasuta SQL-päringutes parameetreid.
- Ära koosta kasutaja sisestatud andmetest SQL-lauseid f-string'i või stringide liitmise abil.
- Kasuta vajadusel `try-except` konstruktsiooni.
- Hoolitse selle eest, et andmebaasiühendused suletakse korrektselt.
- Andmebaasiga seotud vea korral kuva kasutajale arusaadav veateade.

## 4. Dokumentatsioon

Kõikidele uutele Pythoni failidele, klassidele, funktsioonidele ja meetoditele tuleb lisada docstring'id. Olemasoleva funktsiooni või meetodi muutmisel tuleb vajadusel täiendada ka selle docstring'i.

Kasuta olemasolevas programmikoodis kasutatud dokumentatsiooni vormistust. Täienda ka README-faili, lisades sinna enda loodud failide nimed ja lühikirjeldused.

## 5. Rakenduse testimine

Enne töö esitamist kontrolli, et kõik järgmised tingimused oleksid täidetud.

- [ ] Peamenüü kõik kolm valikut töötavad.
- [ ] Uue mängu alustamisel luuakse uus mänguobjekt.
- [ ] Teksti ja tühja sisestuse korral ei katke programmi töö.
- [ ] Arvud 1 ja 100 on lubatud sisestused.
- [ ] Arvud väljaspool lubatud vahemikku lükatakse tagasi.
- [ ] Katsete loendamine töötab korrektselt, vigaseid sisestusi ei loendata.
- [ ] Petukood `backdoor` töötab.
- [ ] Petukoodi kasutamine ei lõpeta mängu automaatselt.
- [ ] Petukoodi kasutamist ei loeta katseks.
- [ ] Petukoodi kasutanud mängija tulemust ei salvestata ja tema nime ei küsita.
- [ ] Ilma petukoodita mänginud kasutajalt küsitakse nime.
- [ ] Tühja nime ei ole võimalik salvestada.
- [ ] Andmebaas ja tabel on loodud DB Browser for SQLite abil.
- [ ] Mängutulemused salvestatakse andmebaasi.
- [ ] Edetabel kuvab kuni kümme parimat tulemust.
- [ ] Tulemused on edetabelis õiges järjekorras.
- [ ] Kuupäev ja kellaaeg kuvatakse kujul `PP.KK.AAAA HH:MM:SS`.
- [ ] Tulemused säilivad pärast rakenduse sulgemist.
- [ ] Uue mängu alustamisel lähtestatakse katsete arv ja petukoodi kasutamise olek.
- [ ] Kõik vajalikud docstring'id on olemas.

## 6. Lõpptulemus

Valmis rakendus peab olema toimiv objektorienteeritud äraarvamise mäng, mis võimaldab mängida korduvalt, salvestada tulemusi SQLite'i andmebaasi ning kuvada parimate mängijate edetabelit.

Rakenduse käivitamine:

```bash
python main.py
```

Ülesande lahendamiseks ei ole vaja paigaldada täiendavaid Pythoni teeke. Kõik vajalikud Pythoni moodulid kuuluvad standardteeki. Andmebaasi ja tabeli loomiseks on vajalik DB Browser for SQLite.

## 7. GitHubi repositooriumi seadistamine ja töö esitamine

Ülesanne tuleb lahendada enda GitHubi repositooriumis. Kui kloonisid õpetaja repositooriumi, on kohalik projekt esialgu seotud õpetaja GitHubi repositooriumiga. See ühendus tuleb eemaldada ja asendada ühendusega enda repositooriumiga.

### 7.1. Olemasoleva GitHubi ühenduse kontrollimine

Ava projekti kaust Visual Studio Code'is. Ava terminal menüüst **Terminal → New Terminal** ning veendu, et terminal asub projekti kaustas.

Kontrolli Giti olekut:

```bash
git status
```

Kontrolli olemasolevaid kaugühendusi (remote):

```bash
git remote -v
```

Näidisväljund:

```text
origin  https://github.com/opetaja/guessing_game.git (fetch)
origin  https://github.com/opetaja/guessing_game.git (push)
```

Kui kuvatakse õpetaja repositooriumi aadress, tuleb see ühendus eemaldada. Kui ühendus viitab juba sinu enda repositooriumile, ei ole seda vaja eemaldada.

Kui `git remote -v` ei väljasta midagi, puudub kaugühendus ja võid liikuda punkti 7.3 juurde. Kui `git status` annab teate `not a git repository`, kontrolli esmalt projekti kausta. Kui laadisid projekti alla ZIP-failina, ava õige kaust ja kasuta VS Code'i Source Control vaates valikut **Initialize Repository** ning tee esimene commit. Seejärel jätka punktist 7.3.

### 7.2. Õpetaja GitHubi ühenduse eemaldamine

Kui õpetaja repositooriumi ühenduse nimi on `origin`, eemalda see järgmise käsuga:

```bash
git remote remove origin
```

Kui ühendusel on teine nimi, kasuta käsus selle tegelikku nime. Kontrolli ka teisi võimalikke õpetaja repositooriumile viitavaid ühendusi.

Kontrolli tulemust uuesti:

```bash
git remote -v
```

Kui muid kaugühendusi ei ole, ei väljasta käsk midagi.

> [!IMPORTANT]
> Ära kustuta `.git` kausta. Käsk `git remote remove origin` eemaldab ainult kaugühenduse seadistuse, mitte projekti faile, kohalikke commit'e ega õpetaja GitHubi repositooriumi.

### 7.3. Enda GitHubi repositooriumi loomine Visual Studio Code'is (soovituslik)

1. Ava Visual Studio Code'is **Source Control** (`Ctrl+Shift+G`).
2. Kui projektis on salvestamata muudatusi, salvesta failid ning tee vajadusel commit.
3. Vali **Publish to GitHub** või **Publish Branch**. Vajadusel otsi Command Palette'i (`Ctrl+Shift+P`) kaudu käsku `Publish to GitHub`.
4. Logi vajadusel sisse oma GitHubi kontoga ja kinnita Visual Studio Code'i ligipääs.
5. Määra repositooriumi nimi, näiteks `guessing_game`.
6. Vali avalik repositoorium (**Publish to GitHub public repository**).
7. Oota, kuni projekt on GitHubi avaldatud.
8. Ava GitHub veebilehitsejas ja kontrolli, et repositoorium asub sinu konto all ning vajalikud failid on olemas.

Kui GitHubi avaldamise valikut ei kuvata, kontrolli GitHubi sisselogimist ja kaugühendusi. Vajadusel kasuta punktis 7.4 kirjeldatud käsurea varianti.

> [!WARNING]
> Avaliku (Public) repositooriumi sisu on kõigile nähtav. Ära lisa sinna paroole, ligipääsuvõtmeid ega isikuandmeid. Kasuta mängu testimisel väljamõeldud mängijanimesid. Kloonitud projekti varasem Git-ajalugu avaldatakse samuti.

### 7.4. Alternatiiv: enda GitHubi repositooriumi lisamine käsurealt

Kasuta seda varianti ainult siis, kui Visual Studio Code'i kaudu avaldamine ei õnnestu või oskad Gitiga käsurealt töötada. Kui punkt 7.3 õnnestus, jäta see punkt vahele.

1. Logi sisse oma GitHubi kontole ja loo uus **Public** repositoorium.
2. Ära lisa repositooriumi loomisel README-faili, `.gitignore` faili ega litsentsi. Repositoorium peab olema tühi, sest kohalik projekt on juba olemas.
3. Kopeeri enda repositooriumi HTTPS-aadress.
4. Lisa terminalis uus kaugühendus:

```bash
git remote add origin https://github.com/SINU_KASUTAJANIMI/guessing_game.git
```

Asenda näidisaadress enda repositooriumi tegeliku aadressiga.

Kontrolli aktiivse haru nime:

```bash
git branch --show-current
```

Kui haru nimi on `main`, avalda projekt käsuga:

```bash
git push -u origin main
```

Kui haru nimi on näiteks `master`, kasuta käsus `main` asemel `master`.

Vajadusel autendi end GitHubis veebilehitseja kaudu. GitHubi konto tavalist parooli ei saa HTTPS-i kaudu Giti autentimiseks kasutada.

> [!WARNING]
> Enne `git push` käivitamist kontrolli alati käsuga `git remote -v`, et aadress kuulub sinu enda GitHubi kontole. Ära kasuta vigade lahendamiseks käsku `git push --force`. Kui tekib viga, pöördu vajadusel õpetaja poole.

### 7.5. Uue ühenduse kontrollimine

Sõltumata sellest, millist avaldamise varianti kasutasid, kontrolli terminalis tulemust:

```bash
git remote -v
git status
git branch -vv
```

Kaugühenduse näidisväljund:

```text
origin  https://github.com/SINU_KASUTAJANIMI/guessing_game.git (fetch)
origin  https://github.com/SINU_KASUTAJANIMI/guessing_game.git (push)
```

Mõlemad aadressid peavad viitama sinu enda repositooriumile. Aktiivne haru peaks olema seotud sinu repositooriumi vastava kaugharuga.

### 7.6. Muudatuste salvestamine GitHubi

Töö käigus salvesta muudatusi regulaarselt Visual Studio Code'i Source Control vaates:

1. Salvesta muudetud failid.
2. Vaata muudatused üle ja lisa vajalikud failid commit'i (Stage Changes, `+`).
3. Kirjuta sisuline commit'i kirjeldus.
4. Vali **Commit**.
5. Vali **Sync Changes** või **Push**, et muudatused jõuaksid GitHubi.

Ainult failide salvestamine või commit'i tegemine ei tähenda, et muudatused on GitHubis olemas.

### 7.7. Kontroll enne töö esitamist

- [ ] Projekt asub minu enda avalikus GitHubi repositooriumis.
- [ ] `git remote -v` ei näita enam õpetaja repositooriumi aadressi.
- [ ] Kõik vajalikud Pythoni failid ja täiendatud README.md on GitHubis olemas.
- [ ] Fail `guessing_game.db` koos vajaliku tabeliga on GitHubis olemas.
- [ ] Andmebaasis ei ole päris inimeste isikuandmeid.
- [ ] Ebavajalikud failid (näiteks `__pycache__`, `.venv` ja ajutised failid) ei ole repositooriumisse lisatud.
- [ ] Viimased muudatused on commit'itud ja GitHubi saadetud.
- [ ] Repositooriumi link avaneb ka ilma GitHubi sisse logimata (kontrolli näiteks privaataknas).

Töö esitamiseks kasuta enda GitHubi repositooriumi veebiaadressi.
