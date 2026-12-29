---
name: verify
description: Creates a project-local verification skill and feature map when they are missing, or adds only what is missing, then runs verification once.
argument-hint: "[path]"
---

# Verify

One command. Create the verification skill and feature map when they are missing. When they already exist, add only what is missing. Never overwrite or recreate them.

A verification skill is project-local. It covers launch, a health check, driving the app like a user, capturing evidence, and cleanup. A feature map has one file per user-facing feature: how to reach it, how to drive it, and what proves it works. The map index holds a Mermaid diagram of features, sub-features, and how to reach each one. A docs page or a test file is not that map.

Do not commit, push, or open a pull request unless the owner asks. Do not change product code.

Everything this skill says to the owner goes through `huh`. Find the `huh` skill on disk and follow it. In this repo it is `../../../writing/skills/huh/SKILL.md`. After install, look in other installed skill folders or a writing plugin. Do not repeat `huh` rules here.

Load `references/templates.md`.

## Find

Search existing project skill folders for a verification skill and a feature map. Prefer a skill that already covers launch, health, drive, evidence, and cleanup.

If several verification skills exist, use the one that already has a feature map. If none has a map, use the one for the primary user surface.

## Create

When the verification skill is missing, write it from the repo. Ground every command in this project. Leave no placeholders.

When the feature map is missing, write an index, one file per user-facing feature you can identify from routes, commands, menus, or docs, and the Mermaid diagram in that index.

Put new files in the project's existing skill folder. If none exists, use `.agents/skills/`. Name the skill `verify-` plus the project name.

## Fill gaps

When the skill or map already exists, read them. Add a missing section, a missing feature file, a missing index line, or a missing diagram. If the map changed, update only the diagram parts that changed. If launch steps changed, add the new steps. Do not rewrite a file that already has the content. Do not delete existing files.

## Prove

Run the verification skill once before handing it over: launch, health check, drive one mapped feature, capture evidence, clean up. After cleanup, confirm the evidence still exists. If that run fails, add what the generated skill is missing and try again. Clean up after every failed try.

## Later runs

When the app has changed, add missing features and missing launch steps. Update the diagram when the map changes. Leave other existing files as they are unless a required section is absent.

## Report

Write the owner-facing reply through `huh`. Name what was created, what was added, and the proof from the run.
