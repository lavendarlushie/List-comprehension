numbers=[8,4,9,0,3,7,5,2]
print("Original List : \n ", numbers)

even= [x for x in numbers if x%2 ==0]
print("Even numbers from list : ",even)

odd= [x for x in numbers if x%2 !=0]
print("Odd numbers from list : ",odd)