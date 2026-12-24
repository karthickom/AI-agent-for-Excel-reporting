
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

response = client.responses.create(
    model="gpt-4o-mini",
    input="Explain business revenue in two sentences."
)

print("OpenAI API connection successful!")
print(response.output_text)
