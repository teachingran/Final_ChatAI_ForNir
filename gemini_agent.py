import os
from google import genai
from google.genai import types
from dotenv import load_dotenv


load_dotenv()


class gemini_agent:
    def __init__(self, model, system_instruction):
        self.model = model
        self.system_instruction = system_instruction

    def ask(self, prompt):
        client = genai.Client()
        response = client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.1,
                system_instruction=self.system_instruction,
            ),
        )
        return (response.text or "").strip()


if __name__ == '__main__':
    model2_5 = "gemini-2.5-flash"
    '''
    system_msg = (
        "You are a SOC triage assistant. "
        "Classify event risk as LOW/MEDIUM/HIGH and give one short reason."
    )
    '''
    system_msg = ""
    with open("system_msg_bool.txt", "r", encoding="utf-8") as f:
        system_msg = f.read()   
    print(f"system_msg is:\n", system_msg)
    agent = gemini_agent(model2_5, system_msg)
    
    prompt = input("prompt me\n")
    print(agent.ask(prompt))
