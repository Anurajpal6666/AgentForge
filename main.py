import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import get_files_info

def main():
    if len(sys.argv)<2:
        print("i need a prompt!!")
        sys.exit(1)
    dev_flag=False
    if len(sys.argv)>2:
        if sys.argv[2] == "--dev":
            dev_flag=True
    
    load_dotenv(override=True)

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)
    prompt=sys.argv[1]
    message = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=message,
    )
    
    if response is None or response.usage_metadata is None:
        print("!!ERROR!!, take a nap")
        return
    print(response.text)
   
    if dev_flag:
        print("prompt token:", response.usage_metadata.prompt_token_count)
        print("Response token: ", response.usage_metadata.candidates_token_count)
        print("Thinking token: ", response.usage_metadata.thoughts_token_count)
        info = client.models.get(model="gemini-4-hydrogen")
        print("Total token quota limit: ",info.input_token_limit, info.output_token_limit)
    print(get_files_info("calculator","pkg"))
if __name__ == "__main__":
    main()