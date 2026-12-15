---
type: draft
date: 2026-12-13
date_estimated: true
language: nl
project: "[[exquAIro]]"
status: draft
summary: "Planning a GenAI/LLM workshop for the exquAIro executive bootcamp (1 April) with a co-trainer; a clinician's input on where AI could support the outpatient care pathway, with time-saving estimates and workshop formats."
raw: "[[raw/my-archive/Inbox 2026-12-15/Note over exquAIro executive bootcamp]]"
created: 2026-12-15
updated: 2026-12-15
---
# Executive bootcamp GenAI workshop – clinician input (Dec 2026)

> [!summary] English summary
> Kai and a co-trainer design a workshop on GenAI and LLMs for the [[exquAIro]] executive bootcamp and the 1 April workshop (brief in an email of 13 December). A clinician colleague sketched the outpatient care pathway now vs with AI support:
> 1. **Triage of referrals**: AI proposes accept/reject, urgency and extra tests; doctor approves (estimated 5–10 min per referral, about 50% saved).
> 2. **Consult preparation**: LLM summarises the record, what changed since the last contact, and points for the consult (10–15 min, about 50% saved). Workshop format: prepare a consult from a (simulated) EPIC record with and without an LLM → idea [[Consult preparation with and without an LLM]].
> 3. **Consult**: ambient listening writes the note; AI suggests differential diagnosis and tests.
> 4. **Treatment plan**: decision support (generics, expensive drugs, guideline citations, interaction checks).
> 5. **Shared decision-making summary** and app instructions for the patient.
> 6. Split clinical and outpatient processes; home monitoring in follow-up.
> 7. AI-advised follow-up intervals instead of tradition-based ones.
>
> Open: can an EPIC record be simulated (education version of EPIC exists)? The note ends with an unfinished heading "dit zijn leerdoelen" (learning objectives still to write).
>
> Related: [[Human in the loop]], [[Automation bias]], [[Deskilling, never-skilling and mis-skilling]].


Voor exquAIro executive bootcamp en de workshop van 1 april moet ik samen met Wouter een workshop maken over GenAI en LLMs. 


zie mail Ilya 13 december

Dit is input van Gerard:

Hierbij mijn reactie. Mijn gedacht hierover dat ik beschrijf hoe het nu gaat, en hoe het zou kunnen gaan met goede AI ondersteuning

1. Triage nu: Er wordt een verwijsbrief met beschrijving klachten / werkdiagnose geschreven. Die is soms niet volledig en er moet aanvullend onderzoek worden opgevraagd. We analyseren deze verwijsbrief als dienstdoende arts, accepteren en verwerpen die, en orderen een eerste poli consults met eventueel aanvullend onderzoek waar die een vraag voor typt.

Triage AI: Een AI systeem is getraind op al die verwijzingen die al eerder gedaan zijn, en heeft geleerd welke urgentie en welk aanvullend onderzoek er bij hoort. Een AI agent checkt standaard of er nog aanvullende info bij de verwijzers zijn. De AI geeft de dokter een voorstel voor acceptatei / afwijzingn, urgentie, en aanvullend onderzoek met vraagstelling . Deze hoeft slechts te accorderen / aan te passen.

Tijdswinst: Zonder AI: 5 – 10 min per verwijzing, met AI – 50%

2. Consult voorbereiding: De arts werkt alle brieven, notities, onderzoek door om te kijken wat de stand van zaken is. Hij / zij maakt handmatig een samenvatting in de consultnotitie met recente ontwikkelingen of een samenvatting van de hele voorgeschiedeninis.  Hij noteert aandachtspunten voor het consult. Vraagt aanvullende testen aan die moeten worden gedaan tijdens consult. De dokter vraagt het secreatriaat een vragenlijst aan de patiënt te geven.

