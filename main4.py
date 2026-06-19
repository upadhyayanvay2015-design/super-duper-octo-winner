a=5
print(a)
print(type(a))

b=2.5
print(b)
print(type(b))

c="coding"
print(c)
print(type(c))

d=True
print(d)
print(type(d))

name="Anvay"
age=11
weight=40.5
print("Name:", name)
print("Age:", age)
print("Weight:", weight)
print("Type of Name:", type(name))
print("Type of Age:", type(age))
print("Type of Weight:", type(weight))

print("After type casting:")
age_str=str(age)
print("Age as string:", age_str)
print("Type of age_str:",type(age_str))
weight_int=int(weight)
print("Weight as integer:", weight_int)
print("Type of weight_int:", type(weight_int))

text=str(input("Enter some text: "))
revtext=text[::-1]
text=revtext
print("Reversed text:", text)