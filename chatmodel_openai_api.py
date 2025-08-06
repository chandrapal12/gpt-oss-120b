from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-120b",        
    task="text-generation",
    # max_new_tokens=512,
    # do_sample=False
)

model = ChatHuggingFace(llm=llm)
 
result = model.invoke("what are the biggest critism on Donal Trump?")

print(result.content)


