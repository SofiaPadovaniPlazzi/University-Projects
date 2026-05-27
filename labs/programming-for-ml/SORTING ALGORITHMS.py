#Selection sort

def ssort(list):
	n = len(list)
	for i in range(n - 1):
		cmin = i
		for j in range(i, n):
			if list[j] < list[cmin]:
				cmin = j
		if cmin != i:
			list[cmin], list[i] = list[i], list[cmin]

l1 = [6,4,3,5,1,2]

ssort(l1)
print(l1)

#Insertion sort

def isort(list):
	n = len(list)
	for i in range(1, n):
		for j in range(i, 0, -1):
			if list[j - 1] > list[j]:
				list[j - 1], list[j] = list[j], list[j - 1]
			else:
				break
		
		


l1 = [6,4,3,5,1,2]

isort(l1)
print(l1)
