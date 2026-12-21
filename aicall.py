from openai import OpenAI
from api import key

client = OpenAI(
    # This is the default and can be omitted
    api_key= key    
)
while True:
    userinput = input("You: ")

    if userinput.lower() == "exit":
        break

    response = client.responses.create(
    model="gpt-4o",
    instructions="Act like a dependable teacher, explain using metaphors and easy to swallow terms.",
    input= userinput
       )

    print(response.output_text)
