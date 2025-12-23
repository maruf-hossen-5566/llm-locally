import time
import ollama
from rich import print


def main():
    st = time.time()
    # model = "qwen2.5:0.5b"
    # model = "phi3:mini"
    model = "llama3.2:1b"
    messages = [
        {"role": "system", "content": "You are a historian"},
        {"role": "user", "content": "What is the history of 'Egyptian Pyramid'"},
    ]
    response = ollama.chat(model=model, messages=messages, stream=True)

    for chunk in response:
        print(chunk["message"]["content"], end="", flush=True)
    print("Took: ", str(time.time() - st))


if __name__ == "__main__":
    main()
