import json
from urllib import response
from tool_box import add,sub,mul,div,modulo,per,floor,sq,cub,Ex,tools
from dotenv import load_dotenv
import os 
from pydantic import BaseModel
from openai import OpenAI
from fastapi import FastAPI,HTTPException
load_dotenv()
avaible_tools={
    "add":add,
    "sub":sub,
    "mul":mul,
    "div":div,
    "modulo":modulo,
    "percentage":per,
    "floor":floor,
    "sq":sq,
    "cub":cub,
    "Ex":Ex
}


API=os.getenv("OPENAI_API_KEY")
if not API:
    raise RuntimeError("API key not found. Please set the API_KEY environment variable.")


client=OpenAI()
app=FastAPI()
last_id=None

class InputData(BaseModel):
    prompt: str
    language: str="Roman Urdu"
class about(BaseModel):
    name:str
    age:int
    gender:str
    Level:str


@app.get("/home_page")
def home():
    return{
        "AI Name":"Multitool Agent",
        "Description":"This is a multitool agent that can perform various tasks using different tools.",
        "Tools":"Calculator, web search, text summarization",
        "Calculator":"Performs basic arithmetic operations like addition, subtraction, multiplication,division and some more like percentage calculations,floor division,square,cube,and Exponent.",
        "Web Search":"Searches the web for information and returns relevant results.",
    }
# @app.post("/about")
# def about_me(user_data:about):
#     return{
#         "Name":user_data.name,
#         "Age":user_data.age,
#         "Gender":user_data.gender,
#         "Level":user_data.Level

#     }
@app.post("/Multitool_Agent")
def AI_Agent(user: InputData):
    global last_id
    global tool_used,fun_name,fun_call,Args,result
    if not user.prompt:
                raise HTTPException(status_code=400, detail="Input Required")
    try:
        
        if not user.language:
            language = "Roman Urdu"
        else:
             language = user.language
   
        response = client.responses.create(
           model="gpt-5.4-nano",
           instructions=f"You are a multitool agent that can perform various tasks using different tools.",
           input=user.prompt,
           tools=tools,
           previous_response_id=last_id
          )
        last_id=response.id
        tool_used=False
        for item in response.output:
            if item.type=="function_call":
                fun_name=item.name
                fun_call=avaible_tools[fun_name]
                Args=json.loads(item.arguments)
                result=fun_call(**Args)
            
                final=client.responses.create(
                    model="gpt-5.4-nano",
                    input=[{
                       "type": "function_call_output",
                       "call_id": item.call_id, 
                       "output": str(result)}
                       ],
                       previous_response_id=last_id
                )
                last_id=final.id
                return{
                    "user":user.prompt,
                    "Agent":final.output_text
                }
            
        if not tool_used:
                return{
                        "user":user.prompt,
                        "Agent":response.output_text
                        }
                   
            
       
    except Exception as e:
        raise HTTPException(status_code=500,detail=f"An error occurred while processing the request:{e}")

    