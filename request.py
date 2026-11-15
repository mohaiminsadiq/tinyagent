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

from agent import TinyAgent

from llm import LLM

llm = LLM(model="qwen3-vl:2b-instruct-q4_K_M")

agent = TinyAgent(llm=llm)

response = agent.run(task="What is 2+2?")

print(response)