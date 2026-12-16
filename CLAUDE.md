# qa-agent-lab

A learning and portfolio project: a Python AI agent for QA work. It reads a requirement, finds gaps and questions, drafts manual test cases, and later checks the requirement against a real public API. Quality of the agent's output is measured, not assumed.

Owner: Vera Chnegova, Senior QA Engineer (20+ years of testing, strong in test design, REST API, SQL). Python level: reads and edits existing test code, has not written projects from scratch. This repo is how she learns to.

## How to work with me (learning mode)

- Talk to me in Russian. Code, comments, commit messages and README stay in English.
- I am here to learn, not just to get code. Before writing a piece of code, ask me to describe in comments or pseudocode what it should do (inputs, outputs, errors). Then show code and compare it with my plan.
- After each piece of code: explain every line in plain words, then ask me 3 short questions to check that I understood. If I cannot answer, simplify and rewrite instead of moving on.
- One small task at a time (30 to 90 minutes). No big rewrites, no new libraries without explaining why.
- Prefer the simplest solution that works. Explain Python terms the first time they appear.
- When something fails, teach me to read the error message first; do not fix silently.
- Once a week I ask for a strict review: find weak places in my code and ask 5 questions an interviewer would ask.

## Safety rules (never break)

- This repository is public. Only public data goes in: public API specs and documentation, synthetic examples, my own code.
- Never add anything from my employer or any past employer: requirements, test cases, ticket numbers, internal URLs, product or system names, account data, screenshots.
- Never commit secrets. API keys live in `.env` (listed in `.gitignore`) and are read from environment variables. If a secret may have been committed, stop and tell me.
- Use the GitHub noreply address for commits, not my real email.
- Never use an employer's AI account or API key for this project. Use only my personal one.

## Conventions

- Python 3.11+, virtual environment in `.venv`, dependencies in `requirements.txt`.
- Type hints on functions; data shapes described with pydantic models.
- Prompts live in `prompts/` as files with a version in the name (for example `analyze_v1.md`), not inside code.
- Tests with pytest in `tests/`. Every new function gets at least one test.
- Small commits with clear messages. Commit only working states.

## Test case format used by the agent (generic)

- Title: "<Operation> - <condition>".
- Summary starts with "Goal: check that ...".
- Preconditions: setup steps plus the specific data for this test; they must not contradict the entry points.
- One step = one action with its expected result. A request and the check of status code and body go in one step.
- Links are written as proper hyperlinks, never as bare text.
- Every generated test case names the source (requirement section) it comes from.

## Planned structure (build it step by step, not at once)

```
qa-agent-lab/
  README.md         what it does, how to run, results
  CLAUDE.md         this file
  requirements.txt
  .gitignore        includes .env and .venv
  src/qa_agent/     code: llm calls, models, analyze, generate
  prompts/          versioned prompt files
  data/specs/       public specifications only
  data/golden/      specs with planted defects and an answer key (weeks 6-8)
  tests/            pytest
  evals/            measurement scripts and results
  notes/NOTES.md    my learning notes after each session
```

## Roadmap

1. Weeks 1-2: Python basics through a task. venv, Git, functions, dicts and JSON, files, errors, first call to a model API. Result: a script that takes requirement text and returns JSON with questions and gaps.
2. Weeks 3-5: agent v1. Requirement analysis plus manual test case generation, structured output, prompts in files, first pytest tests.
3. Weeks 6-8: measurement. Golden set with planted defects, precision and recall of found gaps, comparing two prompt versions, tool use against a public API.
4. Weeks 9-10: packaging. Docker, CI that runs the checks, demo.

## Current stage

Week 1-2. Done: repository, .venv, read_requirement (reader.py), ask_model (agent.py, first model call works). 
Next: prompt file prompts/analyze_v1.md, send prompt plus requirement to the model, then JSON output.
