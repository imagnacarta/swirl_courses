# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

This is **content**, not an application. It is a collection of interactive courses for the [swirl](http://swirlstats.com) R package, which teaches R and statistics from inside the R console. There is no source code to build, no package to compile, and no test suite in the conventional sense. Each top-level directory is one course; each subdirectory of a course is one lesson; the "code" is YAML-based lesson scripts plus R helper files that swirl sources at runtime.

Most courses follow the Johns Hopkins Data Science Specialization (Coursera) curriculum. `Writing_swirl_Courses/` is the authoritative, self-documenting reference for how courses are built — read its lessons (especially `Lesson_Files`, `Supporting_Files`, `Custom_Tests`, `Using_omnitest`, `An_omnitest_Gotcha`) when authoring or editing content.

## Repository layout

- Each top-level folder is a course: `R_Programming`, `R_Programming_Alt`, `Data_Analysis`, `Regression_Models`, `Getting_and_Cleaning_Data`, `Statistical_Inference`, `Exploratory_Data_Analysis`, `Mathematical_Biostatistics_Boot_Camp`, `Open_Intro`, `Writing_swirl_Courses`, `ErrFind`.
- Within a course, each lesson lives in its own subdirectory.
- Each course directory contains a `MANIFEST` file: a plain-text list of lesson directory names, **one per line, in the order lessons should be presented**. Adding or renaming a lesson means updating `MANIFEST` to match; swirl uses it to order and discover lessons.

## Lesson file formats (two coexist)

Lessons are written in YAML. There are two filename conventions in this repo for the same format:

- **`lesson.yaml`** — the current convention (e.g. all of `R_Programming/`, `Writing_swirl_Courses/`).
- **`lesson`** — a legacy filename with identical YAML content (e.g. `Statistical_Inference/`, `Exploratory_Data_Analysis/`, `ErrFind/`, which place the YAML in a file literally named `lesson`). When editing these older courses, do not rename the file unless the whole course is being migrated.

Either way the YAML is an unnamed list of named lists. Each list item starts with `- ` and its keys are aligned two spaces in. **YAML alignment and indentation are load-bearing** — swirl's parser is strict, so preserve the exact two-space key alignment shown in existing files.

### The meta block

Every lesson's YAML begins with a `Class: meta` item:

```yaml
- Class: meta
  Course: R Programming
  Lesson: Basic Building Blocks
  Author: Nick Carchedi
  Type: Coursera        # or Standard
  Organization: JHU Biostat
  Version: 2.2.0
```

### Question/content item classes

Every non-meta item has a `Class` that tells swirl how to process it. Frequencies in this repo, most to least common: `text` (display only, no response), `cmd_question` (user types an R command), `mult_question` (multiple choice), `figure` (sources an R file to draw a plot/image), `script` (user edits a script and calls `submit()`), `video`, `exact_question`, `range_question`, `text_question`, `text_order_question`, `text_many_question`. See `Writing_swirl_Courses/Other_Question_Types/other_questions.txt` for a one-line description of each.

A question item typically carries `Output` (the prompt), `CorrectAnswer`, `AnswerTests`, and `Hint`. Multiple-choice adds `AnswerChoices` (semicolon-separated).

### AnswerTests

`AnswerTests` names the function(s) swirl uses to grade a response. By far the most common is `omnitest(correctExpr=...)` / `omnitest(correctVal=...)`. Others seen across the repo include `any_of_exprs`, `expr_creates_var`, `word`, `match_call`, `equiv_val`, `creates_lm_model`, `calculates_same_value`, `notify`, `exact`, `range`, `script_vals_identical`. Tests are combined with `&&`/`||`. Read `Writing_swirl_Courses/Using_omnitest/` and `An_omnitest_Gotcha/` before relying on `omnitest`.

## Per-lesson supporting files (all optional)

Alongside the YAML, a lesson directory may contain R files that swirl sources at runtime:

- **`initLesson.R`** — executed once when the lesson starts; variables it creates land in the user's workspace and persist through the lesson.
- **`customTests.R`** — defines custom `AnswerTests` functions referenced by the YAML. Custom tests run in a subenvironment of the swirl package; use the test API (`getExpr()`, `getVal()`, `stageVariable()`, `store()`/`retrieve()`, etc.) sourced from `Writing_swirl_Courses/R/testAPI.R`. Setting `AUTO_DETECT_NEWVAR <- FALSE` here disables swirl's double-evaluation of commands.
- **`dependson.txt`** — lists R packages the lesson requires (one per line, e.g. `ggplot2`); swirl ensures they are installed.
- **Figure/plot scripts** (e.g. `goodPlot1.R`, `cltDice.R`) — sourced by `figure` items to render plots.

`Writing_swirl_Courses/R/` holds shared author tooling (`testAPI.R`, `utilities.R`, `yamlWriter.R`) that lessons source via `find.package("swirl")`.

## How to run / verify a course (this is the "test")

There is no CI or local test runner. Validation means installing the course into swirl and stepping through it interactively in R:

```r
install.packages("swirl")          # if needed
library(swirl)

# Install one course directly from this GitHub repo:
install_from_swirl("Course Name Here")   # course names are CASE SENSITIVE

# ...or install from a local clone / downloaded zip:
install_course_zip("path/to/swirl_courses-master.zip", multi=TRUE,
                   which_course="Course Name Here")

swirl()                             # then pick the course and lesson to walk through
uninstall_course("Course Name Here")
```

To check a single lesson you edited, install its course and select that lesson when swirl prompts. Course names passed to swirl are case-sensitive and use spaces (e.g. `"R Programming"`), even though the directory uses underscores (`R_Programming`).

## Conventions and gotchas

- **`R_Programming_Alt` mirrors `R_Programming`** for in-class use. The only intended differences: its meta `Type` is `Standard` (not `Coursera`), and each lesson ends with an extra `mult_question` using `AnswerTests: notify()` that lets students email an instructor instead of submitting Coursera credentials. Keep the two in sync when changing shared content.
- When adding a lesson, create the directory, add its YAML (`lesson.yaml` for current-style courses), and add the directory name to that course's `MANIFEST` in the desired order.
- Bump the `Version` in the meta block when making substantive changes to a lesson.
- `.gitignore` excludes RStudio/R artifacts (`.Rproj.user`, `.RData`, `.Rhistory`, `swirl_courses.Rproj`, `*.html`); don't commit these.
- Prefer the self-documenting examples in `Writing_swirl_Courses/` over guessing at YAML structure — the lessons there are written to be read as documentation.
