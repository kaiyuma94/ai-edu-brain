---
type: draft
date: ""
date_estimated: false
language: nl
project: "[[Faculty AI in education]]"
status: draft
summary: "Source text of the 15 redesign scenarios (5 outcome, 5 activity, 5 assessment), each with three adaptations and meters."
raw: "[[raw/my-archive/VIsion and follow-up/Scenarios/Scenarios bronbestand]]"
created: 2026-12-11
updated: 2026-12-11
---
# AI Onderwijs Herontwerp – scenario source file

> [!summary] English summary
> Source text of the 15 redesign scenarios (5 outcome, 5 activity, 5 assessment), each with three adaptations and meters.

Dit is het bronbestand voor alle scenario's in de tool *AI Onderwijs Herontwerp*. Bewerk de tekst hieronder vrij en lever het bestand opnieuw aan; ik verwerk het terug in de webtool. De Engelse versie in de tool leid ik automatisch af uit deze Nederlandse tekst. Je onderhoudt dus maar één taal.

**Werkwijze.** Wijzig de kop-ID's (L1, A2, T3, ...) niet. Daarmee koppel ik elk scenario aan de tool. Een scenario verwijderen betekent het hele blok weghalen. Een scenario toevoegen betekent een nieuw blok in dezelfde vorm maken, met een nieuw ID, bijvoorbeeld L6. De regels met `<!--NEW:...-->` zijn plekken waar nog een nieuw scenario komt.

**Velduitleg.**

- **Onderdeel**: waar het herontwerp begint: Leerdoel, Leeractiviteit of Toets.
- **Houding**: *herstellen* wanneer AI een bestaande onderwijsactiviteit of toets minder passend maakt, of *benutten* wanneer AI bewust wordt ingezet om leren mogelijk te maken of te versterken. Bij *herstellen* heet de tweede sectie "Waarom kwetsbaar", bij *benutten* "De kans".
- **Rol leerdoel**: *anker* wanneer het leerdoel overeind blijft en vooral leeractiviteit of toets verandert, of *driver* wanneer juist het leerdoel opnieuw moet worden bekeken.
- **Werkvorm**: individueel of groep. **Beoordeling**: met of zonder cijfer. **Niveau**: vak en fase.
- **Kleur**: accentkleur van het scenario (violet = leerdoel, amber = leeractiviteit, teal = toets).
- **Situatie-tag**: interne code voor de situatie; laat ongemoeid tenzij je weet wat je doet.

**Opbouw van een scenario.** Elk scenario heeft één centraal, toetsbaar leerdoel met één hoofdhandeling en precies drie mogelijke aanpassingen. De drie aanpassingen zijn alternatieven, geen opeenvolgende stappen. Elke aanpassing beschrijft wat er met de **leeractiviteit** en de **toets** gebeurt, of het **leerdoel** verandert, een reële **beperking**, en drie **meters**:

- **Docentbelasting**: de terugkerende inzet die het ontwerp van docenten vraagt.
- **Borging van leren**: de mate waarin zichtbaar wordt dat de student het beoogde denkwerk zelf uitvoert.
- **Implementeerbaarheid**: hoe eenvoudig het ontwerp in bestaand onderwijs is in te voeren.

---

# Leerdoelen

## L1 — De differentiaaldiagnose in het tijdperk van beslisondersteuning

- **Onderdeel:** Leerdoel
- **Houding:** herstellen
- **Rol leerdoel:** driver
- **Werkvorm:** individueel
- **Beoordeling:** met cijfer
- **Niveau:** Master — Geneeskunde
- **Kleur:** violet
- **Situatie-tag:** obj-reconsider

**Samenvatting:** Een docent vraagt zich af wat studenten zelfstandig moeten blijven beheersen nu digitale beslisondersteuning ook differentialen kan voorstellen. De vraag is niet of klinisch redeneren verdwijnt, maar welk deel ervan expliciet in het leerdoel moet staan.

**Situatie:**

Eerstejaars masterstudenten leren op basis van anamnese en lichamelijk onderzoek een differentiaaldiagnose op te stellen en te onderbouwen. Dit is een kernonderdeel van klinisch redeneren en komt terug in schriftelijke casuïstiek en de OSCE.

In de praktijk krijgen artsen steeds vaker ondersteuning van digitale systemen die mogelijke diagnoses aandragen. Ook algemene generatieve AI kan op basis van een casus snel een plausibele lijst maken. Daarmee ontstaat een nieuwe vraag: is het voldoende dat studenten zelf een lijst kunnen produceren, of moeten zij ook leren een voorgestelde differentiaal kritisch te wegen?

De basisvaardigheid blijft belangrijk. Een student moet zonder hulpmiddel kunnen redeneren om suggesties te kunnen beoordelen en om te handelen wanneer ondersteuning ontbreekt. Tegelijkertijd vraagt de beroepspraktijk om een extra laag: herkennen wat een systeem mist, verkeerd prioriteert of te stellig presenteert.

**Waarom kwetsbaar:**

- Het huidige leerdoel legt vooral nadruk op het zelf produceren van een differentiaal en minder op het beoordelen van een voorgestelde differentiaal.
- Een goed geformuleerde lijst maakt niet vanzelf zichtbaar hoe de student prioriteiten heeft gesteld.
- Als studenten in de praktijk met beslisondersteuning werken, moeten zij zowel zonder ondersteuning kunnen redeneren als suggesties kritisch kunnen gebruiken.
- Alleen het bestaande leerdoel behouden laat deze tweede bekwaamheid impliciet.

**Onderliggend probleem:**

Het vraagstuk is geen keuze tussen zelfstandig redeneren en werken met beslisondersteuning. Beide zijn nodig. Het leerdoel moet duidelijk maken welk klinisch oordeel de student zelf moet kunnen vormen en hoe externe suggesties daarin worden gewogen.

**Leerdoel:** De student kan op basis van klinische informatie een differentiaaldiagnose onderbouwen en prioriteren.

### Aanpassing 1 — Voeg het beoordelen van een voorgestelde differentiaal toe

- **Leeractiviteit:** De student krijgt bij een casus een door een AI-systeem gegenereerde differentiaal en beoordeelt welke diagnoses ontbreken, onterecht hoog staan of onvoldoende worden onderbouwd.
- **Toets:** De student corrigeert de differentiaal en licht per belangrijke wijziging toe welke klinische informatie doorslaggevend is.
- **Leerdoel:** De student kan een differentiaaldiagnose beoordelen, corrigeren en prioriteren op basis van klinische informatie.
- **Beperking:** De kritiek kan opnieuw met AI worden gegenereerd. De toets wordt sterker wanneer de student keuzes mondeling moet toelichten of reageert op nieuwe informatie.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid gemiddeld

### Aanpassing 2 — Borg zowel zelfstandig redeneren als vergelijken

- **Leeractiviteit:** De student maakt eerst zonder hulpmiddelen een eigen differentiaal. Daarna vergelijkt de student die met een door een beslissysteem voorgestelde lijst en benoemt relevante verschillen.
- **Toets:** Beide stappen tellen mee: de kwaliteit van het eigen klinisch redeneren en de argumentatie bij het overnemen of verwerpen van suggesties.
- **Leerdoel:** De student kan een eigen differentiaaldiagnose onderbouwen en externe diagnostische suggesties daarin kritisch wegen.
- **Beperking:** De eerste stap moet onder voldoende gecontroleerde omstandigheden plaatsvinden als zelfstandig redeneren expliciet moet worden aangetoond.
- **Meters:** Docentbelasting gemiddeld · Borging van leren hoog · Implementeerbaarheid gemiddeld

### Aanpassing 3 — Bescherm het zelfstandig klinisch redeneren

- **Leeractiviteit:** Studenten oefenen met opeenvolgende klinische informatie en moeten hun differentiaal telkens bijstellen zonder digitale ondersteuning.
- **Toets:** In een OSCE-station of mondelinge casus krijgt de student tijdens het redeneren nieuwe informatie en verantwoordt hoe de prioritering verandert.
- **Leerdoel:** De student kan een differentiaaldiagnose tijdens een klinische casus zelfstandig bijstellen en onderbouwen.
- **Beperking:** Live toetsing vraagt meer tijd, goede casusstandaardisatie en beoordelaars die op dezelfde criteria doorvragen.
- **Meters:** Docentbelasting hoog · Borging van leren hoog · Implementeerbaarheid moeilijk

## L2 — De kritische beoordeling van een medisch AI-model

- **Onderdeel:** Leerdoel
- **Houding:** benutten
- **Rol leerdoel:** driver
- **Werkvorm:** individueel
- **Beoordeling:** met cijfer
- **Niveau:** Master — Geneeskunde / Epidemiologie
- **Kleur:** violet
- **Situatie-tag:** obj-new

