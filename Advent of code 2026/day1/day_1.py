def readFile(fileName: str) -> dict[int, int]:
	mappedNumbers: dict[int, int] = {}

	try:
		with open(fileName, "r", encoding="utf-8") as file:
			for line in file:
				try:
					number: int = int(line)
					mappedNumbers[number] = mappedNumbers.get(number, 0) + 1
				except ValueError:
					print("There was an error reading the input, not a number: " + line)
	except FileNotFoundError:
		print("File with name: " + fileName + ", does not exist")
	return mappedNumbers

# ----------------------------- PART 1 -----------------------------
mappedNumbers: dict[int, int] = readFile("input.txt")
valor = list(mappedNumbers.keys())[-1]
print(valor)


most_repeated_element = max(mappedNumbers, key=mappedNumbers.get)
number_of_times = mappedNumbers[most_repeated_element]

print(f"The most repeated element is {most_repeated_element} ({number_of_times} times)")

top_3 = sorted(mappedNumbers.items(), key=lambda item: item[1], reverse=True)[:3]
part_one_solution = 1
for numero, veces in top_3:
	print(f"Number {numero}: {veces} repetitions")
	part_one_solution *= numero

print(part_one_solution)

# ----------------------------- PART 2 -----------------------------
last_3 = sorted(mappedNumbers.items(), key=lambda item: item[1], reverse=False)[:3]
part_two_solution = 1
for numero, veces in last_3:
	print(f"Number {numero}: {veces} repetitions")
	part_two_solution *= numero

print(part_two_solution)
