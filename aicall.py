from openai import OpenAI
from api import key

client = OpenAI(
    # This is the default and can be omitted
    api_key= key    
)

