---
type: meeting
kind: meeting
date: 2026-10-19
date_estimated: false
language: mixed
project: "[[exquAIro]]"
status: notes
summary: "Review of course evaluations and slides; shift from writing code to reasoning about code; six ML coding competencies for biomedical researchers."
raw: "[[raw/my-archive/exquAIro/Editorial Board meetings]]"
created: 2026-12-11
updated: 2026-12-11
---
# 2026-10-19 exquAIro editorial board – evaluations and modelling slides

> [!summary] English summary
> Review of course evaluations and slides; shift from writing code to reasoning about code; six ML coding competencies for biomedical researchers.

19-10

Zie bijlage het stuk dat ik a.s. maandag met jullie wil bespreken, inclusief verzoek om te kijken naar de volgende inputs:

1. 5-10min - Evaluatieformulieren > Kunnen we dit voorlopig vastklikken of moet nog iets aangescherpt?
> prima wat mij betreft 

2. <30min - Evaluaties > Wil hier graag jullie extra paar ogen om te kijken of er iets is dat we anders moeten doen. Zijn een aantal one-pagers. Ik zou met name focussen op de paar topics waar je ook beeld bij hebt, hoeft niet alles door te nemen. Gaat met name om dat iemand anders ook een keer naar kijkt en we samen vaststellen of er nog iets aangepakt moet worden.
> Wat me op viel:
- Trainer data driven visualization (Ralph) unclear
- FMT: 
	- Claude code wordt veel genoemd > focus op pseudocoding
	- Alignment assignment with slides (skeleton sloot niet helemaal aan)
- Programming/data fundamentals: 
	- Niveau verschil is problematisch
	- Shift nadruk: ipv focus op schrijven van code, focus op begrip van en redeneren over computer systemen. 
- TBM: coding niveau verschil wordt weer duidelijk

2. <15min - Fundamental Modelling Techniques (voor volledigheid slides in bijlage) >  ik heb nu een soort ‘alle basismodellen, supervised en unsupervised’ ervan gemaakt, maar wil graag input op hoe de flow beter te maken. Ook moet de case nog wat op de schop, maar gok dat ik daar zelf mee aan de bak moet (met Claude).

>Mijn kijk op de slides:

- In begin meer nadruk op: regressie kan je gebruiken voor **prediction** naast statistische analyse. Evt illustreren met een inter/extra-polatie van data om in te zien dat dat ook maar een voorspelling is. Hiervoor gebruiken we de beta's en intercept (ipv p-value)
- Met voorspelling gaat het dus om **de data zo goed mogelijk te modeleren**. Daar zijn meerdere manieren voor, met elk z'n pro and cons. 
- Gebruik deze fundamentals om alvast kern competenties van ML coding (data structures, data flow, etc) te embedden. Geef aan welke stukken aan code hetzelfde zijn (load.model etc) en wat anders (functions/libraries). Meer uitleg in de trant van slide 21 (part 2)
- Slide 36 (part 2) liever namaken ipv zo copy-paste


| Competency                                          | What a biomedical researcher should understand                                                                                                                                                                                                                             |
| --------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Data structures and representation**           | How data is represented in Python (variables, lists, dictionaries, DataFrames, NumPy arrays, and tensors). <br><br>How datasets are organised (into samples, features, and labels). <br><br>How data types and dimensions (shapes) determine what operations are possible. |
| **2. Data flow and transformations**                | How data moves through an ML pipeline (loading, cleaning, preprocessing, splitting, training, prediction, and evaluation). <br><br>How functions transform data and pass outputs to subsequent operations.                                                                 |
| **3. Computational logic and execution**            | How Python executes instructions using functions, conditions, loops, and operations. <br><br>How these concepts relate to ML processes such as iterations, batches, epochs, and parameter updates.                                                                         |
| **4. Code organisation and libraries**              | How programs are organised into functions, modules, and reusable components. <br><br>How ML libraries such as pandas, scikit-learn, and PyTorch work together, and how to understand and modify code that calls these libraries.                                           |
| **5. ML workflow and scientific validity**          | How computational choices influence the validity of an ML experiment: data splitting, preprocessing, data leakage, model selection, validation strategies, and performance metrics. <br><br>How to translate a research question into a computational workflow.            |
| **6. Verification, debugging, and reproducibility** | How to determine whether code behaves as intended, identify errors, inspect intermediate results, and evaluate AI-generated code. <br><br>How to make analyses reproducible through documentation, random seeds, saved configurations, and version control.                |


https://primmportal.com
https://www.sciencedirect.com/science/article/pii/S2666920X25001778
https://cs.brown.edu/courses/csci0111e/fall26/index.html

---
Wiki summary: [[Kai - exquAIro notes (2026)]]
Idea extracted: [[From writing code to reasoning about code]]
