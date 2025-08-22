class Difference:
    def __init__(self, a):
        self.__elements = a
    def computeDifference(self):
        differencelist = []
        for i in range(len(a)-1):
            for j in a:
                differencelist.append(abs(a[i]-j))
    def maximumDifference(self):
        maxdifference = max(differencelist)
        return maxdiffernece
	# Add your code here

# End of Difference class

_ = input()
a = [int(e) for e in input().split(' ')]

d = Difference(a)
d.computeDifference()

print(d.maximumDifference)
