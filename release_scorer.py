def scorer(actual, forecast, personality):
	if "bullish_beat" == personality:
		if actual > forecast:
			return 1
		if actual < forecast:
			return -1
		if actual == forecast:
			return 0
	if "bullish_miss" == personality:
		if actual > forecast:
			return -1
		if actual < forecast:
			return 1
		if actual == forecast:
			return 0


def main():
	# bullish_beat means releases that are bullish for the dollar with a stronger actual
	# bullish_miss means releases that are bullish for the dollar with a weaker actual
	releases = [("CPI YoY", 0.5, 0.3, "bullish_beat", 3),
				("NFP", 150, 180, "bullish_beat", 3),
				("Retail Sales", 0.4, 0.4, "bullish_beat", 3),
				("Unemployment Rate", 4.0, 4.1, "bullish_miss", 3),
				("PCE YoY", 3.0, 3.3, "bullish_beat", 2),
				("PPI YoY", 6.3, 5.3, "bullish_beat", 1)]

	weighted_score = 0
	maximum_rating = 0

	for release, actual, forecast, personality, rating in releases:
		releaser = scorer(actual, forecast, personality)
		weighted_multiplier = releaser * rating
		weighted_score += weighted_multiplier
		maximum_rating += rating
		if releaser == 1:
			print(f"{release} --> {weighted_multiplier} Bullish")
		if releaser == -1:
			print(f"{release} --> {weighted_multiplier} Bearish")
		if releaser == 0:
			print(f"{release} --> {weighted_multiplier} Neutral")

	bias_percentage = round((weighted_score / maximum_rating) * 100, 1)
	print(f"{bias_percentage}%")

	if bias_percentage >= 60:
		label = "Very Bullish"
	if 20 <= bias_percentage < 60:
		label = "Bullish"
	if 20 > bias_percentage > -20:
		label = "Neutral"
	if -60 < bias_percentage <= -20:
		label = "Bearish"
	if bias_percentage <= -60:
		label = "Very Bearish"

	print(f"Overall bias: {label}")


if __name__ == "__main__":
	main()
