# Creating Custom Exercise Sets

This guide walks you through the complete workflow for creating your own exercise sets: from understanding the tools, to bundling exercises with the `repoman` CLI, to distributing them via Classroom 50. Follow the steps in order — each one builds on the last.

> **🔀 Just want to use existing exercises?** See the simpler [Getting Started](getting-started.md) guide — a few short terminal commands only.

- [Creating Custom Exercise Sets](#creating-custom-exercise-sets)
  - [The big picture](#the-big-picture)
  - [Step 1: Understand the tools](#step-1-understand-the-tools)
  - [Step 2: Open this repository in GitHub Codespaces](#step-2-open-this-repository-in-github-codespaces)
  - [Step 3: Authenticate with GitHub](#step-3-authenticate-with-github)
  - [Step 4: Create a template repository](#step-4-create-a-template-repository)
    - [Before moving on](#before-moving-on)
  - [Step 5: Create a Classroom 50 assignment](#step-5-create-a-classroom-50-assignment)
    - [5.1 Install the teacher CLI and sign in](#51-install-the-teacher-cli-and-sign-in)
    - [5.2 Register the assignment](#52-register-the-assignment)
    - [5.3 Build the grading bundle](#53-build-the-grading-bundle)
    - [5.4 Publish the bundle](#54-publish-the-bundle)
    - [5.5 Share it with your students](#55-share-it-with-your-students)
  - [Step 6: Students complete the exercises](#step-6-students-complete-the-exercises)
    - [6.1 Open in Codespaces](#61-open-in-codespaces)
    - [6.2 Work through the exercises](#62-work-through-the-exercises)
    - [6.3 Check progress with the self-checker](#63-check-progress-with-the-self-checker)
    - [6.4 Save and submit work](#64-save-and-submit-work)
    - [6.5 What you'll see as a teacher](#65-what-youll-see-as-a-teacher)
  - [Step 7: Create or tweak exercises](#step-7-create-or-tweak-exercises)
  - [What next?](#what-next)

---

## The big picture

Here's what you'll end up with by the end of this tutorial:

```text
Your source repo ──► Template repo ──► Classroom assignment ──► Student copies
(PythonExercise      (packaged set      (you create this,     (each student
 GeneratorAnd         of exercises)      students accept)      gets their own)
 Distributor)
```

You only need a browser and a GitHub account. No local installation, no IT department (usually).

> **ℹ️ Note:** Some schools block GitHub and WebSocket connections, which are required for GitHub Codespaces. If that's the case at your school, speak to your IT team — you can share this document with them that explains exactly what needs unblocking and why it's safe: [IT Network Requirements](it-network-requirements.md).

---

## Step 1: Understand the tools

Before you start, read the overview of the key concepts:

> **[Understanding the Tools](understanding-the-tools.md)** — a plain-English guide to GitHub, Classroom 50, Codespaces, version control, and Jupyter notebooks.

It takes about 10 minutes and explains how all the pieces fit together. You can come back to it later as a reference.

**When you're done, return here and move to Step 2.**

--

## Step 2: Open this repository in GitHub Codespaces

1. Open [this page, which is the root of the repository](https://github.com/h-arnold/PythonExerciseGeneratorAndDistributor) in your browser.

2. Click the green **Code** button, select the **Codespaces** tab, then click **Create codespace on main**.

![A screenshot of the 'Create new Codespace' button.](../images/open-in-codespaces.png)

1. Wait a few minutes for the Codespace to build. Once it's built, you should have a working VSCode instance in the browser.

> **💡 Tip:** Sign up for a GitHub Education account (free) for extra Codespaces hours — check what your plan includes.
> [Sign up here](https://github.com/education)

---

## Step 3: Authenticate with GitHub

To create template repositories, the command-line tool needs permission to access your GitHub account. You need to do this once per session.

1. Open the **Terminal** in VS Code (`Ctrl + `` ` or **Terminal > New Terminal** from the menu).
2. Run these two commands, one at a time:

   ```bash
   unset GITHUB_TOKEN
   gh auth login
   ```

3. Follow the on-screen prompts (choose **Login with a browser** if asked, then enter the code shown in the terminal on the GitHub website).

> **🤔 Why two commands?** Codespaces starts with a temporary token that only has permission for this repository. The first command clears it. The second lets you sign in with your full GitHub account so the tool can create repositories on your behalf.

---

## Step 4: Create a template repository

Now you'll bundle some exercises into a template repository — a ready-to-use package that Classroom 50 can distribute to students.

Run this in the **Terminal**:

```bash
repoman create --construct sequence --repo-name my-first-exercises
```

This takes all the exercises from the `sequence` topic and creates a new public template repository called `my-first-exercises` on your GitHub account.

**What if I want different exercises?**

```bash
# Only modify exercises
repoman create --construct sequence --type modify --repo-name sequence-modify

# Specific exercises by key
repoman create \
  --exercise-keys ex002_sequence_modify_basics ex003_sequence_modify_variables \
  --repo-name getting-started

# Exercises from multiple topics
repoman create \
  --construct sequence selection \
  --type modify \
  --repo-name week1-python \
  --name "Week 1: Sequence and Selection"
```

### Before moving on

Check the repository exists on GitHub:

1. Go to [github.com](https://github.com) and log in.
2. You should see `my-first-exercises` (or whatever you named it) in your repositories list.
3. Click into it — you should see the notebooks and test files inside.

> **🛠️ Trouble?** See the full guide at [How to Use the Template Repo CLI](how-to-use-the-template-repo-cli.md), or run `repoman create --help`.

---

## Step 5: Create a Classroom 50 assignment

Classroom 50 is the free, open-source successor to GitHub Classroom. You
register the assignment with its teacher CLI, then publish a small
teacher-side grading bundle. Students accept the assignment in Classroom 50,
which gives each of them their own copy of your template repository.

You need your organisation name and classroom short name. If your school has
not set up a Classroom 50 organisation and classroom yet, an organisation
owner does that once — see Classroom 50's
[CLI Teacher Guide](https://github.com/foundation50/classroom50/wiki/CLI-Teacher-Guide)
steps 1–4.

### 5.1 Install the teacher CLI and sign in

In the Codespace terminal, run:

```bash
gh extension install foundation50/gh-teacher
gh teacher login
```

The login opens your browser so you can authorise GitHub, including the
extra organisation permissions Classroom 50 needs.

> **⚠️ Important:** Codespaces starts with a temporary token that can only
> see this repository. If a command says your organisation's repository
> cannot be found, run it again with that token removed, for example
> `env -u GITHUB_TOKEN gh teacher assignment list <org> <classroom>`
> (use `GH_TOKEN` instead if your shell sets that name).

### 5.2 Register the assignment

Register your template repository from Step 4 as an assignment. Replace
`<org>`, `<classroom>` and `<assignment-slug>` with your values, and
`<your-account>` with the account or organisation that owns the template:

```bash
gh teacher assignment add <org> <classroom> <assignment-slug> \
  --name "Week 1: Getting Started with Python" \
  --template <your-account>/my-first-exercises \
  --mode individual
```

Check what was saved:

```bash
gh teacher assignment list <org> <classroom> --json
```

You should see your assignment name, your template, individual mode, and no
separate list of tests — our bundle below supplies the grading.

> **ℹ️ Note:** Registering the assignment does **not** upload any grading.
> The bundle is published separately in the next two steps.

### 5.3 Build the grading bundle

First, decide exactly which exercises this assignment grades. It does not
have to be every exercise in the template. Write them to a JSON file —
here, the first two Sequence exercises:

```bash
mkdir -p "$HOME/classroom50-work"
cat > "$HOME/classroom50-work/exercise-set.json" <<'JSON'
[
  {"construct": "sequence", "exercise_key": "ex002_sequence_modify_basics"},
  {"construct": "sequence", "exercise_key": "ex003_sequence_modify_variables"}
]
JSON
```

Then build the teacher-side bundle from this repository's root:

```bash
uv run python scripts/build_classroom50_bundle.py \
  --source-root . \
  --exercise-set "$HOME/classroom50-work/exercise-set.json" \
  --runtime-source exercise_runtime_support \
  --output "$HOME/classroom50-work/bundle"
```

Check the bundle locally against the solution notebooks. This confirms a
full pass before anything is published:

```bash
uv run python "$HOME/classroom50-work/bundle/autograder.py" \
  --student-root . \
  --result "$HOME/classroom50-work/solution-result.json" \
  --variant solution
uv run python -m json.tool "$HOME/classroom50-work/solution-result.json"
```

You should see `"score"` equal to `"max-score"`, both greater than zero.

> **⚠️ Important:** For a local check, always pass `--student-root` and `--result`
> together as shown above (plus `--variant solution` to check solutions).
> Running the bundle's `autograder.py` with no arguments is the Classroom 50
> mode: it grades student work and installs its own test tools. Do not use
> that form for a local check.
>
> Local checking can leave cache files inside the bundle folder. Re-run the
> build command above immediately before publishing — the builder deletes
> and recreates its output folder. The bundle must contain no notebooks,
> solutions or cache files.

### 5.4 Publish the bundle

Copy the rebuilt bundle into your organisation's `classroom50` repository,
in the folder for this assignment, then commit and push only that folder:

```bash
gh repo clone <org>/classroom50 "$HOME/classroom50-work/classroom50"
mkdir -p "$HOME/classroom50-work/classroom50/<classroom>/autograders/<assignment-slug>"
cp -a "$HOME/classroom50-work/bundle/." \
  "$HOME/classroom50-work/classroom50/<classroom>/autograders/<assignment-slug>/"
cd "$HOME/classroom50-work/classroom50"
git add <classroom>/autograders/<assignment-slug>
git diff --cached --stat
git commit -m "[Classroom 50] autograder: add <assignment-slug> bundle"
git push origin "$(git branch --show-current)"
cd -
```

Review the staged file list before committing: it should contain only files
under `<classroom>/autograders/<assignment-slug>/`. After pushing, confirm
the **Publish Pages** run for the commit you just pushed succeeded and that the
published archive for your assignment downloads.

> **💡 Tip:** If you use OpenCode to help, its `classroom50-deploy` skill
> runs this same staged workflow for you and checks every stage before
> moving on. Tell it your organisation, classroom, assignment slug, template
> and exercise list.

### 5.5 Share it with your students

Tell students your organisation name, classroom short name and assignment
slug, and give them your school's student instructions for accepting an
assignment. Each student who accepts gets their own copy of the template
repository:

```text
<org>/<classroom>-<assignment-slug>-<student1>
<org>/<classroom>-<assignment-slug>-<student2>
...
```

**That's it — your first assignment is live.**

---

## Step 6: Students complete the exercises

Now that students have accepted the assignment in Classroom 50 and have their own copies, here's what their workflow looks like.

### 6.1 Open in Codespaces

Each student's assignment repository has a green **Code** button. They click it, select **Codespaces**, then **Create Codespace**.

> 💡**Tell students to start their Codespace at the beginning of the lesson**, not when you say "open your work." By the time you're ready to teach, their environment will be ready.

### 6.2 Work through the exercises

The exercises are Jupyter notebooks — each cell is one small task:

1. **Read the instruction** (the text above the code cell).
2. **Run the code cell** (`Shift+Enter` or click the play button).
3. **Edit the code** as instructed.
4. **Run it again** to check the output.
5. **Move to the next cell.**

Students can run cells as many times as they like. Nothing breaks.

### 6.3 Check progress with the self-checker

At the bottom of each notebook is a **self-checker cell**. Running it shows a table:

```text
┌────────────────────────────────────────────┐
│  Test                 Result   Feedback    │
├────────────────────────────────────────────┤
│  Exercise 1: greeting  ✅ Pass  Well done! │
│  Exercise 2: message   ❌ Fail  Expected   │
│                        output to contain   │
│                        "Hello", got "Hi"   │
```

Students get immediate, specific feedback on each exercise without waiting for you to mark their work.

> **👩‍🏫 Encourage students to run the self-checker after every exercise**, not just at the end. They catch mistakes sooner.

### 6.4 Save and submit work

At the end of each lesson (or after finishing an exercise), students should:

1. Click the **Source Control** icon in the left sidebar (branch icon).
2. Type a short message (e.g., "Finished exercises 1 and 2").
3. Click **Commit** (✓), then **Sync Changes** to push to GitHub.

This backs up their work. Classroom 50 grades the work with the bundle from Step 5 and records the result on the submission.

### 6.5 What you'll see as a teacher

- **After each submission**: Classroom 50 runs the grading bundle and publishes a result with the student's score and one row per test case.
- **Collect the scores**: run Classroom 50's score collection for this assignment — `gh workflow run collect-scores.yaml --repo <org>/classroom50 -f classroom=<classroom> -f assignment=<assignment-slug>` — and the scores appear in `scores.json` in the organisation's `classroom50` repository.
- **Without a bundle**: students still get feedback from the self-checker, but no Classroom 50 score is recorded for our tests. You can ask students to run it and show you, or check their notebooks directly.

> **📖 Detailed classroom tips:** See [Classroom Practices](classroom-practices.md) for start-of-lesson routines, troubleshooting common issues, and building good git habits.

---

## Step 7: Create or tweak exercises

Now that you know the distribution workflow, you can start creating your own exercises or adjusting the ones already in the repository.

> **[Creating and Editing Exercises](creating-and-editing-exercises.md)** — learn how to use the AI exercise generation assistant, edit existing notebooks by hand, verify your changes, and commit/push safely.

Key points from that guide:

- **Branch first** — create a branch before editing, so you can always revert.
- **Use the Exercise Generation agent** — describe what you want to the Exercise Generation agent in OpenCode, and it creates the notebook structure for you.
- **Always verify** — run the solution tests to check your changes work.
- **Commit and push** — save your work to GitHub with a clear message.

---

## What next?

| If you want to... | Read this |
| --- | --- |
| Use pre-built template repos (few terminal commands) | [Getting Started](getting-started.md) — quick path from template repo to Classroom 50 assignment |
| Guide students through exercises | [In the Classroom](in-the-classroom.md) — student workflow: opening notebooks, running code, self-checker, submitting |
| Run lessons smoothly | [Classroom Practices](classroom-practices.md) — start-of-lesson routines, self-checker, git habits, troubleshooting |
| Understand the pedagogy | [Pedagogy](pedagogy.md) — why the Modify-Debug-Make framework works |
| Create or edit individual exercises | [Creating and Editing Exercises](creating-and-editing-exercises.md) — with the AI assistant or by hand |
| Create exercises in detail | [Generating Exercises with OpenCode](exercise-generation.md) — full reference for the AI assistant |
| Explore all CLI options | [Template Repo CLI reference](../developers/template_repo_cli.md) — every flag and option |
