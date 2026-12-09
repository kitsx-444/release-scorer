import os
import csv


def object_creator(x):
	if x == "":
		return None
	if "%" in x[-1] or "K" in x[-1]:
		converted = x[:-1]
		convert = float(converted)

		return convert
	return float(x)


file_exists = os.path.exists('releases.csv')


def load_releases():
	with open("releases.csv", "r") as file:
		reader = csv.reader(file)

		next(reader)  # Removes the header

		releases = []

		for release in reader:
			converted_actual = object_creator(release[1])
			converted_forecast = object_creator(release[2])

			if converted_actual is None:
				print(f"{release[0]}: pending")
				continue
			else:
				created_tuples = (release[0], converted_actual, converted_forecast, release[3], int(release[4]))
				releases.append(created_tuples)

		return releases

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
	"""
	1. bullish_beat means releases that are bullish for the dollar with a stronger actual
	2. bullish_miss means releases that are bullish for the dollar with a weaker actual
	"""
	releases = load_releases()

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
