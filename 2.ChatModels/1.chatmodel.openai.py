from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model = 'gpt-4', temperature= 0.5, max_completion_tokens=10)
 #temperature = how creative model can be
result = model.invoke('What is the capital of Texas')

print(result.content)
