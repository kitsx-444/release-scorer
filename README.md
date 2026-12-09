# Release Scorer
This program uses US releases that range from inflation to unemployment rates. It compiles these data releases and gives you a score showing whether the latest news leans towards the dollar going up, going down or staying flat. It now reads releases from a CSV file. 

This tool exists to give traders a quick economic read that points to the dollar moving in one way or the other.

## Example Output
* A release with no actual figure yet is shown as "pending" and left out the score.
* Each line shows one release’s score, counted more for the bigger releases. The last two lines show the overall result as a percentage and a label.

```
PPI YoY: pending
CPI YoY --> 3 Bullish
NFP --> 3 Bullish
Retail Sales MoM --> -3 Bearish
Unemployment Rate --> -3 Bearish
PCE YoY --> 0 Neutral
ISM Services PMI --> -2 Bearish
-12.5%
Overall bias: Neutral
```

## Note
The program currently runs on sample data, and its scores are informational only and not financial advice.

## How to run it
Copy the code from `release_scorer_1.py`, paste it into your IDE and run it.

## The CSV file
Column order: `name, actual, forecast, personality, rating`

**Column definitions:**
* `name` = The title of the economic report.
* `actual` = The actual figure of the economic report.
* `forecast` = The forecast/expectation figure of the economic report.
* `personality` = `bullish_beat` means a higher actual is bullish for the dollar, and `bullish_miss` means a lower actual is bullish.
* `rating` = How high the impact of the release is, from 1 to 3.

**How the scoring works:**
Each release scores +1, -1 or 0, multiplied by its rating. The total is divided by the maximum possible and shown as a percentage. Then list the labels: 60% and above is Very Bullish, 20% to 60% Bullish, -20% to 20% Neutral, -60% to -20% Bearish, and -60% or below Very Bearish.

## Note
This file runs on sample data from whatever is in releases.csv. 

This is not financial advice.
