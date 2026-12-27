---
type: concept
aliases: ["Virtual patients", "AI patient actor", "AI simulated patient", "Virtuele patiënt"]
tags: [level/medical-education, topic/tutoring]
created: 2026-12-11
updated: 2026-12-27
---
# LLM virtual patients

**Definition.** Chatbots, often with voice or an avatar, that play a patient from a case script so students can practise history taking, clinical reasoning and communication, usually with automated feedback afterwards.

## Why it matters for AI in education
Standardized patients are expensive and scarce; LLM patients allow unlimited, low-stakes practice. Kai's own LEAP chatbots use the same scenario-simulation design for lab troubleshooting ([[Kai - LEAP troubleshooting chatbots (draft article)]]).

## Evidence
- Pre-LLM virtual patients: skills SMD 0.90 vs traditional teaching, knowledge similar; low-quality evidence. Source: [[Kononowicz et al. 2019 - Virtual patient simulations in health professions education]]
- GPT-3.5 patient: 98% plausible, but invents details when the script is silent. Source: [[Holderried et al. 2024 - A GPT-powered chatbot as a simulated patient]]
- GPT-4 patient plus feedback: close agreement with a human rater. Source: [[Holderried et al. 2024 - LLM simulated patient with automated feedback for history taking]]
- Review of 39 studies: mostly system evaluations with 10–50 students; little multimorbidity, inconsistent metrics. Source: [[Li & Lebai Lutfi 2026 - LLM-based virtual patient systems for history-taking: systematic review]]
- RCT (n = 84): +10.5 points history taking and more empathy vs traditional methods. Source: [[Luo et al. 2025 - LLM digital patient system enhances history-taking skills]]
- Matched cohort: transfer to real standardized patients at OSCE (d = 0.52), mainly for strong students. Source: [[He et al. 2026 - LLM virtual standardized patients and history-taking]]
- Simulation plus AI feedback beats simulation alone. Sources: [[Brügge et al. 2024 - LLM patient simulation and structured feedback improve clinical decision making]], [[Borg et al. 2026 - AI-generated feedback after social robotic virtual patient interactions]]
- Dental RCT: AI patients beat peer role-play for communication. Source: [[Xie et al. 2026 - AI virtual patients for dentist-patient communication training]]
- Don't replicate real patients; best for foundational skills. Source: [[Masters et al. 2025 - AMEE Guide 178 AI in HPE assessment]]
- Scenario A1 in Kai's tool: AI patient as extra practice, embedded in human feedback. Source: [[Kai - AI Onderwijs Herontwerp scenario collection]]

### From the AI Cognition Observatory
- An AI patient with a questioning tutor improved interview skills in a later exam without the tutor, not diagnostic accuracy. The control group only read cases and never practised with a simulated patient. Source: [[Yang et al. 2026 - Multi-agent AI patient for clinical interview training]]
- Interview scores were higher with a human patient than with a text-based AI patient (23.9 vs 22.7, p = .001). Source: [[Yanagita et al. 2026 - AI versus human standardized patient]]
- Students rated their own active engagement higher with the AI patient (6.2 vs 5.8 of 7); satisfaction and rapport did not differ significantly. Source: [[Yanagita et al. 2026 - AI versus human standardized patient]]
- Adaptive support on demand was more balanced and let students choose what they needed (design study). Source: [[Chen et al. 2026 - Metacognitive scaffolding for clinical reasoning beyond Socratic questioning]]

## Tensions and open questions
- Most outcomes are immediate; long-term clinical transfer unknown
- Feedback seems to be the active ingredient, not the simulation itself
- Weaker students may benefit less ([[AI and equal opportunity]])
- Emotional realism and non-verbal cues remain weak
- **AI patient: what is it compared with?** Training with one beat reading cases ([[Yang et al. 2026 - Multi-agent AI patient for clinical interview training]]), but students performed somewhat better with a human patient than with a text-based AI patient ([[Yanagita et al. 2026 - AI versus human standardized patient]]). The second study did not measure learning.

## Related
- [[Intelligent tutoring systems and virtual patients]] · [[AI-generated feedback]] · [[Socratic questioning]]