Met AI: De LLM doet drie dingen: 1. Samenvatting hele VG vanuit dossier met highlights belangrijk afwijkingen bij aanvullend onderzoek (2) Een analyse wat er is gebeurd sinds laatste contact en (3) aandachtspunten voor consult , evt onderzoek dat moet worden aangevraagd.  Er wordt een vragenlijkst klaargezet die moet worden afgenomen.

Tijdswinst: Zonder AI 10 – 15 min; met AI – 50%

Aansprekend voorbeeld: Werkvorm waar we de deelnemers enerzijds een EPIC dossier geven met als vraag om het consult voor te bereien; en (2) met een LLM model die ze mag helpen.

Uitdaging: Kunnen we een EPIC dossier zelf simuleren?  Er is een educatie versie van EPIC, dat weet ik wel … Miscchein goed om dat open AI filmpje van Stephanie daar bij te zetten.

- Om jullie een beeld te geven: Hoeveel notities per patiënt?
-  **Outpatient visits:** Usually **1 main progress note per visit**, averaging about **5,002 characters**(roughly 400–900+ words depending on the specialty and whether it's a new or follow-up visit). *(citation links from a Google AI overview removed here; see raw original, not checked)*
- **Hospital stays:** Much higher volume—often **multiple notes per day**. One study of medicine admissions found an average of **4.9 daily progress notes per admission**, on top of shift-based nursing notes, consults, and discharge notes. *(citation links from a Google AI overview removed here; see raw original, not checked)*
- **Long-term patient files:** Patients with chronic conditions or repeated visits can rack up **hundreds of notes** over time. One large EHR study reported a median of **359 notes** per patient in its final year of tracking, with even higher counts for patients admitted to the hospital. *(citation links from a Google AI overview removed here; see raw original, not checked)*
- **Care team contributors:** A single file isn't just doctors—nurses, specialists, therapists, dietitians, and social workers all add notes to the record. *(citation links from a Google AI overview removed here; see raw original, not checked)*

3. Consult. Hierbij mis ik nog: Consult ondersteuning met AI en Ambient listening; die de notitie van de arts zelf maakt op basis van meeluisteren.

De AI suggereert een werk of differentiaal diagnose, bijpassend  aanvullend onderzoek, en suggereert een vraagstelling hiervoor. De AI denkt ook mee bij voorgenomen aanv onderzoek van de arts, en informeert over de bijdrage aan diagnostiek bij vergelijkbare casus.

Aansprekend voorbeeld: Demonstratie van nooit meer typen?  Of een video van een consult laten analyseren door mensen met en zonder AI support?

4. Behandelplan:  Ondersteuning van besluitvorming: (1) Generiek geneesmiddel ipv specialite (2)meedenken over indicatie dure geneesmiddelen, en suggestie alternatieven?  (3) Ik zou meedenken behandelplan ook direct refereren aan tool die passende beroepsrichtlijnen citeert en aangeeft wat deze in dit geval zeggen over deze casus.  Dit is wat recht toe recht aan ivm QALY berekening, maar wel iets waar deze info wel inzit. (richtlijnen worden immers gemaakt met goed onderzoek waar patiënt uitkomsten zijn meegenomen). Medicaite interatie chekc prima plan.

5. Behandelplan: Prima om samenvatting van de gezamenlijke besluitvormgin met de patiënt mee te laten gaan, en bv medicatei inname of leefstijladviezen te harmoniseren met de agenda van de patiënt. Daarnaast via app goede instructie.

Voorbeeld :Ditto

6. Ik zou de klinische en poliklinische processen hier splitsen. Home monitoring zou prachtig geïntegreerd kunnen worden bij follow up van de poliklinische patiënt.

7. Een AI getraind advies wat een relevant tijdsinterval zou kunnen zijn om patiënt terug te zien, lijkt me ook een hele mooie. Er worden op basis van historie of traditie bepaalde internvallen aangehouden, maar deze zijn eigenlijk nooit goed onderbouwd geweest; als je dit proces kunt verbeteren op basis van leren van oude consulten, zou dat erg mooi zijn!

Dit zijn zo wat eerste gedachten!

----

dit zijn leerdoelen 