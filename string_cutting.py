# String cutting

# Cut kth character from string S and append to string t.

# string_cutting(string s, int k) -> string t

# string_cutting(COW, 2) -> OCW
# string_cutting(GOAT, 2) -> OTAG
# string_cutting(GOAT, 3) -> AOTG

def solve(str, k) :
	ls = []
	for ch in str:
		ls.append(ch)
	res = ""
	i = 0
	n = len(str)
	while len(ls) != 0:
		i = (i + k - 1) % len(ls)
		res += ls.pop(i)
	print(res)


solve("GOAT",3)
solve("COW",2)
solve("GOAT",2)