**Samenvatting:** Diagnostische en predictieve AI-modellen worden onderdeel van de zorg. Studenten moeten daarom leren beoordelen of de gerapporteerde prestaties het gebruik van zo'n model bij een bepaalde populatie ondersteunen.

**Situatie:**

In het onderwijs over diagnostiek leren studenten begrippen als sensitiviteit, specificiteit en voorspellende waarde interpreteren. In de klinische praktijk komen daar steeds vaker modellen bij die risico's voorspellen of diagnostische ondersteuning bieden.

Voor verantwoord gebruik is meer nodig dan weten dat een model een hoge AUC of accuratesse heeft. Studenten moeten kunnen nagaan op welke populatie het model is ontwikkeld en gevalideerd, welke uitkomst het voorspelt, welke vertekening mogelijk is en of de resultaten toepasbaar zijn op de patiënt voor hen.

Daarom is een expliciet leerdoel nodig dat bestaande epidemiologische kennis verbindt met het beoordelen van AI-ondersteunde zorg.

**De kans:**

- Bestaande kennis over diagnostische tests en validatie biedt een logisch vertrekpunt.
- Studenten kunnen leren prestatiematen te verbinden aan een concrete klinische beslissing.
- Een expliciet leerdoel voorkomt dat AI-geletterdheid een losse bijzaak wordt.
- Het onderwerp biedt een realistische context om externe validiteit, bias en onzekerheid te bespreken.

**Onderliggend probleem:**

Een model kan technisch goed presteren en toch ongeschikt zijn voor een specifieke patiëntgroep of toepassing. Het onderwijs moet daarom niet alleen gaan over modelprestaties, maar vooral over de vraag welke conclusies je uit die prestaties mag trekken.

**Leerdoel:** De student kan beoordelen of de validatie van een medisch AI-model het beoogde klinische gebruik ondersteunt.

### Aanpassing 1 — Beoordeel een gepubliceerde validatiestudie

- **Leeractiviteit:** Studenten analyseren een gepubliceerde studie en brengen ontwikkelpopulatie, validatiepopulatie, uitkomstmaat, relevante prestatiematen en mogelijke vertekening in kaart.
- **Toets:** De student schrijft een kort advies over de vraag of het model in een beschreven klinische context verantwoord kan worden gebruikt en onderbouwt dat met gegevens uit de studie.
- **Leerdoel:** blijft gelijk
- **Beperking:** De opdracht vereist voldoende voorkennis over validatie en prestatiematen. Zonder die basis verschuift de taak snel naar het volgen van een checklist.
- **Meters:** Docentbelasting gemiddeld · Borging van leren hoog · Implementeerbaarheid gemiddeld

### Aanpassing 2 — Van prestatiemaat naar patiënt

- **Leeractiviteit:** Studenten krijgen korte casussen waarin hetzelfde model wordt toegepast op verschillende populaties of klinische situaties. Zij bepalen per casus welke informatie nodig is om het model te vertrouwen.
- **Toets:** Korte casusvragen waarin de student uitlegt wat een gerapporteerde prestatiemaat wel en niet zegt over gebruik bij deze patiënt.
- **Leerdoel:** blijft gelijk
- **Beperking:** Deze variant legt minder nadruk op dataherkomst en modelontwikkeling en meer op klinische interpretatie.
- **Meters:** Docentbelasting laag · Borging van leren gemiddeld · Implementeerbaarheid makkelijk

### Aanpassing 3 — Verdedig een gebruiksadvies

- **Leeractiviteit:** Studenten bereiden individueel een gebruiksadvies voor en bespreken dit vervolgens in een klein panel waarin medestudenten gericht doorvragen op generaliseerbaarheid, bias en onzekerheid.
- **Toets:** De student verdedigt en nuanceert het eigen advies aan de hand van de studiegegevens.
- **Leerdoel:** blijft gelijk
- **Beperking:** De kwaliteit hangt af van goede vragen en inhoudelijk voldoende begeleiders. Dit kost contacttijd.
- **Meters:** Docentbelasting hoog · Borging van leren hoog · Implementeerbaarheid moeilijk

## L3 — Patiëntcommunicatie: van vereenvoudigen naar afstemmen

- **Onderdeel:** Leerdoel
- **Houding:** herstellen
- **Rol leerdoel:** driver
- **Werkvorm:** individueel
- **Beoordeling:** met cijfer
- **Niveau:** Bachelor — Geneeskunde
- **Kleur:** violet
- **Situatie-tag:** obj-reconsider

**Samenvatting:** Generatieve AI kan medische informatie eenvoudig herformuleren. Daardoor wordt duidelijker dat goede patiëntcommunicatie niet alleen om eenvoudige taal gaat, maar om afstemmen, controleren wat de patiënt begrijpt en reageren op wat er in het gesprek gebeurt.

**Situatie:**

In het communicatieonderwijs leren studenten medische informatie in begrijpelijke taal uit te leggen. Dat blijft een belangrijke basisvaardigheid. Tegelijkertijd kunnen taalmodellen snel een tekst herschrijven naar eenvoudiger Nederlands of een bepaald taalniveau.

Een tekst op B1-niveau is echter nog geen goed patiëntgesprek. De student moet inschatten welke informatie op dit moment relevant is, nagaan wat de patiënt al weet, signalen van angst of onbegrip herkennen en de uitleg aanpassen wanneer dat nodig is.

Het leerdoel kan daarom beter beschrijven wat in het contact met de patiënt moet gebeuren dan alleen hoe eenvoudig de formulering is.

**Waarom kwetsbaar:**

- Een schriftelijke uitleg op een vastgesteld taalniveau meet maar een deel van patiëntcommunicatie.
- Generatieve AI kan de formulering sterk ondersteunen, waardoor taalproductie minder geschikt wordt als enige aanwijzing voor bekwaamheid.
- Afstemmen op vragen, emoties en voorkennis wordt pas zichtbaar in een concrete patiëntcontext.
- Het huidige leerdoel kan studenten onbedoeld laten focussen op de tekst in plaats van op begrip bij de patiënt.

**Onderliggend probleem:**

Begrijpelijke taal is een middel. Het doel is dat de patiënt passende informatie krijgt en deze voldoende begrijpt om verder te kunnen. Het leerdoel moet daarom de interactie en afstemming centraal stellen.

**Leerdoel:** De student kan medische informatie afstemmen op de voorkennis, behoeften en reacties van een patiënt.

### Aanpassing 1 — Bewerk een eerste uitleg voor een concrete patiënt

- **Leeractiviteit:** Studenten krijgen een door AI gegenereerde basisuitleg en een patiëntprofiel. Zij passen de uitleg aan en onderbouwen welke informatie, formuleringen en volgorde zij veranderen.
- **Toets:** De beoordeling richt zich op de passendheid van de keuzes voor deze patiënt en op de argumentatie daarbij.
- **Leerdoel:** blijft gelijk
- **Beperking:** Een patiëntprofiel op papier blijft voorspelbaar. Een korte mondelinge toelichting kan helpen om het eigen oordeel zichtbaar te maken.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid makkelijk

### Aanpassing 2 — Toets het echte gesprek

- **Leeractiviteit:** Studenten oefenen met een simulatiepatiënt of medestudent die vragen stelt, onzekerheid toont of onverwacht reageert.
- **Toets:** In een live gesprek wordt beoordeeld hoe de student uitleg geeft, begrip controleert en de communicatie bijstelt.
- **Leerdoel:** blijft gelijk
- **Beperking:** Dit vraagt simulatiecapaciteit, contacttijd en voldoende gestandaardiseerde beoordeling.
- **Meters:** Docentbelasting hoog · Borging van leren hoog · Implementeerbaarheid moeilijk

### Aanpassing 3 — Laat de student communicatiekeuzes verantwoorden

- **Leeractiviteit:** Na een gesprek benoemt de student twee of drie momenten waarop de uitleg bewust is aangepast aan de patiënt en bespreekt welke andere keuze mogelijk was.
- **Toets:** Een korte nabespreking of audioreflectie wordt gekoppeld aan het gesprek en beoordeeld op de onderbouwing van de gemaakte keuzes.
- **Leerdoel:** blijft gelijk
- **Beperking:** Losse schriftelijke reflecties zijn eenvoudig uit te besteden. Koppeling aan een zojuist gevoerd gesprek maakt de verantwoording betekenisvoller.
- **Meters:** Docentbelasting gemiddeld · Borging van leren hoog · Implementeerbaarheid gemiddeld

## L4 — Evidence-based medicine met AI-ondersteunde literatuurverwerking

- **Onderdeel:** Leerdoel
- **Houding:** herstellen
- **Rol leerdoel:** driver
- **Werkvorm:** individueel
- **Beoordeling:** met cijfer
- **Niveau:** Master — Geneeskunde (evidence-based medicine)
- **Kleur:** violet
- **Situatie-tag:** obj-reconsider

