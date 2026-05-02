def calc(n1, n2, op):
	if op == "+":
		return n1 + n2

	if op == "-":
		return n1 - n2

	if op == "×" or op == "x":
		return n1 * n2

	if op == "÷" or op == "/":
                return n1 / n2

	if op == "¹" or op == "p":
		n = n1
 		for _ in range(n2):
			n = n * n1
		return n
