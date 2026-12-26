from collections import Counter
import re

try:

	with open("auth.log", "r") as file:
		log = file.read()

	ip_failed = []

	for line in log.splitlines():
		if "Failed login" in line:
			match = re.search(r"\d+\.\d+\.\d+\.\d+", line)
			if match:
				ip_failed.append(match.group())
	ip_count = Counter(ip_failed)
	print(ip_count)

except FileNotFoundError:
    print("Error: auth.log not found.")