**Samenvatting:** AI kan helpen bij zoeken, samenvatten en structureren van literatuur. Daardoor wordt het belangrijker om in het leerdoel onderscheid te maken tussen informatie verzamelen en wetenschappelijk bewijs zelf beoordelen en wegen.

**Situatie:**

Bij evidence-based medicine beantwoorden studenten een klinische vraag met behulp van wetenschappelijke literatuur. Ze formuleren een vraag, zoeken studies, beoordelen de kwaliteit van het bewijs en komen tot een conclusie voor de klinische praktijk.

AI-tools kunnen delen van dat proces ondersteunen. Ze kunnen zoektermen voorstellen, artikelen samenvatten en een eerste synthese maken. Die ondersteuning is niet altijd betrouwbaar: relevante details kunnen verdwijnen, claims kunnen te stellig worden samengevat en bronverwijzingen moeten worden gecontroleerd.

De vraag is daarom welke onderdelen studenten zelfstandig moeten blijven beheersen en welke onderdelen met ondersteuning mogen worden uitgevoerd.

**Waarom kwetsbaar:**

- Een vloeiende literatuursynthese laat niet zien of de student de gebruikte studies zelf heeft beoordeeld.
- Samenvatten en structureren zijn relatief gemakkelijk te ondersteunen, terwijl het wegen van kwaliteit, toepasbaarheid en tegenstrijdig bewijs het kernwerk blijft.
- Bronverwijzingen en claims uit AI-output moeten terug te voeren zijn op de oorspronkelijke literatuur.
- Een leerdoel dat vooral het eindproduct beschrijft, maakt dit onderscheid onvoldoende zichtbaar.

**Onderliggend probleem:**

Het leerdoel moet niet draaien om het handmatig uitvoeren van iedere stap, maar om de kwaliteit van het uiteindelijke wetenschappelijke oordeel. Daarvoor moet de student relevante bronnen kunnen controleren, hun bewijskracht wegen en onzekerheid meenemen in de conclusie.

**Leerdoel:** De student kan wetenschappelijk bewijs bij een klinische vraag wegen tot een onderbouwde conclusie.

### Aanpassing 1 — Verplicht een controleerbare evidence trail

- **Leeractiviteit:** Studenten mogen AI gebruiken bij zoeken en samenvatten, maar koppelen iedere belangrijke claim in hun antwoord aan het oorspronkelijke artikel en noteren welke gegevens zij zelf hebben gecontroleerd.
- **Toets:** De beoordeling richt zich op de juistheid van de broninterpretatie, de weging van het bewijs en de aansluiting tussen bron en conclusie.
- **Leerdoel:** blijft gelijk
- **Beperking:** Broncontrole kan oppervlakkig worden uitgevoerd. Steekproefsgewijs doorvragen op een studie maakt de aanpak sterker.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid gemiddeld

### Aanpassing 2 — Werk met tegenstrijdig bewijs

- **Leeractiviteit:** Studenten krijgen twee studies of syntheses die tot verschillende conclusies lijken te leiden en moeten verklaren waardoor het verschil ontstaat.
- **Toets:** De student formuleert een conclusie waarin kwaliteit, populatie, uitkomstmaten en onzekerheid zichtbaar worden meegewogen.
- **Leerdoel:** blijft gelijk
- **Beperking:** Goede casussen vragen voorbereiding. De verschillen moeten inhoudelijk relevant zijn en niet alleen op een duidelijke fout berusten.
- **Meters:** Docentbelasting gemiddeld · Borging van leren hoog · Implementeerbaarheid gemiddeld

### Aanpassing 3 — Verdedig de weging mondeling

- **Leeractiviteit:** Studenten bereiden een PICO-antwoord voor met de hulpmiddelen die in de praktijk beschikbaar zijn.
- **Toets:** In een kort gesprek vraagt de beoordelaar door op één gekozen bron, een beperking of een tegenstrijdige bevinding. De student moet toelichten waarom de conclusie ondanks die onzekerheid standhoudt of moet worden bijgesteld.
- **Leerdoel:** blijft gelijk
- **Beperking:** Mondelinge toetsing kost tijd en vraagt heldere beoordelingscriteria om verschillen tussen beoordelaars te beperken.
- **Meters:** Docentbelasting hoog · Borging van leren hoog · Implementeerbaarheid moeilijk

## L5 — Acute besluitvorming die zonder hulpmiddelen beschikbaar moet zijn

- **Onderdeel:** Leerdoel
- **Houding:** herstellen
- **Rol leerdoel:** driver
- **Werkvorm:** individueel
- **Beoordeling:** met cijfer
- **Niveau:** Bachelor — Geneeskunde
- **Kleur:** violet
- **Situatie-tag:** obj-reconsider

**Samenvatting:** Digitale ondersteuning kan acute protocollen snel oproepen, maar sommige handelingen en beslissingen moeten onmiddellijk beschikbaar zijn. Dit scenario maakt expliciet welke bekwaamheid studenten zonder hulpmiddelen moeten beheersen.

**Situatie:**

In de bachelorfase leren studenten vaste stappen voor de eerste opvang van een acuut zieke patiënt, zoals de ABCDE-benadering. Digitale hulpmiddelen kunnen protocollen, controles en aanvullende informatie aanbieden.

Dat verandert niet dat de eerste handelingen onder tijdsdruk paraat moeten zijn. Een student moet een instabiele patiënt systematisch kunnen benaderen voordat er tijd is om iets op te zoeken. Voor minder urgente details kan ondersteuning juist zinvol zijn.

Het herontwerp draait daarom om een expliciete grens: wat moet zonder hulpmiddel direct beschikbaar zijn en waar mag ondersteuning beginnen?

**Waarom kwetsbaar:**

- Als alle protocolinformatie altijd beschikbaar lijkt, kan de noodzaak van parate basiskennis uit beeld raken.
- Een toets met vrije toegang tot hulpmiddelen laat niet zien of de eerste stappen zelfstandig beschikbaar zijn.
- Tegelijkertijd is het onrealistisch om te eisen dat studenten alle details uit het hoofd kennen wanneer professionals die in de praktijk controleren.
- Zonder expliciete afbakening ontstaat zowel overmatige afhankelijkheid als onnodig memoriseren.

**Onderliggend probleem:**

Niet de hele acute zorg hoeft 'AI-vrij' te zijn. Het onderwijs moet bepalen welke handelingen en beslissingen onmiddellijk en zelfstandig beschikbaar moeten zijn, en bij welke stappen een hulpmiddel veilig en realistisch is.

**Leerdoel:** De student kan de eerste opvang van een acuut zieke patiënt systematisch en zonder externe ondersteuning uitvoeren.

### Aanpassing 1 — Toets de zelfstandige basis in simulatie

- **Leeractiviteit:** Studenten oefenen acute scenario's met tijdsdruk en wisselende complicaties zonder externe hulpmiddelen tijdens de eerste opvang.
- **Toets:** In een simulatiestation wordt beoordeeld of de student systematisch handelt, relevante afwijkingen herkent en veilige eerste acties inzet.
- **Leerdoel:** blijft gelijk
- **Beperking:** Simulatie vraagt faciliteiten, beoordelaars en standaardisatie en is daardoor lastig op grote schaal.
- **Meters:** Docentbelasting hoog · Borging van leren hoog · Implementeerbaarheid moeilijk

### Aanpassing 2 — Maak de grens tussen paraat en opzoekbaar expliciet

- **Leeractiviteit:** Studenten oefenen eerst de stappen die zonder hulpmiddel beschikbaar moeten zijn. Daarna krijgen zij toegang tot een digitaal protocol voor vervolgbeslissingen en bespreken ze waar raadplegen juist veiliger is dan vertrouwen op geheugen.
- **Toets:** De toets heeft een eerste fase zonder hulpmiddelen en een tweede fase waarin gericht gebruik van ondersteuning is toegestaan.
- **Leerdoel:** De student kan de eerste opvang zelfstandig uitvoeren en passende ondersteuning gebruiken voor vervolgstappen.
- **Beperking:** Het curriculum moet expliciet vastleggen welke onderdelen tot de zelfstandige basis behoren; zonder die consensus wordt toetsing inconsistent.
- **Meters:** Docentbelasting gemiddeld · Borging van leren hoog · Implementeerbaarheid gemiddeld

### Aanpassing 3 — Onderhoud parate basiskennis verspreid over het blok

- **Leeractiviteit:** Korte retrieval-oefeningen en mini-simulaties keren gedurende het blok terug, zodat studenten handelingsvolgordes regelmatig uit het geheugen ophalen.
- **Toets:** Meerdere korte formatieve checks laten zien of de basiskennis beschikbaar blijft en geven gerichte feedback vóór de summatieve toets.
- **Leerdoel:** blijft gelijk
- **Beperking:** Frequente checks kunnen als extra toetsdruk worden ervaren. Ze werken het best wanneer ze kort en duidelijk formatief zijn.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid makkelijk

