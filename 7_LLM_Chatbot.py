from ollama import chat

messages = [
    {
        "role": "system",
        "content": "you are a student"
    }
]
print("Marvellous python tutor")
print("Type exit to stop")

while True:
    #Accept user input 
    print("-"*40)
    question =input("\nYou : ").strip()

    #stopchat bot
    if question.lower() == "exit":
        print("Thank you for using marvellous bot ")
        break

    #ignore empty line
    if not question:
        continue

    messages.append(
        {
            "role" : "user",
            "content":question
        }
    )

    response= chat(
        model = "llama3.2:1b",
        messages = messages
    )

    answer = response.message.content 

    print("\nMarvellous AI :",answer)

    messages.append({
        "role":"assistant",
        "content":answer
    })