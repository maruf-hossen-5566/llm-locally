import time
import requests
import json
from rich import print


def main():
    st = time.time()
    url = "http://localhost:11434/api/chat"
    data = {
        # "model": "qwen2.5:0.5b",
        "model": "llama3.2:1b",
        "messages": [
            {"role": "system", "content": "You are a historian"},
            {"role": "user", "content": "What is the history of 'Egyptian Pyramid'"},
        ],
    }

    response = requests.post(url, json=data, stream=True)
    response.raise_for_status()

    for line in response.iter_lines():
        chunk = json.loads(line)
        print(chunk["message"]["content"], end="", flush=True)

    print("Took: ", time.time() - st)


if __name__ == "__main__":
    main()