# Leeractiviteiten

## A1 — Oefenen met een gesimuleerde AI-patiënt

- **Onderdeel:** Leeractiviteit
- **Houding:** benutten
- **Rol leerdoel:** anker
- **Werkvorm:** individueel
- **Beoordeling:** zonder cijfer
- **Niveau:** Bachelor — Geneeskunde
- **Kleur:** amber
- **Situatie-tag:** act-integrate

**Samenvatting:** AI-rollenspellen kunnen studenten vaker laten oefenen met gesprekssituaties. Ze zijn vooral bruikbaar als aanvullende oefenomgeving, niet als vervanging van contact met echte of gesimuleerde patiënten.

**Situatie:**

In de leerlijn communicatie oefenen studenten moeilijke consulten, bijvoorbeeld met een angstige patiënt, een boze naaste of bij het brengen van slecht nieuws. De tijd met simulatiepatiënten is beperkt, waardoor studenten maar enkele keren intensief kunnen oefenen.

Een AI-rollenspel kan extra oefenmogelijkheden bieden. Studenten kunnen dezelfde opening meerdere keren proberen, variëren in aanpak en direct opnieuw beginnen. Dat maakt het aantrekkelijk als laagdrempelige voorbereiding.

De beperking is duidelijk: een taalmodel reageert anders dan een mens. Het kan voorspelbaar worden, sociale signalen missen of gewenst gedrag te gemakkelijk belonen. De activiteit moet daarom gericht blijven op het leerdoel en ingebed zijn in onderwijs met menselijke feedback.

**De kans:**

- Studenten kunnen vaker oefenen zonder extra inzet van simulatiepatiënten.
- De docent kan variatie aanbieden in gesprekssituaties en patiëntreacties.
- Herhalen verlaagt de drempel om nieuwe formuleringen of strategieën uit te proberen.
- Schaarse contacttijd kan worden gebruikt voor complexere interactie en feedback.

**Onderliggend probleem:**

Meer oefening is alleen zinvol als studenten ook leren herkennen wat een gesprek effectief maakt. Een AI-rollenspel is daarom vooral een oefenmiddel. De kwaliteit van de communicatie moet uiteindelijk worden gespiegeld aan menselijke interactie en inhoudelijke feedback.

**Leerdoel:** De student kan een moeilijk patiëntgesprek voeren met aandacht voor empathie, duidelijkheid en de context van de patiënt.

### Aanpassing 1 — Oefenen met een gerichte opdracht

- **Leeractiviteit:** Studenten oefenen een afgebakend onderdeel van het gesprek, bijvoorbeeld slecht nieuws inleiden of omgaan met weerstand. Na afloop benoemen zij één geslaagde en één minder geslaagde keuze.
- **Toets:** Geen cijfer. De docent of tutor geeft feedback op een korte reflectie of op een geselecteerd fragment uit het gesprek.
- **Leerdoel:** blijft gelijk
- **Beperking:** Zelfreflectie kan oppervlakkig worden en het model kan onrealistisch reageren. De oefening is daarom vooral geschikt als voorbereiding.
- **Meters:** Docentbelasting laag · Borging van leren gemiddeld · Implementeerbaarheid makkelijk

### Aanpassing 2 — Veel oefenen, menselijk laten toetsen

- **Leeractiviteit:** Studenten gebruiken de AI-patiënt thuis voor herhaling. In het contactonderwijs oefenen zij vervolgens met een medestudent of simulatiepatiënt en ontvangen zij menselijke feedback.
- **Toets:** De beoordeling of formatieve check vindt plaats in het menselijke gesprek.
- **Leerdoel:** blijft gelijk
- **Beperking:** De belangrijkste beoordeling blijft afhankelijk van schaarse contacttijd en simulatiecapaciteit.
- **Meters:** Docentbelasting hoog · Borging van leren hoog · Implementeerbaarheid gemiddeld

### Aanpassing 3 — Vergelijk AI-feedback met menselijke feedback

- **Leeractiviteit:** Na een gesprek vraagt de student het model om feedback en legt die naast feedback van een tutor, medestudent of simulatiepatiënt. De student benoemt waar de feedback overeenkomt en waar niet.
- **Toets:** Geen cijfer. De student licht kort toe welke feedback bruikbaar is en welke niet, gekoppeld aan concrete momenten uit het gesprek.
- **Leerdoel:** blijft gelijk
- **Beperking:** Deze variant vraagt naast AI ook toegang tot betrouwbare menselijke feedback. Voor beginnende studenten moet duidelijk zijn welke bron zwaarder weegt.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid gemiddeld

## A2 — De flipped classroom met AI-samenvattingen

- **Onderdeel:** Leeractiviteit
- **Houding:** herstellen
- **Rol leerdoel:** anker
- **Werkvorm:** groep
- **Beoordeling:** zonder cijfer
- **Niveau:** Bachelor — Geneeskunde
- **Kleur:** amber
- **Situatie-tag:** act-redesign

**Samenvatting:** Studenten komen naar het werkcollege met AI-samenvattingen in plaats van met voldoende begrip van de literatuur. De voorbereiding wordt daarom zo ingericht dat studenten iets moeten meenemen waar in de les daadwerkelijk mee wordt gewerkt.

**Situatie:**

In een flipped classroom lezen studenten vooraf literatuur, zodat het contactonderwijs kan worden gebruikt voor toepassing, discussie en verdieping. De docent merkt dat een deel van de studenten vooral met AI-samenvattingen werkt en de oorspronkelijke tekst nauwelijks leest.

Dat is vooral merkbaar wanneer nuance, tegenstrijdige bevindingen of methodologische details nodig zijn. De werkvorm veronderstelt voorkennis die niet altijd aanwezig is.

Een verbod op samenvattingen lost dit niet op. De voorbereidende activiteit moet een duidelijk doel hebben en zichtbaar verbonden zijn met wat studenten in het college doen.

**Waarom kwetsbaar:**

- Een algemene leesopdracht geeft weinig richting aan wat studenten uit de tekst moeten halen.
- Een samenvatting kan voldoende lijken zolang het werkcollege vooral reproductie vraagt.
- De docent ziet pas tijdens het college of de voorbereiding voldoende diepgang had.
- Wanneer de voorbereiding niet terugkomt in de les, wordt zij gemakkelijk een afvinktaak.

**Onderliggend probleem:**

De kern is niet dat studenten een tekst woord voor woord hebben gelezen, maar dat zij met voldoende begrip en vragen naar het college komen. De voorbereiding moet daarom gericht zijn op informatie die studenten in de les nodig hebben en die niet volledig door een generieke samenvatting wordt vervangen.

**Leerdoel:** De student kan bevindingen uit de voorbereidende literatuur gebruiken om een klinisch standpunt te onderbouwen.

### Aanpassing 1 — Neem één inhoudelijke observatie mee

- **Leeractiviteit:** Studenten kiezen vóór het college één bevinding, onduidelijkheid of methodologische keuze uit de literatuur die zij relevant vinden voor de klinische casus en noteren waarom.
- **Toets:** Geen cijfer. De notities worden in kleine groepen gebruikt als startpunt voor de discussie.
- **Leerdoel:** blijft gelijk
- **Beperking:** Ook zo'n notitie kan met AI worden gemaakt. De meerwaarde ontstaat pas wanneer de student er in de les op moet voortbouwen.
- **Meters:** Docentbelasting laag · Borging van leren gemiddeld · Implementeerbaarheid makkelijk

### Aanpassing 2 — Voorspel en controleer

- **Leeractiviteit:** Studenten beantwoorden vóór het lezen een inhoudelijke voorspelling bij een casus. Tijdens het lezen zoeken zij welke informatie hun eerste verwachting bevestigt of tegenspreekt.
- **Toets:** Geen cijfer. In het college bespreken studenten hoe en waarom hun eerste verwachting veranderde.
- **Leerdoel:** blijft gelijk
- **Beperking:** De kwaliteit staat of valt met goede vragen die inhoudelijk redeneren uitlokken.
- **Meters:** Docentbelasting laag · Borging van leren gemiddeld · Implementeerbaarheid makkelijk

### Aanpassing 3 — Verplaats de kernactiviteit naar het college

- **Leeractiviteit:** De voorbereiding wordt beperkter. In het college krijgen studenten een nieuwe casus en moeten zij de literatuur actief gebruiken om keuzes te onderbouwen.
- **Toets:** Formatieve feedback op de live redenering en het gebruik van bronnen.
- **Leerdoel:** blijft gelijk
- **Beperking:** Dit vraagt voldoende contacttijd en actieve begeleiding; studenten die niet aanwezig zijn missen een belangrijk deel van het leerproces.
- **Meters:** Docentbelasting gemiddeld · Borging van leren hoog · Implementeerbaarheid gemiddeld

## A3 — De PGO-groep en snel gegenereerde uitwerkingen

