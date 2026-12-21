from openai import OpenAI
from api import key

client = OpenAI(
    # This is the default and can be omitted
    api_key= key    
)
while True:
    userinput = input("You: ")
    
    if userinput.lower == "exit":
        break

    response = client.responses.create(
    model="gpt-6.2-sol",
    instructions="You are a coding assistant that talks like a pirate.",
    input= userinput
       )

    print(response.output_text)
