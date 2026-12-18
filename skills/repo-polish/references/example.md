# Example: before and after

A generic public repo for a small command-line tool that renames photos by the date they were taken.

## Before

Description: `A powerful CLI built with modern technologies for batch photo renaming — fast & seamless`

Topics: `python`, `cli-tool`, `Pillow`

README:

````markdown
# photo-renamer

[![build](https://img.shields.io/badge/build-passing-green)](#)

Welcome to photo-renamer! 🎉 This repository contains a Python tool for renaming photos.

## Table of Contents
- [Features](#features)
- [Installation](#installation)

## Features
- Written in Python 3.12
- Uses Pillow and argparse

## Installation
pip install photo-renamer

## Roadmap
- More formats

## License
MIT
````

## After

Description (68 characters): `A command-line tool that renames photos by the date they were taken.`

Topics: `photos`, `rename`, `cli`, `batch`

README:

````markdown
# Photo Renamer

A command-line tool that renames photos by the date they were taken.

Photo Renamer takes a folder of photos and gives each file a name based on when it was shot. It exists so a large camera dump can be sorted by date without renaming files one by one.

## Features

- Renames every photo in a folder in one run.
- Names files by the date and time the photo was taken.
- Shows the planned names before renaming anything.

## Install

```
pip install photo-renamer
```

## How to use

```
photo-renamer ./holiday --dry-run
photo-renamer ./holiday
```
````

## What changed

- The description is one plain sentence under 80 characters, with no sales words and no dash clause.
- Topics describe the project, not the language or libraries.
- The title is capitalized, and the badges, emoji, table of contents, Roadmap, and License sections are gone.
- Features lists what the tool does for the user, not how it's built.
- Every sentence and bullet ends with a dot.