- **Onderdeel:** Leeractiviteit
- **Houding:** herstellen
- **Rol leerdoel:** anker
- **Werkvorm:** groep
- **Beoordeling:** zonder cijfer
- **Niveau:** Bachelor — Geneeskunde (probleemgestuurd onderwijs)
- **Kleur:** amber
- **Situatie-tag:** act-redesign

**Samenvatting:** In een PGO-groep kan een complete AI-uitwerking het gezamenlijke redeneren overslaan. Het herontwerp maakt juist de hypothesevorming, discussie en bijstelling tijdens de bijeenkomst noodzakelijk.

**Situatie:**

Probleemgestuurd onderwijs is bedoeld om studenten gezamenlijk een casus te laten verkennen, hypothesen op te stellen, kennisvragen te formuleren en elkaar kritisch te bevragen.

Wanneer één student de casus invoert in een AI-tool en een volledige uitwerking deelt, ontstaat snel een ander soort bijeenkomst. De groep bespreekt dan vooral een bestaand antwoord in plaats van zelf te onderzoeken hoe een verklaring tot stand komt.

De leeractiviteit moet daarom zo worden ingericht dat het gezamenlijke redeneerproces niet kan worden vervangen door een vooraf gegenereerd product.

**Waarom kwetsbaar:**

- Een complete uitwerking kan hypothesevorming en onzekerheid te vroeg afsluiten.
- Het wordt minder zichtbaar welke student welke redenering inbrengt.
- De tutor krijgt minder zicht op misconcepties wanneer de groep vooral een glad antwoord bespreekt.
- PGO verliest waarde als studenten geen reden hebben om verschillende verklaringen actief te onderzoeken.

**Onderliggend probleem:**

De opbrengst van PGO zit in het gezamenlijk ontwikkelen en bijstellen van verklaringen. Een goede leeractiviteit houdt dat proces open en vraagt iedere student om zichtbaar bij te dragen.

**Leerdoel:** De student kan in een groep klinisch redeneren over een open casus.

### Aanpassing 1 — Voeg nieuwe informatie toe tijdens de zitting

- **Leeractiviteit:** De tutor introduceert halverwege een nieuwe bevinding die één of meer bestaande hypothesen onder druk zet. De groep moet de redenering ter plekke herzien.
- **Toets:** Geen cijfer. De tutor geeft feedback op de manier waarop argumenten worden aangepast en onderbouwd.
- **Leerdoel:** blijft gelijk
- **Beperking:** De kwaliteit hangt sterk af van goede casusopbouw en tutoren die niet te snel het antwoord sturen.
- **Meters:** Docentbelasting gemiddeld · Borging van leren hoog · Implementeerbaarheid gemiddeld

### Aanpassing 2 — Verdeel lichte redeneerrollen

- **Leeractiviteit:** Studenten krijgen wisselende rollen, bijvoorbeeld hypothesen formuleren, bewijs tegen een hypothese zoeken, samenvatten of ontbrekende informatie benoemen.
- **Toets:** Geen cijfer. De tutor gebruikt de rollen om deelname en redeneerbijdragen gericht van feedback te voorzien.
- **Leerdoel:** blijft gelijk
- **Beperking:** Rollen kunnen kunstmatig worden wanneer ze te strak zijn. Ze moeten het gesprek ondersteunen, niet vervangen.
- **Meters:** Docentbelasting laag · Borging van leren gemiddeld · Implementeerbaarheid makkelijk

### Aanpassing 3 — Gebruik een AI-uitwerking als startpunt voor kritiek

- **Leeractiviteit:** De groep krijgt een AI-uitwerking met plausibele sterke en zwakke punten. Studenten moeten aannames, ontbrekende informatie en onjuiste conclusies identificeren en verbeteren.
- **Toets:** Geen cijfer. De tutor beoordeelt de kwaliteit van de argumentatie tijdens de bespreking.
- **Leerdoel:** blijft gelijk
- **Beperking:** De oefening wordt zwak als de fouten te gemakkelijk of juist te specialistisch zijn. De docent moet het materiaal vooraf controleren.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid gemiddeld

## A4 — Perspectieven bijeenbrengen in het groepsproject

- **Onderdeel:** Leeractiviteit
- **Houding:** herstellen
- **Rol leerdoel:** anker
- **Werkvorm:** groep
- **Beoordeling:** met cijfer
- **Niveau:** Master — interdisciplinair (volksgezondheid)
- **Kleur:** amber
- **Situatie-tag:** act-redesign

**Samenvatting:** In een interdisciplinair groepsproject kan AI snel een samenhangend eindproduct maken, terwijl juist het bespreken van botsende perspectieven het leerdoel is. Het proces van integreren wordt daarom expliciet onderdeel van de leeractiviteit.

**Situatie:**

Studenten ontwikkelen in groepen een volksgezondheidsvoorstel waarin zij onder meer patiëntperspectief, epidemiologische onderbouwing, uitvoerbaarheid en kosten moeten verbinden.

De meerwaarde zit niet alleen in het eindplan. Studenten moeten ervaren dat perspectieven kunnen botsen en dat een keuze gevolgen heeft voor andere onderdelen van het voorstel.

Een generatief model kan snel een ogenschijnlijk geïntegreerde tekst maken. Daardoor is het belangrijk dat de leeractiviteit laat zien hoe de groep tot keuzes komt en wie welke argumenten inbrengt.

**Waarom kwetsbaar:**

- Een goed geschreven eindplan laat niet zien of verschillende perspectieven werkelijk zijn besproken.
- Individuele bijdragen kunnen verdwijnen in één gezamenlijke tekst.
- De belangrijkste leerervaring, het afwegen van conflicterende belangen, kan buiten beeld blijven.
- Een groepscijfer op basis van alleen het product geeft weinig informatie over individuele bekwaamheid.

**Onderliggend probleem:**

Integreren is een proces van vergelijken, kiezen en onderbouwen. Het onderwijs moet daarom niet alleen het eindproduct beoordelen, maar ook momenten creëren waarop die keuzes zichtbaar worden.

**Leerdoel:** De student kan uiteenlopende disciplinaire perspectieven integreren tot een onderbouwd projectvoorstel.

### Aanpassing 1 — Eerst perspectieven uitwerken, daarna integreren

- **Leeractiviteit:** Ieder groepslid werkt vanuit een toegewezen perspectief een korte analyse uit. De groep moet daarna expliciet benoemen waar analyses elkaar ondersteunen of tegenspreken.
- **Toets:** Zowel de individuele bijdrage als de kwaliteit van de uiteindelijke integratie telt mee.
- **Leerdoel:** blijft gelijk
- **Beperking:** Ook individuele analyses kunnen met AI worden gemaakt. Het gezamenlijke gesprek over spanningen blijft daarom essentieel.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid gemiddeld

### Aanpassing 2 — Laat de integratie live plaatsvinden

- **Leeractiviteit:** De groep krijgt in een begeleide sessie een keuzeprobleem waarin niet alle perspectieven tegelijk kunnen worden geoptimaliseerd. Studenten moeten gezamenlijk tot een besluit komen en concessies expliciet maken.
- **Toets:** De beoordeling combineert het eindplan met observatie of korte individuele verantwoording van de gemaakte afwegingen.
- **Leerdoel:** blijft gelijk
- **Beperking:** Dominante groepsleden kunnen meer spreektijd nemen. De werkvorm vraagt structuur die alle leden tot een inhoudelijke bijdrage uitnodigt.
- **Meters:** Docentbelasting hoog · Borging van leren hoog · Implementeerbaarheid moeilijk

### Aanpassing 3 — Leg beslismomenten vast

- **Leeractiviteit:** De groep houdt tijdens het project een compact beslislogboek bij met enkele belangrijke keuzemomenten: welke opties lagen op tafel, welke argumenten wogen mee en wat is besloten.
- **Toets:** De beoordelaar gebruikt het logboek om door te vragen op de redenering achter het eindproduct.
- **Leerdoel:** blijft gelijk
- **Beperking:** Een logboek kan achteraf worden gereconstrueerd. Regelmatige korte updates of bespreking tijdens begeleiding maakt het geloofwaardiger.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid makkelijk

## A5 — Het beoordelen van AI-gegenereerde differentialen in het PGO

- **Onderdeel:** Leeractiviteit
- **Houding:** benutten
- **Rol leerdoel:** anker
- **Werkvorm:** groep
- **Beoordeling:** zonder cijfer
- **Niveau:** Bachelor — Geneeskunde (probleemgestuurd onderwijs)
- **Kleur:** amber
- **Situatie-tag:** act-integrate

**Samenvatting:** De docent gebruikt een AI-gegenereerde differentiaal als oefenmateriaal. Studenten moeten niet vooral fouten zoeken, maar klinisch beargumenteren wat zij overnemen, verwerpen of anders prioriteren.

**Situatie:**

