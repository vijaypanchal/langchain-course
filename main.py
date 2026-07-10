
import os
import asyncio
from dotenv import load_dotenv

load_dotenv()

model = os.getenv("GROQ_MODEL")

async def main():
    print("Hello from langchain-course!")
    print(f"Using model: {model}")

if __name__ == "__main__":
    asyncio.run(main())
