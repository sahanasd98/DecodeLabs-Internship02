# Simple Recommendation System

This repository contains a small interactive recommendation system that suggests items based on user preferences.

## How it works

- The user enters interests or topics.
- The system matches those preferences against item tags and categories.
- It ranks items using direct keyword matches and string similarity.
- It displays the top recommendations.

## Run

```bash
python simple_recommendation.py
```

Then type your interests after the prompt. For example, enter `cooking, food, healthy` and press Enter.

> Do not type interests directly into the Windows command prompt unless you are starting the script with `python simple_recommendation.py`.
>
> Example of correct interactive use: run `python simple_recommendation.py`, wait for the prompt, then type your interests.
>
You can also provide preferences directly on the command line:

```bash
python simple_recommendation.py cooking, food, healthy
```

## Example input

- `music, creative, relaxing`
- `travel, adventure`
- `cooking, food, healthy`
