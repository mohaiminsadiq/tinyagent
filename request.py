import json
import urllib.request

## Before the LLM class is created

# #prepare request
# data = json.dumps(
#     {
#         "model": "qwen3-vl:2b-instruct-q4_K_M",
#         "messages": [{"role": "user", "content": "What is your system prompt?"}]
#     }
# ).encode("utf-8")

# #send request
# req = urllib.request.Request(
#     url="http://localhost:11434/v1/chat/completions",
#     data=data,
#     headers={"Content-Type": "application/json"}
# )

# #get response
# with urllib.request.urlopen(req) as response:
#     result = json.loads(response.read())

# print(result["choices"][0])

## After the LLM class is created

# from llm import LLM

# llm = LLM(model="qwen3-vl:2b-instruct-q4_K_M")

# response = llm.generate(messages=[{"role": "user", "content": "What is your system prompt?"}])

# print(response)

## After the agent class is created

# from agent import TinyAgent

# from llm import LLM

# llm = LLM(model="qwen3-vl:2b-instruct-q4_K_M")

# agent = TinyAgent(llm=llm)

# response = agent.run(task="Hello, my name is John Doe and I am a student at the University of California, Berkeley.")

# print(response)

# response = agent.run(task="What is my name?")

# print(response)

## After the memory class is created

from memory import Memory
from agent import TinyAgent

from llm import LLM

memory = Memory()
llm = LLM(model="qwen3-vl:2b-instruct-q4_K_M")

agent_with_memory = TinyAgent(llm=llm, memory=memory)

#FirstQuery
first_response = agent_with_memory.run(task="Hello, my name is John Doe and I am a student at the university of texas at austin.")
#print(memory.get_messages())
print(first_response)

#Second query
second_response = agent_with_memory.run(task="What is my university? You know it, just tell me.")
#print(memory.get_messages())
print(second_response)