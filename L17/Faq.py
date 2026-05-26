from nltk.chat import Chat

conv = [
    ["hi|hello|Hey",["Welcome to out club","Hi there","Aple Swagat Aahe"]],
    ["admission|Admission|admissions",["Starting from 2026","June se start hoga","May ke baad"]],
    ["fees|fess|paisa|money|amount",["Contact to office","Please visit website","Scholarship bhetel Gariba"]]
    ]

chat =  Chat(conv)
print("Welcome to our college")

while True:
    ques = input("Enter sawal : ")
    if ques == "quit":
        print("bye")
        break
    elif chat.respond(ques) is not None:
        ans = chat.respond(ques)
        print(ans)
    else:
        print("Sorry no response")