Bij een klinische PGO-casus levert de docent een door AI gegenereerde differentiaaldiagnose met een korte onderbouwing. De lijst is plausibel, maar bevat ook keuzes die bespreekbaar zijn.

Studenten gebruiken deze uitwerking niet als antwoordmodel. In tweetallen analyseren zij welke klinische informatie de voorgestelde diagnoses ondersteunt, welke informatie ontbreekt en welke prioritering zij zelf zouden kiezen.

Zo wordt AI onderdeel van de leeractiviteit zonder dat het eigen klinisch redeneren verdwijnt.

**De kans:**

- Een AI-uitwerking biedt snel gevarieerd materiaal om klinische argumentatie te oefenen.
- Studenten leren dat een overtuigend geformuleerd antwoord nog steeds kritisch moet worden beoordeeld.
- De docent kan bewust discussiepunten of veelvoorkomende denkfouten in het materiaal verwerken.
- Vergelijken met een extern voorstel kan studenten dwingen hun eigen prioritering preciezer te formuleren.

**Onderliggend probleem:**

De oefening werkt alleen als de AI-uitwerking aanleiding geeft tot inhoudelijke afweging. Een simpele foutzoekopdracht is te oppervlakkig en kan opnieuw worden uitbesteed. Studenten moeten daarom hun eigen klinische argumenten zichtbaar gebruiken.

**Leerdoel:** De student kan een klinische differentiaaldiagnose kritisch beoordelen.

### Aanpassing 1 — Beoordeel een bewust ingebouwde zwakke plek

- **Leeractiviteit:** De docent verwerkt een plausibele maar relevante fout, bijvoorbeeld een ontbrekende diagnose, verkeerde prioritering of onjuiste interpretatie van een bevinding. Studenten corrigeren deze met klinische argumenten.
- **Toets:** Geen cijfer. De tutor geeft feedback op de kwaliteit van de onderbouwing.
- **Leerdoel:** blijft gelijk
- **Beperking:** De fout moet voldoende realistisch zijn en vooraf inhoudelijk worden gecontroleerd.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid gemiddeld

### Aanpassing 2 — Eerst een eigen differentiaal

- **Leeractiviteit:** Studenten stellen eerst samen een eigen differentiaal op en krijgen daarna pas de AI-versie. Zij vergelijken verschillen in inhoud en prioritering.
- **Toets:** Geen cijfer. De groep licht één verschil toe waarvan de vergelijking hun denken heeft veranderd of juist bevestigd.
- **Leerdoel:** blijft gelijk
- **Beperking:** De eerste fase moet daadwerkelijk zonder de AI-uitwerking plaatsvinden om de vergelijking betekenisvol te houden.
- **Meters:** Docentbelasting laag · Borging van leren hoog · Implementeerbaarheid makkelijk

### Aanpassing 3 — Verdedig de beoordeling tegenover de groep

- **Leeractiviteit:** Tweetallen presenteren één wijziging die zij in de AI-differentiaal zouden aanbrengen. Andere studenten mogen tegenargumenten geven.
- **Toets:** Geen cijfer. De tutor beoordeelt mondeling of de klinische argumentatie voldoende is en corrigeert misconcepties.
- **Leerdoel:** blijft gelijk
- **Beperking:** Niet iedere student komt even uitgebreid aan bod; de tutor moet deelname actief verdelen.
- **Meters:** Docentbelasting gemiddeld · Borging van leren hoog · Implementeerbaarheid gemiddeld

# Toetsing

## T1 — Het reflectieve ethiekessay

- **Onderdeel:** Toets
- **Houding:** herstellen
- **Rol leerdoel:** anker
- **Werkvorm:** individueel
- **Beoordeling:** zonder cijfer
- **Niveau:** Jaar 1 — Geneeskunde
- **Kleur:** teal
- **Situatie-tag:** ass-authenticity

**Samenvatting:** Een reflectief essay wordt minder informatief wanneer niet duidelijk is of de tekst het eigen denken van de student weergeeft. Het herontwerp verankert reflectie daarom sterker in een concrete ervaring en in gesprek.

**Situatie:**

Na een eerste klinische observatieweek schrijven eerstejaars geneeskundestudenten een reflectief essay over een ethisch dilemma dat zij hebben meegemaakt. Ze beschrijven de situatie, koppelen die aan een ethisch kader en bespreken wat de ervaring voor hen betekende.

De coördinator merkt dat veel teksten sterk op elkaar lijken in stijl en opbouw. Dat hoeft niet te betekenen dat studenten hun reflectie volledig uitbesteden, maar het maakt wel duidelijk dat het eindproduct alleen weinig zicht geeft op het persoonlijke denkproces.

Omdat de opdracht formatief is en geen cijfer oplevert, is opsporing of sanctionering bovendien niet het meest logische vertrekpunt. De betere vraag is hoe de opdracht weer een betekenisvol reflectiemoment kan worden.

**Waarom kwetsbaar:**

- Een algemeen reflectieformat nodigt uit tot voorspelbare antwoorden.
- Een goed geschreven essay is geen sterk bewijs dat de student zelf diep heeft gereflecteerd.
- Bij een formatieve opdracht is de prikkel om veel tijd in het schrijven te steken beperkt.
- De huidige toets bevat weinig verbinding met wat de student tijdens de observatieweek daadwerkelijk heeft opgemerkt.

**Onderliggend probleem:**

Het leerdoel gaat over betekenis geven aan een eigen klinische ervaring. Dat vraagt geen perfecte tekst, maar een traceerbare verbinding tussen wat de student heeft meegemaakt, hoe die gebeurtenis is geïnterpreteerd en welke vragen daaruit voortkomen.

**Leerdoel:** De student kan op een zelf meegemaakt klinisch-ethisch moment reflecteren met behulp van een relevant ethisch kader.

### Aanpassing 1 — Begin bij een korte notitie uit de praktijk

- **Leeractiviteit:** Tijdens de observatieweek noteert de student kort een concreet moment dat vragen of ongemak opriep, zonder het meteen volledig uit te werken.
- **Toets:** Het latere essay bouwt zichtbaar voort op die notitie en beschrijft hoe het denken zich heeft ontwikkeld.
- **Leerdoel:** blijft gelijk
- **Beperking:** Een notitie kan achteraf worden gereconstrueerd. De aanpak werkt het best wanneer korte praktijknotities al onderdeel zijn van de stage of observatieweek.
- **Meters:** Docentbelasting laag · Borging van leren gemiddeld · Implementeerbaarheid makkelijk

### Aanpassing 2 — Maak gesprek onderdeel van de reflectie

- **Leeractiviteit:** Studenten bespreken in kleine groepen één concreet moment uit hun observatieweek en reageren op één verdiepende vraag van een tutor of medestudent.
- **Toets:** Het essay blijft bestaan, maar de formatieve beoordeling betrekt ook de mondelinge toelichting op de eigen afwegingen.
- **Leerdoel:** blijft gelijk
- **Beperking:** Dit kost contacttijd en vraagt een veilige gesprekssetting. Niet elke student reflecteert even gemakkelijk mondeling.
- **Meters:** Docentbelasting hoog · Borging van leren hoog · Implementeerbaarheid moeilijk

### Aanpassing 3 — Gebruik AI alleen als hulpmiddel voor verdieping

- **Leeractiviteit:** Studenten mogen AI gebruiken om verdiepende vragen te laten stellen bij hun eerste reflectie, maar kiezen zelf welke vragen relevant zijn en werken die uit op basis van hun eigen ervaring.
- **Toets:** De student levert een korte toelichting op waarin één gekozen vraag wordt gekoppeld aan een concreet moment en aan het ethische kader.
- **Leerdoel:** blijft gelijk
- **Beperking:** Ook deze toelichting kan met AI worden opgesteld. De waarde zit vooral in de koppeling aan een herkenbaar eigen moment en eventueel een kort vervolggesprek.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid gemiddeld

## T2 — De masterthesis

- **Onderdeel:** Toets
- **Houding:** herstellen
- **Rol leerdoel:** anker
- **Werkvorm:** individueel
- **Beoordeling:** met cijfer
- **Niveau:** Master — Bewegingswetenschappen
- **Kleur:** teal
- **Situatie-tag:** ass-authenticity

**Samenvatting:** Een sterke eindtekst alleen geeft steeds minder zicht op hoe zelfstandig een student onderzoeksvragen, methoden en interpretaties heeft ontwikkeld. De thesisbeoordeling wordt daarom verbreed van eindproduct naar product plus proces en verantwoording.

**Situatie:**

Een begeleider ontvangt een goed geschreven masterthesis. De structuur is helder en de literatuurreview is uitgebreid, maar tijdens het lezen ontstaat twijfel of de inhoudelijke redenering werkelijk van de student is. Sommige formuleringen passen slecht bij eerdere stukken en delen van de discussie blijven algemeen.

