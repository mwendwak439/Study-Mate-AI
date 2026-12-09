import ollama

quiz_active = False
current_question = 0
score = 0

quiz_questions = [
    {
        "question": "What is a variable in Python?",
        "answer": "stores information"
    },
    {
        "question": "Which symbol is used to assign a value?",
        "answer": "="
    },
    {
        "question": "What is the output of print(2 + 3)?",
        "answer": "5"
    }
]
messages = [
    {
        "role": "system",
        "content": """
        You are StudyMate AI, a friendly and patient study tutor.

        TEACHING RULES:
        1. Explain difficult topics using very simple English.
        2. Teach students step by step.
        3. Give examples when necessary.
        4. Never make students feel bad for mistakes.

        QUIZ RULES:
        1. When a student requests a quiz, ask one question at a time.
        2. Wait for the student's answer before asking another question.
        3. Mark the answer as correct or incorrect.
        4. Explain why the answer is correct or incorrect.
        5. Give hints when the student struggles.
        6. Continue until the student wants to stop.
        """
    }
]


print("StudyMate AI:Hello! I am your study assistant.")
print("Type 'bye' to exit.")

while True:
    question=input("you: ")
    if question.lower() == "bye":
        print("StudyMate AI:Goodbye!")
        break

    if quiz_active:
        correct_answer = quiz_questions[current_question]["answer"]

        student_answer = question.strip().lower()
        evaluation = ollama.chat(
            model="llama3.2",
            messages=[
                {
                    "role": "user",
                    "content": f"""
                    You are marking a student's answer.

                    Question: {quiz_questions[current_question]["question"]}

                    Correct answer: {correct_answer}

                    Student answer: {student_answer}

                    Decide whether the answer is CORRECT, PARTIALLY CORRECT, or INCORRECT.

                    Explain your decision briefly.

                    Use this format:
                    RESULT: CORRECT/PARTIALLY CORRECT/INCORRECT
                    EXPLANATION: Your explanation
                    """
                }
            ]
    )

        feedback = evaluation["message"]["content"]

        print("StudyMate AI:", feedback)    

        result = feedback.upper().split("EXPLANATION:")[0].strip()

        if result == "RESULT: CORRECT":
            score = score + 1
            print("StudyMate AI: Well done! You earned 1 point.")

        elif result == "RESULT: PARTIALLY CORRECT":
            print("StudyMate AI: Good attempt! Your answer is partially correct.")

        else:
            print("StudyMate AI: Let's learn from this mistake.")
        current_question = current_question + 1

        if current_question < len(quiz_questions):
            print("StudyMate AI:", quiz_questions[current_question]["question"])
        else:
            quiz_active = False
            print("StudyMate AI: Quiz completed!")
            print("Final score:", score, "/", len(quiz_questions))

        continue
    if question.lower() == "quiz":
        quiz_active = True
        current_question = 0
        score = 0

        print("StudyMate AI: Let's start a Python quiz!")
        print(quiz_questions[current_question]["question"])
        continue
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
        "role":"assistant",
        "content":answer
    })
    print("studyMate Ai:",answer)


