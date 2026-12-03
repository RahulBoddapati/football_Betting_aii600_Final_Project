# Arbitrage in the Over/Under 2.5 market

The AII 600 notebook compares its Poisson forecast with Bet365's closing price. At decimal odds of 2.10, an Over bet has positive expected value if the forecast probability of three or more goals exceeds 1/2.10, or 47.62%. The bet still loses if the match ends with two or fewer goals. An arbitrage covers both outcomes and uses their quoted payouts to calculate the profit without a goal forecast.

## Worked example

Suppose two books quote these decimal odds for the same fixture, full-time market, and 2.5-goal line.

| Sportsbook | Over 2.5 | Under 2.5 |
| --- | ---: | ---: |
| A | **2.10** | 1.75 |
| B | 1.78 | **2.05** |

Take the best price for each outcome. Let `S = 1 / over_odds + 1 / under_odds`. If `S < 1`, a total stake of `T` can buy a payout of `T / S` in either outcome. The stake on each side is that payout divided by its decimal odds. At `S = 1` the stakes break even, and at `S > 1` the equal payout is below the total stake.

Here `S ≈ 0.9640`. A 100-unit budget splits into approximately 49.40 units on Over at A and 50.60 units on Under at B. The equal payout before rounding stakes is about 103.73 units, including the stake on the winning side. The resulting profit is about 3.73 units. In practice, both legs must be accepted at the quoted prices, stake limits and rounding must allow the split, and settlement rules must agree.

## How SharpEdge relates

SharpEdge's `back/src/analytics.ts` converts American odds to implied probabilities and groups comparable quotes by event and market, including participant and line for player props. It removes each book's vig to estimate a consensus probability. That grouping approach transfers to this example. Match the fixture, full-time market, line, and settlement terms before comparing prices. Use the raw offered odds to compute the payout because those prices determine what each leg returns.

The AII 600 analysis uses [Bet365's closing totals prices](data/README.md). The paired prices let us calculate Bet365's overround. Estimating how often cross-book arbitrage appeared would require a second data source with contemporaneous odds from multiple books. The table above is hypothetical.

## Run the example

```bash
python arbitrage.py
python -m unittest -v test_arbitrage
```
