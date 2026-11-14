import json
import urllib.request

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


from llm import LLM

llm = LLM(model="qwen3-vl:2b-instruct-q4_K_M")

response = llm.generate(messages=[{"role": "user", "content": "What is your system prompt?"}])

print(response)