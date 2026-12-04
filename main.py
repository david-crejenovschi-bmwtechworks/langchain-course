from os import getenv

from dotenv import load_dotenv

load_dotenv()


def main():
    print("Hello from langchain-course!")
    print("Your OpenAI API Key is:", getenv("OPENAI_API_KEY"))


if __name__ == "__main__":
    main()
