# Problem 2.4 - Social Network Follow Suggestions

## Problem Statement

Generate follow suggestions for a social network user by examining
the accounts followed by people they already follow.

The application must:
- Use a dictionary of sets for follow relationships.
- Identify potential accounts to follow.
- Exclude accounts already followed by the user.
- Exclude the user themselves.
- Rank suggestions by the number of followees following each account.

## Concepts Used

- Dictionaries
- Sets
- Set operations
- update()
- discard()
- difference_update()
- Dictionary get()
- sum()
- sorted lists
- Lambda functions
- Tuple collections

## Project Structure

src/follow_suggestions/
- __init__.py
- suggestions.py

## Setup

```powershell
uv pip install -r requirements-dev.txt
uv pip install -e .