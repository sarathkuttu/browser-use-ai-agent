import asyncio
from dotenv import load_dotenv

from browser_use import Agent, ChatGoogle

load_dotenv()

llm = ChatGoogle(
    model="gemini-2.5-flash"
)

agent = Agent(
    task="""
    Open https://demowebshop.tricentis.com

    Click Log in.

    Tell me what fields are available.
    """,
    llm=llm
)

async def main():
    result = await agent.run()
    print(result)

if __name__ == "__main__":
    asyncio.run(main())