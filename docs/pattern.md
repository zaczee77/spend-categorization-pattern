# Pattern note: categorize only what passes intake

## Why intake checks come before totals

Totals inherit every flaw in the records beneath them. A duplicate record counts the same spending twice. A record with no description gives the matcher nothing to work with. An amount that is zero or negative cannot describe a purchase in this simple model. Rejecting those records at intake, each with a named reason, keeps the accepted set clean enough for its totals to mean something.

Naming each rejection matters. A count of rejected records alone does not tell a reviewer what to fix. A named reason points at the exact field that failed, so the source of the record can be corrected instead of guessed at.

## Why unmatched records belong in review

Keyword matching will always miss real descriptions. A matcher that forces every record into its nearest category turns that miss into a quiet error inside a total. A matcher that marks the record uncategorized and lists it for review turns the same miss into visible work. The second behavior is slower and more honest, and it shows exactly where the keyword set needs to grow.

## Why the keyword set lives in one place

When matching rules are scattered, two parts of a system can place the same record in different categories and neither part is clearly wrong. Holding one keyword set in one place gives the whole system a single definition of each category, and changing a category becomes one deliberate edit that can be reviewed.

## What the demo models

1. A keyword set of five invented categories, each with two words.
2. Intake checks for identifier, duplicate, description, and amount.
3. One category per accepted record, chosen by the first matching keyword set.
4. A review list holding every accepted record that matched nothing.

## What the demo does not model

1. Learning. The demo never updates its keyword set. A real product could learn from reviewer corrections.
2. Refunds and reversals. The demo treats every accepted record as a purchase.
3. Live data. The demo reads no account, file, or feed.
4. Accuracy claims. The demo prints counts for its sample only and claims nothing about real spending.

## Grounding

The pattern connects to Vane, a fintech card recommendation concept in development by Nirmeet Rao. No metrics, users, or outcomes are claimed for Vane here. The transactions, amounts, merchants, and categories in the demo are invented for illustration.
