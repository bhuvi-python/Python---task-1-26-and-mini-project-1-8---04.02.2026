print("========== 1. Create a Tuple ==========")
fruits = ("Apple", "Banana", "Mango", "Orange", "Grapes")
print(fruits)


print("\n========== 2. Tuple Indexing & Length ==========")
print("Third element:", fruits[2])
print("Length:", len(fruits))


print("\n========== 3. First & Last Element ==========")
numbers = (10, 20, 30, 40, 50)
print("First:", numbers[0])
print("Last:", numbers[-1])


print("\n========== 4. Tuple Concatenation ==========")
nums = (1, 2, 3)
names = ("Alice", "Bob")
print(nums + names)


print("\n========== 5. Tuple Slicing ==========")
nums_1_10 = (1,2,3,4,5,6,7,8,9,10)
print(nums_1_10[2:8])


print("\n========== 6. Modify Tuple Indirectly ==========")
t = (1, 2, 3)
lst = list(t)
lst[1] = 20
t = tuple(lst)
print(t)


print("\n========== 7. Delete Tuple ==========")
temp = (10, 20, 30)
del temp
print("Tuple deleted (printing it would cause an error)")


print("\n========== 8. Tuple count() ==========")
t = (1, 2, 2, 3, 2, 4)
print("Count of 2:", t.count(2))


print("\n========== 9. Tuple Built-in Functions ==========")
nums = (5, 10, 15, 20)
print("Max:", max(nums))
print("Min:", min(nums))
print("Sum:", sum(nums))


print("\n========== 10. Tuple vs List ==========")
t = (1, 2, 3)
lst = [1, 2, 3]
lst[0] = 10
print("Tuple (unchanged):", t)
print("List (modified):", lst)


print("\n========== 11. Check Element in Tuple ==========")
t = (10, 20, 30, 40)
num = 20
print("Number exists" if num in t else "Number does not exist")


print("\n========== 12. Tuple Unpacking ==========")
colors = ("Red", "Blue", "Green", "Yellow")
a, b, c, d = colors
print(a, b, c, d)


print("\n========== 13. Iterate Tuple ==========")
names = ("Alice", "Bob", "Charlie")
for name in names:
    print(name.upper())


print("\n========== 14. Favorite Movies ==========")
movies = ["Inception", "Avatar", "Titanic", "Interstellar", "Jaws"]
print(movies)


print("\n========== 15. Access 2nd & 4th Elements ==========")
print("2nd:", movies[1])
print("4th:", movies[3])


print("\n========== 16. append() & insert() ==========")
fruits = ["Apple", "Banana"]
fruits.append("Mango")
fruits.insert(1, "Orange")
fruits.append("Grapes")
print(fruits)


print("\n========== 17. Update List Element ==========")
books = ["Math", "Science", "English"]
books[1] = "Physics"
print(books)


print("\n========== 18. remove() & del ==========")
items = ["Pen", "Pencil", "Eraser"]
items.remove("Pencil")
del items[0]
print(items)


print("\n========== 19. Print Even Numbers ==========")
nums = [1,2,3,4,5,6,7,8]
for n in nums:
    if n % 2 == 0:
        print(n)


print("\n========== 20. Names in Uppercase ==========")
names = ["alice", "bob", "charlie"]
for n in names:
    print(n.upper())


print("\n========== 21. Reverse List ==========")
nums = [1, 2, 3, 4, 5]
print(nums[::-1])


print("\n========== 22. Nested List & Flatten ==========")
students = [["Alice", 85], ["Bob", 90], ["Charlie", 88]]
print("Bob's marks:", students[1][1])

nested = [[1, 2], [3, 4], [5, 6]]
flat = []
for sub in nested:
    for item in sub:
        flat.append(item)
print("Flattened list:", flat)


print("\n========== 23. Sort List ==========")
nums = [5, 2, 9, 1]
nums.sort()
print("Ascending:", nums)
nums.sort(reverse=True)
print("Descending:", nums)


print("\n========== 24. Max & Min ==========")
nums = [10, 5, 20, 3]
print("Max:", max(nums))
print("Min:", min(nums))


print("\n========== 25. Remove Duplicates (No set) ==========")
nums = [1, 2, 2, 3, 4, 4, 5]
unique = []
for n in nums:
    if n not in unique:
        unique.append(n)
print(unique)
