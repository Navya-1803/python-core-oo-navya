
"""Generate social network follow suggestions."""

def suggest_accounts(
    follows: dict[str, set[str]],
    user: str,
) -> list[tuple[str, int]]:
    """Suggest accounts ranked by mutual followee count."""

    user_followees = follows.get(user, set())

    candidate_accounts: set[str] = set()

    for followee in user_followees:
        candidate_accounts.update(follows.get(followee, set()))

    candidate_accounts.discard(user)
    candidate_accounts.difference_update(user_followees)

    suggestions: list[tuple[str, int]] = []

    for account in candidate_accounts:
        count = sum(
            account in follows.get(followee, set())
            for followee in user_followees
        )

        suggestions.append((account, count))

    suggestions.sort(key=lambda item: (-item[1], item[0]))

    return suggestions


def main() -> None:
    """Run the social network follow suggestion example."""

    follows: dict[str, set[str]] = {
        "asha": {"ravi", "meena", "kiran"},
        "ravi": {"meena", "john"},
        "meena": {"john", "kiran", "priya"},
        "kiran": {"asha"},
    }

    user = "asha"

    suggestions = suggest_accounts(follows, user)

    print("suggestions =", suggestions)


if __name__ == "__main__":
    main()
