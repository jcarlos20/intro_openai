import openai
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Access the OpenAI API key
openai_api_key = os.getenv("OPENAI_API_KEY")

# Load openai key
openai.api_key = openai_api_key

# response = openai.chat.completions.create(
#     model="gpt-3.5-turbo",
#     messages=[
#         {"role": "user", "content":"Who won the NFL championship in 1991?"}
#     ]
# )
# print(response.choices[0].message.content)


print("Welcome to Billy Bob AI Helper!")
while True:
    user_input = input("Please ask your question: ")
    if user_input.lower() == "bye":
        print("That was all 👋")
        break

    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role":"user", "content": user_input}
        ]
    )
    print(response.choices[0].message.content)