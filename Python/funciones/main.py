import greetings

message = greetings.hello("Alan")

print(message)

messages = greetings.hellos("Alan","Juan", "Luis")


for message in messages.values():
    print(message)