# Spend categorization pattern

A pattern note and a small runnable reference demo for placing spending records into named categories with plain intake checks before any total is trusted. The pattern connects to Vane, a fintech card recommendation concept in development by Nirmeet Rao. This repository shows one small mechanism that supports that kind of product, which is categorization with a review path for records that match nothing.

## The problem

A spending summary is only as honest as the categories beneath it. If a record can enter twice, carry no description, or carry an amount that cannot be real, the totals that follow will look precise while resting on broken input. If a record that matches no category is forced into one anyway, the summary hides its own uncertainty.

The fix is to check each record at intake, match it against a small named set of categories, and send anything unmatched to review instead of guessing. A category should be a consequence of the record, not a hope about it.

## What the pattern requires

1. Every record carries an identifier, a description, and a positive amount.
2. Intake rejects a record with no identifier as a missing identifier, a repeated identifier as a duplicate item, a record with no description as a missing description, and an amount that is not positive as an invalid amount.
3. Matching uses one named keyword set per category, held in one place.
4. A record that matches no keyword set is marked uncategorized and listed for review, never forced into a category.
5. Only accepted records are categorized, and the review list is printed alongside the results.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented transactions into the check. Six transactions are accepted and categorized, four are rejected for four named reasons, and one accepted transaction matches nothing and is marked for review. All of its built in checks pass.

The docs folder holds the pattern note: why intake checks come before totals, why unmatched records belong in review, and what the demo does and does not model.

## What this is not

This demo is not a real card product and it holds no real spending. It works on invented transactions in memory only, reads no file from disk, and claims no accuracy for its matching. A real product would add the steps this demo does not model, such as learning from corrections, handling refunds, and working with live account data. None of those are modeled here.

## Links

1. Vane card recommendation: https://github.com/zaczee77/vane-card-recommendation
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
