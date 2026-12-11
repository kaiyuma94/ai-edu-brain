---
type: meeting
kind: course
date: 2026-09-22
date_estimated: false
language: en
project: "[[exquAIro]]"
status: notes
summary: "Course notes: agent definition, architectures (ReAct, BDI), prompting, tools and MCP, memory, orchestration, evaluation."
raw: "[[raw/my-archive/exquAIro/Notes Advanced Program]]"
created: 2026-12-11
updated: 2026-12-11
---
# 2026-09-22 exquAIro Advanced Program – agentic AI day 1

## Agentic AI day 1
day 1 (22 sept)

Learning goals:
- Implement best practices of building agentic systems
- how to do this with an open weights LLM
- understand the (hardware) requirements of using agentic systems
- build guardrails
- verschil MCP, skills, tool calling 

**Definition Agent:**
An AI agent is an algorithm that can use **tools** and make **decisions** in a **loop** to accomplish a **goal**

**Agent outline:**
- system prompt (no JSON structured output required)
- accessible tools > tools executed in python (access given) + JSON structured
- user query
- memory in vector database + RAG

- Memory could be stored in a vector database (even separated into semantic, episodic, procedural labels, but this does not have to be done)
- Knowledge graphs can also be used for memory (e.g. Wikipedia)

> note on the distinction between memory and grounding of knowledge. 


**Multi-agent outline:**

![[Pasted image 20260922110902.png]]

Written in Python

ChatGPT/Claude can also be requested to create "subagents"


**The paradigm shift from AI agents**
![[Screenshot 2026-09-22 at 11.22.18.jpg]]

![[Screenshot 2026-09-22 at 11.23.07.jpg]]


Difference between Chatbot and GenAI Agent

![[Pasted image 20260922112434.png]]

![[Pasted image 20260922112759.png]]

not a dichotomy: each step in the agentic workflow consists of a linear non-agentic LLM flow

## Core concepts of agentic AI

![[Screenshot 2026-09-22 at 12.01.19.jpg]]

Proper agentic systems have ~1000 lines of code of instructions 
Everything is controlled through text in- and outputs

![[Pasted image 20260922131919.png]]


## Agentic Architectures
###  ReAct (Reasoning-Act), especially good for specific agentic tasks

![[Pasted image 20260922132130.png]]

### BDI (Belief-desire-intention), better for creative tasks

![[Pasted image 20260922132232.png]]

ReAct picks action, BDI commits to a goal

![[Pasted image 20260922132637.png]]

> Feedback on trainer: one exercise was not discussed 


## Prompting agentic AI

![[Pasted image 20260922134251.png]]
Remember that one prompt is seen many more time, so have tight control.

![[Screenshot 2026-09-22 at 13.44.32.jpg]]E.g. let agent print output in between

#### Prompt cheat-sheet for LLMs

![[Pasted image 20260922134643.png]]
+tell the model what it should NOT do
+let it request for information when it's the task is not clear


## On Tools

![[Pasted image 20260922142425.png]]

You have to register the tool use in the system prompt:
![[Pasted image 20260922142559.png]]

Scope the tool tightly: one tool, one clear purpose, described for the model

![[Pasted image 20260922143132.png]]

![[Pasted image 20260922143335.png]]

### MCP 

![[Pasted image 20260922143405.png]]

![[Pasted image 20260922143725.png]]

>Example how to code a tool

![[Pasted image 20260922143807.png]]

![[Pasted image 20260922143932.png]]

## Memory

Two axes to organize agent memory

![[Pasted image 20260922145025.png]]

Short term: SQLite
Long term: vector store, LangGraph alternative

Memory is not free:

![[Pasted image 20260922145742.png]]


## Orchestration and multi-agent setups

![[Pasted image 20260922145918.png]]

### the Orchestrator / Supervisor

![[Pasted image 20260922150025.png]]


![[Pasted image 20260922150349.png]]



## Evaluation / Quality Assurance 

### 3 steps:

![[Pasted image 20260922153606.png]]

![[Pasted image 20260922153845.png]]

Use LLM-as-a-judge
![[Pasted image 20260922154403.png]]

![[Pasted image 20260922154906.png]]

![[Pasted image 20260922155351.png]]

![[Pasted image 20260922155511.png]]

---
Wiki summary: [[Kai - exquAIro notes (2026)]]
