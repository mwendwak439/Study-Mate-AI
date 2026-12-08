import ollama

messages = []

print("StudyMate AI:Hello! I am your study assistant.")
print("Type 'bye' to exit.")

while True:
    question=input("you: ")
    if question.lower()=="bye":
        print("StudyMate AI:Goodbye!")
        break
    messages.append({
        "role":"user",
        "content":question
    })
    
    response=ollama.chat(
        model="llama3.2",
        messages=messages
    )
    answer=response["message"]["content"]
    messages.append({
        "roles":"assistant",
        "content":answer
    })
print("studyMate Ai:",answer)