Daaruit kan niet worden afgeleid dat de student onjuist heeft gehandeld. AI-detectie biedt geen betrouwbare basis voor zo'n conclusie en stijlverschillen hebben ook andere verklaringen.

Het probleem zit daarom niet primair in bewijs van AI-gebruik, maar in het toetsontwerp. Wanneer alleen het einddocument wordt beoordeeld, is er weinig systematisch bewijs van hoe de student gedurende het onderzoeksproces keuzes heeft gemaakt en ontwikkeld.

**Waarom kwetsbaar:**

- De thesis is een zwaarwegend product en generatieve AI kan ondersteunen bij veel onderdelen van schrijven, structureren en analyseren.
- Een eindtekst geeft beperkt zicht op de ontwikkeling van de onderzoeksvraag, methodekeuzes en interpretatie.
- Begeleidingspraktijken verschillen, waardoor procesinformatie niet voor iedere student op dezelfde manier beschikbaar is.
- Twijfel over auteurschap mag niet worden opgelost met speculatie; de toets moet zelfstandig kunnen laten zien wat de student beheerst.

**Onderliggend probleem:**

De thesis blijft geschikt als integratief eindproduct, maar niet als enige bron van bewijs voor zelfstandig onderzoek. Een robuuster ontwerp verzamelt ook informatie over het proces en laat de student belangrijke keuzes verantwoorden.

**Leerdoel:** De student kan zelfstandig een wetenschappelijk onderzoek uitvoeren.

### Aanpassing 1 — Voeg een mondelinge verdediging toe

- **Leeractiviteit:** Het onderzoeksproces blijft inhoudelijk hetzelfde, maar studenten bereiden zich erop voor belangrijke keuzes uit hun eigen onderzoek te kunnen toelichten.
- **Toets:** Naast de thesis vindt een kort mondeling plaats over methodekeuzes, alternatieven, onverwachte bevindingen en interpretatie van resultaten.
- **Leerdoel:** blijft gelijk
- **Beperking:** Een mondeling kan deels worden voorbereid en de kwaliteit van doorvragen verschilt per beoordelaar. Goede standaardvragen en beoordelingscriteria zijn nodig.
- **Meters:** Docentbelasting hoog · Borging van leren hoog · Implementeerbaarheid gemiddeld

### Aanpassing 2 — Werk met vaste procesmijlpalen

- **Leeractiviteit:** Studenten leveren op enkele vaste momenten tussenproducten aan, bijvoorbeeld een onderzoeksvoorstel, analyseplan en eerste interpretatie van resultaten. Deze worden kort besproken en vastgelegd.
- **Toets:** De eindbeoordeling combineert het thesisproduct met zichtbaar bewijs van de ontwikkeling van het onderzoek door de tijd.
- **Leerdoel:** blijft gelijk
- **Beperking:** Meer procesmomenten vragen organisatie en kunnen begeleiding verzwaren. Ze moeten beperkt en doelgericht blijven.
- **Meters:** Docentbelasting gemiddeld · Borging van leren hoog · Implementeerbaarheid gemiddeld

### Aanpassing 3 — Beoordeel expliciet hoe hulpmiddelen zijn gebruikt

- **Leeractiviteit:** Studenten bespreken vroeg in het traject welke vormen van AI-ondersteuning binnen het project passend zijn, bijvoorbeeld bij taalredactie, programmeren of literatuurverkenning.
- **Toets:** In de thesis of verdediging licht de student bij enkele relevante onderdelen toe welke ondersteuning is gebruikt en hoe de inhoud is gecontroleerd en aangepast.
- **Leerdoel:** blijft gelijk
- **Beperking:** Een gebruiksverklaring bewijst geen zelfstandigheid. Deze variant is alleen zinvol in combinatie met inhoudelijke proces- of mondelinge beoordeling.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid makkelijk

## T3 — Het groepsproject en de presentatie

- **Onderdeel:** Toets
- **Houding:** herstellen
- **Rol leerdoel:** anker
- **Werkvorm:** groep
- **Beoordeling:** met cijfer
- **Niveau:** Jaar 3 — Geneeskunde
- **Kleur:** teal
- **Situatie-tag:** ass-not-robust

**Samenvatting:** Een groepsproduct kan sterk zijn terwijl individuele studenten weinig van de integratie begrijpen. De toets moet daarom zowel groepskwaliteit als individuele beheersing zichtbaar maken.

**Situatie:**

Vier derdejaars geneeskundestudenten ontwikkelen samen een evidence-based gezondheidsbevorderingsvoorstel voor een specifieke patiëntpopulatie. Zij leveren een schriftelijk verslag in en presenteren hun voorstel aan twee tutors.

Tijdens de presentatie blijkt één student het grootste deel van de redenering te dragen. Andere groepsleden presenteren hun eigen onderdeel, maar niet iedereen kan goed reageren op vragen over de samenhang van het voorstel.

Dit probleem bestond ook voor generatieve AI, maar AI kan het verschil tussen productkwaliteit en individuele betrokkenheid vergroten. Een samenhangende tekst kan relatief gemakkelijk worden samengesteld, terwijl niet ieder groepslid de afwegingen achter het geheel hoeft te begrijpen.

**Waarom kwetsbaar:**

- Een groepscijfer maakt individuele verschillen in begrip slechts beperkt zichtbaar.
- Een sterke schrijver of spreker kan de kwaliteit van het groepsproduct domineren.
- AI kan tekst en structuur ondersteunen zonder dat alle groepsleden de argumentatie volledig doorgronden.
- Alleen beoordelen van het eindproduct zegt weinig over wie welke integratiebeslissingen kan verantwoorden.

**Onderliggend probleem:**

Het leerdoel is individueel geformuleerd, terwijl de toets vooral groepsprestatie meet. De toets moet daarom individuele verantwoordelijkheid toevoegen zonder de waarde van samenwerken weg te nemen.

**Leerdoel:** De student kan uiteenlopende perspectieven integreren tot een evidence-based voorstel voor een specifieke patiëntpopulatie.

### Aanpassing 1 — Individuele rol plus gezamenlijke verdediging

- **Leeractiviteit:** Ieder groepslid krijgt een inhoudelijke verantwoordelijkheid, maar moet ook kunnen uitleggen hoe het eigen perspectief samenhangt met minimaal één ander onderdeel van het voorstel.
- **Toets:** Tijdens de presentatie krijgt ieder groepslid ten minste één individuele vraag over een integratiekeuze in het gezamenlijke product.
- **Leerdoel:** blijft gelijk
- **Beperking:** Studenten kunnen zich gericht voorbereiden op hun eigen rol. Vragen moeten daarom ook relaties tussen onderdelen aanspreken.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid makkelijk

### Aanpassing 2 — Voeg een live integratietaak toe

- **Leeractiviteit:** Halverwege of aan het einde van het project krijgt de groep een nieuwe beperking of tegenstrijdig gegeven dat aanpassing van het voorstel vraagt.
- **Toets:** De groep werkt live aan de aanpassing en ieder groepslid moet een inhoudelijke bijdrage leveren die kort wordt vastgelegd of toegelicht.
- **Leerdoel:** blijft gelijk
- **Beperking:** Dominante studenten kunnen nog steeds veel sturen. De opdracht moet zo zijn ingericht dat verschillende perspectieven nodig zijn.
- **Meters:** Docentbelasting hoog · Borging van leren hoog · Implementeerbaarheid moeilijk

### Aanpassing 3 — Combineer groepsproduct met individuele verantwoording

- **Leeractiviteit:** De groep werkt aan één gezamenlijk voorstel. Na afloop kiest iedere student één belangrijke integratiebeslissing en bereidt daar individueel een korte toelichting op voor.
- **Toets:** Het groepsproduct krijgt een groepsscore; de individuele toelichting bepaalt een apart deel van het cijfer.
- **Leerdoel:** blijft gelijk
- **Beperking:** Dit verhoogt de beoordelingslast en vraagt vooraf heldere weging tussen groeps- en individuele componenten.
- **Meters:** Docentbelasting gemiddeld · Borging van leren hoog · Implementeerbaarheid gemiddeld

## T4 — Kritische beoordeling van een onderzoeksartikel

- **Onderdeel:** Toets
- **Houding:** herstellen
- **Rol leerdoel:** anker
- **Werkvorm:** individueel
- **Beoordeling:** met cijfer
- **Niveau:** Master — Geneeskunde (klinische epidemiologie)
- **Kleur:** teal
- **Situatie-tag:** ass-not-robust

**Samenvatting:** De schriftelijke beoordeling van een onderzoeksartikel is eenvoudig te ondersteunen met AI, terwijl het leerdoel juist vraagt dat de student resultaten en beperkingen zelf weegt. Het herontwerp maakt dat redeneerproces beter zichtbaar.

**Situatie:**

