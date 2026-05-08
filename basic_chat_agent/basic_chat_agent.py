import os
from dotenv import load_dotenv
from agent_framework import Agent
from agent_framework.openai import OpenAIChatClient




import asyncio


load_dotenv()

API_KEY     = os.environ["OPENAI_API_KEY"]
ENDPOINT    = os.environ["OPENAI_ENDPOINT"]  
DEPLOYMENT  = os.environ.get("OPENAI_DEPLOYMENT")
API_VERSION = os.environ.get("OPENAI_API_VERSION")

async def main():

    
    client = OpenAIChatClient(
        api_key= API_KEY,
        #api_version="2025-01-01",
        azure_endpoint= ENDPOINT,
        model=DEPLOYMENT
    )
    
    agent = Agent(client = client, instructions = "You are a helpful assistant that answers questions about the world.", name = "ExplainBot")
    
    result = await agent.run("What is the capital of France?")
    
    print("Agent reply:  ", result)
    
    
    
    print('done')


if __name__ == "__main__":
    asyncio.run(main())

   

