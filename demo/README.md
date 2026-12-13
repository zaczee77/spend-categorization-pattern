# Demo: spend categorization

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every transaction, amount, and merchant in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 categorization_demo.py

## What it does

1. It receives 10 invented transactions, each with an identifier, a description, and an amount.
2. Intake rejects a duplicate item, an invalid amount, a missing description, and a missing identifier, which leaves 6 accepted transactions.
3. Each accepted transaction is matched against a keyword set of five categories, which are groceries, travel, health, entertainment, and dining.
4. One accepted transaction matches no keyword set, so it is marked uncategorized and listed for review.
5. It prints the counts for the set, the full list of rejection reasons, the category for each accepted transaction, and the review list.

## Expected result

Six transactions are accepted and categorized. Five receive a named category and one is marked uncategorized for review. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not a real card product. It holds no real spending record, no real amount, and no claim about matching accuracy.
