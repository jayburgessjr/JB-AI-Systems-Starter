# JB AI Systems Starter Platform

This repository is a **systems-first AI development platform** designed to govern,
scale, and compound Claude Code–based software projects.

This repo is intended to be used as a **GitHub Template Repository**.

Claude is treated as **labor**, not leadership.

---

## What This Repo Gives You

- A deterministic PSB (Plan → Setup → Build) operating system
- A bootstrap flow that generates a project spec automatically
- Domain presets (Web App, Data Platform, Agent System)
- A Project Launcher Dashboard (Next.js)
- A local "Spawn Project" flow
- Agent registry and metrics scaffolding
- Enforced architectural memory via Claude.md

---

## How To Use (End-to-End)

### 1. Create a New Project
- Click **Use this template** on GitHub
- Name your new repo
- Clone it locally

### 2. Bootstrap the Project Spec
```bash
python scripts/bootstrap.py
```
Answer 5 questions. Your spec is generated automatically.

### 3. Apply a Domain Preset
```bash
python scripts/apply_preset.py web_app
```
This fills in tech stack + constraints.

### 4. Launch the Dashboard
```bash
cd dashboard
npm install
npm run dev
```
Visit http://localhost:3000

### 5. Generate Issues & Build
Use Claude Code to:
- Generate GitHub issues
- Plan → implement → audit per issue
- Update docs continuously

---

## Supported Domains
- Web Application
- Data Platform
- Agent System

---

## Prime Directive
Build systems, not features.
Favor leverage, reuse, and correctness over speed.
