from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langserve import add_routes
import uvicorn
from langchain_community.llms import Ollama

app = FastAPI(
    title="LangChain Server",
    version="1.0",
    description="A simple API Server"
)

# Load Ollama model
llm = Ollama(model="llama3:8b")

# Prompt Templates
prompt1 = ChatPromptTemplate.from_template(
    "Write an essay about {topic} in 100 words"
)

prompt2 = ChatPromptTemplate.from_template(
    "Write a poem about {topic} in 100 words"
)

# Chains
essay_chain = prompt1 | llm
poem_chain = prompt2 | llm

# Add API routes
add_routes(app, essay_chain, path="/essay")
add_routes(app, poem_chain, path="/poem")

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)