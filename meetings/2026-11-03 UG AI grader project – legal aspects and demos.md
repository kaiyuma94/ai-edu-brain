---
type: meeting
kind: meeting
date: 2026-11-03
date_estimated: false
language: en
project: "[[Faculty AI in education]]"
status: notes
summary: "UG AI grader project: legal briefing (GDPR art. 22, AI Act, exam rules), timeline, and demos of two existing grading tools."
raw: "[[raw/my-archive/AI onderwijs/AI UG grader]]"
created: 2026-12-11
updated: 2026-12-11
---
# 2026-11-03 UG AI grader project – legal aspects and demos

## 3 november

Agenda
- Informal presentation by Tim van Zuijlen on key legal aspects (10 min)

The law doesn't ban AI grading, but it limits.
**3 rule sets:**
- AVG/GDPR > Personal data (name, p-number, student answer)
	- This requires a reason. Because of hierarchy, there is no free consent. Processing only goes in the legal ground of providing education.
	- Can we use AI? 
		- Article 22 > automated decision. Automated system cannot be solely responsible> meaningful oversight. Oversight has to be another entity, and not the student as they are being subjected to the system. 
- EU AI ACT > human oversight required on high risk tasks (such as grading)
	- AI act is about safety, not fundamental rights (such as GDPR). For the AI Act, sampling answers would be fine as safety can be measured. For the GDPR, it's more complicated. 
	- For automated systems, the impact is much higher compared to a single human. The rules need to be fair and safe (enough). 
- Existing rules on examination

- Update on ongoing work in the project (20 min)
	- Rubric in december
	- Vote on functionalities in January
	- 2027 > devs will create functionalities
	- 2027 > DPIA

- Preliminary results user research (survey + focus groups lecturers; students) 
- First insights literature analysis 
- Informal demo(s) on existing assessment tool(s) (10 min)

**Wout van Wezel (FEB)**
For exams:
- Imports course materials from Brightspace
- Summarizes materials
- Generate answer keys of exam based on course materials
- System forces a test
- Grade everything
- Statistics / qualitative interpretation

For assignments:
- Import > creates markdown (pictures are downloaded and injected in md)
- Apply answer key with LLM

Used for many first year courses at FEB.


**Wouter Kruijne (GMW) - Heymans AI (uses Claude)**
Tool does two things:
1) Grading
Useful for written answer exams with a relatively restrained format. 

Declarative knowledge

grading in 3 steps
	1) markdown file with exam + answer key > validation of exam with LLM > improved exam
	2) exam
	3) upload attempts > run analysis > qualitative error analysis (= all errors are sent to LLM. Question: Do you notice mistakes)

2) Chat quizzes
Chat to quiz student knowledge.
Chunks topic > creates question for student


- Discussion / work session: evaluation rubric (45 min) > next time. Mural [link](https://app.mural.co/t/teamios7359/m/teamios7359/1791295907239/9314ec35ca8521340a391f62bc6e93ee36a9082f)




---
Wiki summary: [[Kai - UG AI grader project meeting (Nov 2026)]]
