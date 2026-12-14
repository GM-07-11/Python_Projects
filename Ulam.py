ulam,qualifiers,count,lowest,index,finals,temp = [1,2],[],0,0,0,[],0     #Variables
while len(ulam)<30:   #stops loop from running when there are 30 terms in the sequence
    qualifiers = [] # Reset qualifiers after a new term is added to ulam
    finals = []     # Reset finals after a new term is added to ulam
    for i in ulam:     # traverses ulam to test each number in the sequence as a possible addend 
        for j in ulam:
            if (i != j) and ((i + j) > (ulam[len(ulam)-1])): #compares the sum between the first addend to every number in the sequence
                qualifiers.append(i+j) # Adds a possible next value to qualifiers
# The goal of this chunk is to now take every possible solution (stored in qualifiers) and filter through them to only allow the values that appear twice to pass onto finals. This is important because one of the conditions for a number to qualify is it must have only one pair of addends that sum to it, meaning if the same number appears more than twice, it is not unique and hence should be thrown away. A number can appear twice though because addition is commutative, meaning 1+7 is the same thing as 7+1. 
    for num in qualifiers:
        for m in qualifiers:
            if num == m:
                count += 1 
        if count == 2:
            finals.append(num)
        if count >= 2:
            count = 0
# This chunk of code is responsible for determining the lowest of the qualifying integers by comparing each value to the next in the list and assigning a temp variable to the lower of the two. After iterating through the entire list, temp will equal the lowest in the list, which will then get appended to ulam
    temp = finals[0]
    for p in range(len(finals)-1):
        if temp > finals[p]:
            temp = finals[p]
    ulam.append(temp)
    temp = 0
print(ulam)