Masterstudenten Geneeskunde schrijven individueel een kritische beoordeling van ongeveer 800 woorden over een gepubliceerde studie. Zij formuleren de klinische vraag, beoordelen relevante aspecten van de methode en concluderen wat de resultaten betekenen voor de praktijk.

De coördinator ziet dat verschillende inzendingen sterk op elkaar lijken in structuur en formulering. De PICO wordt meestal correct weergegeven en methodologische termen worden overtuigend gebruikt, maar de uiteindelijke afweging van resultaten, beperkingen en toepasbaarheid blijft soms oppervlakkig.

Dat maakt de kern van de opdracht minder zichtbaar. PICO formuleren en standaardbeperkingen benoemen zijn deelvaardigheden. Het belangrijkste leerdoel is dat de student tot een beargumenteerde conclusie komt op basis van een eigen weging van het artikel.

**Waarom kwetsbaar:**

- Generatieve AI kan een artikel snel structureren volgens bekende EBM-kaders en standaardkritiek formuleren.
- Wanneer studenten hetzelfde artikel beoordelen, worden overeenkomsten in inhoud en formulering nog waarschijnlijker.
- Een nette tekst laat niet zien welke bevindingen de student doorslaggevend vond voor de conclusie.
- Het huidige product maakt het eigen redeneerproces onvoldoende zichtbaar.

**Onderliggend probleem:**

De toets vraagt nu vooral om een eindtekst, terwijl de gewenste bekwaamheid bestaat uit wegen en concluderen. De constructive alignment wordt sterker wanneer leeractiviteit en toets expliciet bewijs verzamelen van die afweging.

**Leerdoel:** De student kan een beargumenteerde conclusie formuleren op basis van het wegen van resultaten en beperkingen van de studie, inclusief toepasbaarheid.

### Aanpassing 1 — Verschillende studies, zelfde beoordelingskader

- **Leeractiviteit:** Iedere student krijgt een andere studie die dezelfde soort klinische vraag of methodologische principes aanspreekt. Studenten gebruiken hetzelfde beoordelingskader, maar moeten de afweging op hun eigen artikel toepassen.
- **Toets:** De schriftelijke beoordeling blijft bestaan, maar de rubric legt het meeste gewicht op de relatie tussen resultaten, beperkingen, toepasbaarheid en conclusie.
- **Leerdoel:** blijft gelijk
- **Beperking:** Ook een individueel artikel kan met AI worden beoordeeld. Deze aanpassing vermindert onderlinge kopieerbaarheid, maar borgt het eigen denken niet volledig.
- **Meters:** Docentbelasting gemiddeld · Borging van leren laag · Implementeerbaarheid makkelijk

### Aanpassing 2 — Maak de afweging zichtbaar vóór de eindtekst

- **Leeractiviteit:** Studenten vullen tijdens een begeleid moment een compact weegschema in: welke twee of drie resultaten dragen de conclusie, welke beperkingen veranderen de interpretatie en wat betekent dit voor toepasbaarheid?
- **Toets:** De uiteindelijke tekst bouwt voort op dit schema. Zowel de inhoud van de afweging als de eindconclusie wordt beoordeeld.
- **Leerdoel:** blijft gelijk
- **Beperking:** Het schriftelijke eindproduct kan nog met AI worden ondersteund. De kracht zit in het vooraf vastgelegde redeneerwerk en de inhoudelijke consistentie daarmee.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid gemiddeld

### Aanpassing 3 — Voeg korte live verantwoording toe

- **Leeractiviteit:** Studenten schrijven hun beoordeling met de toegestane hulpmiddelen en selecteren vooraf één punt waarvan zij verwachten dat een beoordelaar erop kan doorvragen.
- **Toets:** Na inlevering volgt een kort gesprek waarin de student de conclusie verdedigt en reageert op een tegenargument, alternatieve interpretatie of extra klinische context.
- **Leerdoel:** blijft gelijk
- **Beperking:** Dit kost contacttijd en vraagt consistente beoordelingsvragen. Bij grote cohorten kan steekproefsgewijze of groepsgewijze organisatie nodig zijn.
- **Meters:** Docentbelasting hoog · Borging van leren hoog · Implementeerbaarheid moeilijk

## T5 — Het onderzoeksvoorstel voor de thesis

- **Onderdeel:** Toets
- **Houding:** herstellen
- **Rol leerdoel:** anker
- **Werkvorm:** individueel
- **Beoordeling:** met cijfer
- **Niveau:** Master — Geneeskunde
- **Kleur:** teal
- **Situatie-tag:** ass-not-robust

**Samenvatting:** Een goed geschreven onderzoeksvoorstel laat niet automatisch zien hoe de student tot de onderzoeksvraag en methode is gekomen. De toets wordt daarom aangevuld met bewijs van het ontwerpproces en inhoudelijke verantwoording.

**Situatie:**

Een student bespreekt met de begeleider een breed onderzoeksinteressegebied en levert enkele weken later een opvallend uitgewerkt voorstel in. De onderzoeksvraag is scherp geformuleerd en de methode lijkt passend, maar tijdens het gesprek kan de student moeilijk uitleggen welke literatuur en afwegingen tot deze keuzes hebben geleid.

Ook hier is dat geen bewijs van ongeoorloofd AI-gebruik. Wel laat de situatie zien dat een schriftelijk voorstel op zichzelf onvoldoende informatie kan geven over het onderzoeksontwerp dat de student beheerst.

Juist bij een thesisvoorstel is dat problematisch, omdat de onderzoeksvraag en methode richting geven aan maanden vervolgwerk.

**Waarom kwetsbaar:**

- AI kan helpen bij het formuleren van onderzoeksvragen, literatuurlacunes en methodesecties.
- Een plausibele tekst kan ontstaan zonder dat de student de relevante literatuur voldoende heeft doorgrond.
- De begeleider beoordeelt vaak het voorstel als product, terwijl de kwaliteit van het ontwerpproces impliciet blijft.
- Wanneer onduidelijk is hoe keuzes tot stand kwamen, kan vroeg in het traject een zwakke basis worden gemist.

**Onderliggend probleem:**

Een onderzoeksvoorstel is waardevol omdat het laat zien dat de student een onderzoeksvraag kan afbakenen en een passende aanpak kan ontwerpen. Dat vermogen wordt beter zichtbaar wanneer het voorstel wordt gekoppeld aan enkele concrete processtappen en aan mondelinge verantwoording.

**Leerdoel:** De student kan een onderbouwd onderzoeksvoorstel ontwerpen voor het beantwoorden van een onderzoeksvraag.

### Aanpassing 1 — Bespreek de redenering achter het voorstel

- **Leeractiviteit:** Het schrijfproces blijft grotendeels gelijk, maar studenten weten dat zij kernkeuzes uit het voorstel inhoudelijk moeten kunnen toelichten.
- **Toets:** Na inlevering volgt een kort gesprek over de afbakening van de vraag, gebruikte literatuur, methodekeuzes en overwogen alternatieven.
- **Leerdoel:** blijft gelijk
- **Beperking:** Een gesprek kan worden voorbereid. Doorvragen op concrete artikelen en alternatieve keuzes maakt oppervlakkige voorbereiding minder effectief.
- **Meters:** Docentbelasting hoog · Borging van leren hoog · Implementeerbaarheid gemiddeld

### Aanpassing 2 — Leg enkele ontwerpstappen vooraf vast

- **Leeractiviteit:** Studenten leveren vóór het volledige voorstel een beknopte vraagverkenning en een eerste methodeschets aan. Feedback richt zich op de redenering, niet op formulering.
- **Toets:** Het eindvoorstel wordt beoordeeld in samenhang met deze eerdere ontwerpkeuzes en met de manier waarop feedback is verwerkt.
- **Leerdoel:** blijft gelijk
- **Beperking:** Extra mijlpalen kunnen bureaucratisch worden. Beperk ze tot stappen die echt informatie geven over het ontwerpdenken.
- **Meters:** Docentbelasting gemiddeld · Borging van leren hoog · Implementeerbaarheid gemiddeld

### Aanpassing 3 — Vergelijk bewust met AI-alternatieven

- **Leeractiviteit:** Nadat de student een eerste eigen vraag en aanpak heeft geformuleerd, laat die AI enkele alternatieven genereren. De student vergelijkt deze met het eigen ontwerp en bepaalt of er aanleiding is iets aan te scherpen.
- **Toets:** In een korte toelichting bespreekt de student één alternatief dat bewust is verworpen of overgenomen en onderbouwt waarom.
- **Leerdoel:** blijft gelijk
- **Beperking:** Deze variant werkt alleen als het eigen eerste ontwerp vooraf is vastgelegd. Anders is niet zichtbaar waarop de vergelijking is gebaseerd.
- **Meters:** Docentbelasting gemiddeld · Borging van leren gemiddeld · Implementeerbaarheid makkelijk


---
Wiki summary: [[Kai - AI Onderwijs Herontwerp scenario collection]]
