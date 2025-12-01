# FlourishAI: The Adaptive Multi-Agent Tutor 🎓✨

> > *Track: Agents for Good*

FlourishAI is a multi-agent system designed to provide personalized, accessible education for everyone—from students with Dyslexia/ADHD to PhD researchers. It features long-term memory, multimodal grading, and a self-correcting pedagogical loop.

## 🌟 Key Features

* **🧠 Multi-Agent Orchestration:** A central brain routes tasks to 6 specialized sub-agents.
* **🛡️ The Critic Loop:** A "Pedagogical Critic" agent audits every lesson for accessibility and safety before the user sees it.
* **💾 Long-Term Memory:** Users can save their progress via a unique 5-character Access Code.
* **👁️ Multimodal Grading:** Upload handwritten homework, and the Vision Agent grades it and offers feedback.
* **🎨 Smart Personas:** Switches instantly between "Coach," "Professor," and "Visual" teaching styles.
* **📊 Visual Analytics:** Generates Python-rendered progress charts on demand.

## 🏗️ Architecture

The system is built using **Google's Agent Development Kit (ADK)** and **Gemini 2.5**.

| Agent | Role | Model |
| :--- | :--- | :--- |
| **Orchestrator** | Routes traffic & manages state | Gemini 2.5 Flash |
| **User Profiler** | Interviews users & builds JSON profiles | Gemini 2.5 Flash |
| **Curriculum** | Generates lessons & researches topics | Gemini 2.5 Pro |
| **Critic** | Quality control & accessibility auditor | Gemini 2.5 Flash |
| **Assessment** | Generates quizzes & mock exams | Gemini 2.5 Flash |
| **Vision** | Analyzes images & handwriting | Gemini 2.5 Flash |

