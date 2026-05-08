#!/usr/bin/envs python3

import time
from ollama import chat

"""
It takes a long time for the first command. Make an empty call to preload the model
Connect to llmlite in the future.
Try to connect to remote models as well.
Convert to mcp soon :d 
"""
def chat_loop(text_input:str) -> str:
    """ given a text, returns the french and its pronunciation """
    response = chat(
    model='translategemma',
    messages=[{'role': 'user', 'content': f'Answer in two lines 1. translation in french 2.pronunciation in english --- {text_input}?'}],
    )
    return response.message.content
    

def main():
    while True:
        user_request = input("enter text to translate:")
        if user_request == "bye" or user_request == "quit" or user_request == "exit":
            print(f"bye bye!")
            break
        start_time = time.time()
        response = chat_loop(user_request)
        total_time = time.time() - start_time
        print(f"time taken to service={total_time} seconds")
        print(response)
    return



if __name__ == "__main__":
    main()
