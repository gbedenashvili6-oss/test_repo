#1
first_name = input("First name: ")
last_name = input("Last name: ")
print(first_name.strip().title(),last_name.strip().title())

#2

text = "My favorite thing is Python"
print(text.replace('thing','language'))
print(text.find('Python'))
print(text[12:])

#3
name=input("what is your name?")
company=input("where do you work?")
print(f'Hello {name}, your workspace is {company}.')


