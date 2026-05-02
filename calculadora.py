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
		for _ in range(n2-1):
			n = n * n1
		return n

while True:
	a = input("primeiro numero:")
	if a == "sair":
		break
	c = str(input("operação:"))
	b = int(input("segumdo numero:"))
	a = int(a)
	print("o resultado é:", calc(a, b, c))
