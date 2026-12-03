"""Calculate equal-payout stakes for a matched Over/Under 2.5 market."""

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Arbitrage:
    over_stake: float
    under_stake: float
    payout: float
    profit: float


def calculate_arbitrage(
    over_odds: float, under_odds: float, total_stake: float
) -> Arbitrage | None:
    """Use the best decimal odds for each side of the same match and market."""
    if any(not isfinite(odds) or odds <= 1 for odds in (over_odds, under_odds)):
        raise ValueError("Decimal odds must be finite and greater than 1.")
    if not isfinite(total_stake) or total_stake <= 0:
        raise ValueError("Total stake must be finite and positive.")

    over_implied = 1 / over_odds
    under_implied = 1 / under_odds
    implied_sum = over_implied + under_implied
    if implied_sum >= 1:
        return None

    payout = total_stake / implied_sum
    return Arbitrage(
        over_stake=total_stake * (over_implied / implied_sum),
        under_stake=total_stake * (under_implied / implied_sum),
        payout=payout,
        profit=payout - total_stake,
    )


if __name__ == "__main__":
    # Hypothetical prices for the same Premier League fixture and total.
    book_a = {"over": 2.10, "under": 1.75}
    book_b = {"over": 1.78, "under": 2.05}
    example = calculate_arbitrage(
        max(book_a["over"], book_b["over"]),
        max(book_a["under"], book_b["under"]),
        total_stake=100,
    )
    if example is None:
        print("The prices do not produce an arbitrage.")
    else:
        print(f"Over stake: {example.over_stake:.2f}")
        print(f"Under stake: {example.under_stake:.2f}")
        print(f"Equal payout before stake rounding: {example.payout:.4f}")
        print(f"Profit before stake rounding: {example.profit:.4f}")
