# Getting Started — Your First Exercise Set

This guide shows you the fastest way to get Python exercises into your students' hands using pre-built template repositories. You need a browser and a GitHub account, plus a terminal in Codespaces for a few short commands. You do not need to create exercises or build your own template repository for this guide.

- [Getting Started — Your First Exercise Set](#getting-started--your-first-exercise-set)
  - [The big picture](#the-big-picture)
  - [Prerequisites](#prerequisites)
  - [Step 1: Understand the tools](#step-1-understand-the-tools)
  - [Step 2: Pick a template repository](#step-2-pick-a-template-repository)
  - [Step 3: Create a Classroom 50 assignment](#step-3-create-a-classroom-50-assignment)
    - [3.1 Install the teacher CLI and sign in](#31-install-the-teacher-cli-and-sign-in)
    - [3.2 Register the assignment](#32-register-the-assignment)
    - [3.3 Build and publish the grading bundle](#33-build-and-publish-the-grading-bundle)
    - [3.4 Tell your students](#34-tell-your-students)
  - [Ready to teach?](#ready-to-teach)
  - [What next?](#what-next)

---

## The big picture

Here's what you'll end up with by the end of this tutorial:

```text
Existing template repo ──► Classroom 50 assignment ──► Student copies
(already built and       (you register this with       (each student
 ready to use)            the gh teacher CLI,           gets their own)
                          plus a grading bundle)
```

Classroom 50 is the free, open-source successor to GitHub Classroom, which GitHub has discontinued. The student workflow after accepting an assignment is unchanged: each student gets their own repository copy and opens it in Codespaces.

---

## Prerequisites

- A GitHub account. If you don't have one, sign up at [github.com](https://github.com).
- A Classroom 50 organisation and classroom. Your school's organisation owner creates these once (see [Classroom 50's CLI Teacher Guide](https://github.com/foundation50/classroom50/wiki/CLI-Teacher-Guide) steps 1–4). If your school has already set them up, just ask an administrator for the organisation name and classroom short name — you need both below.
- Access to GitHub and GitHub Codespaces. Some schools block these, so check with your IT team if you have trouble accessing them. More information here: [IT Network Requirements](it-network-requirements.md)

> **💡 Tip:** GitHub Education can provide extra Codespaces hours. Check what your school's plan includes, and tell students to stop unused Codespaces at the end of a lesson to save hours.

---

## Step 1: Understand the tools

Before you start, read the overview of the key concepts:

> **[Understanding the Tools](understanding-the-tools.md)** — a plain-English guide to GitHub, Classroom 50, Codespaces, version control, and Jupyter notebooks.

It takes about 10 minutes and explains how all the pieces fit together. You can come back to it later as a reference.

**When you're done, return here and move to Step 2.**

---

## Step 2: Pick a template repository

The **[Construct Template Repositories](construct-template-repos.md)** page lists every pre-built template repository available in this project. Each one bundles all the exercises for a topic — for example, `sequence` or `selection` — and is ready to use as a Classroom 50 assignment template.

Browse the table, then choose the template repo that matches what you want to teach this week.

> **🛠️ Can't find the combination you need?** See [Creating Custom Exercise Sets](creating-exercise-sets.md) for how to build your own template repos.

---

## Step 3: Create a Classroom 50 assignment

You register the assignment from a terminal, using Classroom 50's teacher CLI (`gh teacher`). Open this repository in Codespaces first: on the repository page, click the green **Code** button, select the **Codespaces** tab, then click **Create codespace on main**. Wait for it to finish starting, then open the Terminal by pressing `Ctrl+`` ` (or **Terminal > New Terminal** from the menu).

### 3.1 Install the teacher CLI and sign in

Run these two commands, one at a time:

```bash
gh extension install foundation50/gh-teacher
gh teacher login
```

The second command opens your browser so you can authorise GitHub. Classroom 50 needs a few extra permissions (such as permission to administer the organisation) — the login asks for them.

> **⚠️ Important:** If commands later say a repository cannot be found, Codespaces may be using a temporary token that can only see this repository. Run the command again with the temporary token removed, like this: `env -u GITHUB_TOKEN gh teacher assignment list <org> <classroom>` (use `GH_TOKEN` instead if your shell sets that name).

### 3.2 Register the assignment

Replace the three placeholders with your organisation, classroom short name, and a short assignment name (lowercase letters, numbers and hyphens only, starting with a letter or number):

```bash
gh teacher assignment add <org> <classroom> <assignment-slug> \
  --name "Week 1: Getting Started with Python" \
  --template h-arnold/python-exercises-sequence \
  --mode individual
```

For example, `--template h-arnold/python-exercises-sequence` selects the Sequence template you picked in Step 2. Check the assignment was saved:

```bash
gh teacher assignment list <org> <classroom> --json
```

> **ℹ️ Note:** Copy the exact organisation, classroom and slug values you use — your students and the next step need them.

Registering the assignment does **not** upload any grading. That is the next step.

### 3.3 Build and publish the grading bundle

Our exercises are marked by a teacher-side bundle: a hidden copy of the tests that Classroom 50 runs on each student's submitted work. Without this bundle, students still get feedback from the notebook self-checker, but no Classroom 50 score is recorded for our tests.

In short:

1. List the exercises to grade in a small JSON file.
2. Build the bundle with `scripts/build_classroom50_bundle.py`.
3. Check it locally against the solution notebooks.
4. Copy the bundle into your organisation's `classroom50` repository at `<classroom>/autograders/<assignment-slug>/`, then commit and push it.
5. Confirm the published archive appears.

That is a few commands with real file paths, so it is covered step by step — with the exact commands — in [Creating Custom Exercise Sets](creating-exercise-sets.md) steps 5.3–5.5. If you use OpenCode, its `classroom50-deploy` skill performs this same staged workflow and checks each stage.

### 3.4 Tell your students

Tell students your organisation name, classroom short name and assignment slug. They accept the assignment in Classroom 50, which gives each of them their own copy of the template repository, and then open that copy in Codespaces as before.

> **📌 What you need:** Give students your school's own student instructions for accepting an assignment. The rest of the lesson workflow is covered in [In the Classroom](in-the-classroom.md).

---

## Ready to teach?

Your assignment is registered, its grading bundle is published, and students have accepted it. The next guide covers everything that happens in the classroom — from opening exercises to submitting work:

> **[In the Classroom — Running Exercises with Students](in-the-classroom.md)**

That guide covers:

- Choosing and opening exercises
- Selecting the Python kernel (a common stumbling block)
- Running code and using the self-checker
- Saving, submitting, and collecting scores
- What you'll see as a teacher

---

## What next?

| If you want to... | Read this |
| --- | --- |
| Build custom exercise sets with the `repoman` CLI | [Creating Custom Exercise Sets](creating-exercise-sets.md) — full walkthrough including Codespaces, authentication, the repoman tool, and publishing a Classroom 50 grading bundle |
| Guide students through exercises | [In the Classroom](in-the-classroom.md) — student workflow: opening notebooks, running code, self-checker, submitting |
| Understand the tools in more depth | [Understanding the Tools](understanding-the-tools.md) |
| Run lessons smoothly | [Classroom Practices](classroom-practices.md) — start-of-lesson routines, self-checker, git habits, troubleshooting |
| Understand the pedagogy | [Pedagogy](pedagogy.md) — why the Modify-Debug-Make framework works |
| Create brand-new exercises | [Creating and Editing Exercises](creating-and-editing-exercises.md) — with the AI assistant or by hand |
