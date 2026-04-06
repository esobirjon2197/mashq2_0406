# 6-m
ism = input("Matn kirit: ")

if len(ism) <= 2:
    print(ism)
else:
    print(ism[0] + "X" * len(ism[1:-1]) + ism[-1])


#7-m
t = ('a', 'b', 'c', 'd')
print(t)

res = tuple(enumerate(t))
print(res)


# 8-m
i = ("apple", "banana", "ok")
print(i)


r = tuple(a[::-1] for a in i )
print(r)
