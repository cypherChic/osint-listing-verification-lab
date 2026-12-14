# OSINT Listing Verification Lab

An offline evidence-comparison exercise using a fictional telescope inventory card and three staged listings. It evaluates whether the item descriptions are consistent; it does not identify people, authenticate photos, or determine ownership.

## Run

    python verify_listings.py
    python -m unittest -v

The script prints a CSV evidence matrix. See sample-output.csv for the expected results and case-report.md for the analyst's reasoning. No dependencies beyond Python 3.9 or newer.

## Review method

The matrix records the source and compares model, observed device serial, visible condition marks, and packaging. A model match applies to many units. A box sticker can repeat or the box can be swapped. Missing details are marked not_observed. A conflicting device serial or model prompts review; a consistent device serial and model produce a lead that still needs independent verification.

The rules work on supplied observations, including their errors. They do not scrape websites, score people, or authenticate source claims. There are no real names, locations, accounts, or listings in the data.
