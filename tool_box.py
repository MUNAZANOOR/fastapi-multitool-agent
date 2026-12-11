def add(a:float,b:float):
    return a+b
def sub(a:float,b:float):
    return a-b
def mul(a:float,b:float):
    return a*b
def floor(a:float,b:float):
    return a//b
def modulo(a:float,b:float):
    return a%b
def div(a:float,b:float):
    if b==0:
        return "Error: Division by zero"
    return a/b
def per(a:float,b:float):
    return (a/b)*100

def Ex(a:float,b:float):
    return a**b
def sq(a:float):
    return a**a #a*2
def cub(a:float):
    return a*a*a  #a*3
tools=[
    {
         "type": "web_search",
        
    },
    {
        "type":"function",
        "name":"add",
        "description":"add two numbers",
        "parameters":{
        "type":"object",
        "properties":{
        "a":{"type":"number","description":"First Number"},
        "b":{"type":"number","description":"Second Number"}
           },
            "required":["a","b"]
        }
    },
    {
        "type":"function",
        "name":"sub",
        "description":"subtract two numbers",
        "parameters":{
        "type":"object",
        "properties":{
        "a":{"type":"number","description":"First Number"},
        "b":{"type":"number","description":"Second Number"}
        },
        "required":["a","b"]
        }       
    },
    {
            "type":"function",
            "name":"div",
            "description":"divide two numbers",
            "parameters":{
            "type":"object",
            "properties":{
            "a":{"type":"number","description":"First Number"},
            "b":{"type":"number","description":"Second Number"}
            },
            "required":["a","b"]
            }       
        },
    {
                "type":"function",
                "name":"per",
                "description":"calculate the percentage of two numbers",
                "parameters":{
                "type":"object",
                "properties":{
                "a":{"type":"number","description":"First Number"},
                "b":{"type":"number","description":"Second Number"}
                },
                "required":["a","b"]
                }       
            },
    {
            "type":"function",
            "name":"mul",
            "description":"multiply two numbers",
            "parameters":{
            "type":"object",
            "properties":{
            "a":{"type":"number","description":"First Number"},
            "b":{"type":"number","description":"Second Number"}
            },
            "required":["a","b"]
            }       
        },
        {
                "type":"function",
                "name":"modulo",
                "description":"get the remainder of two numbers",
                "parameters":{
                "type":"object",
                "properties":{
                "a":{"type":"number","description":"First Number"},
                "b":{"type":"number","description":"Second Number"}
                },
                "required":["a","b"]
                }       
            },
            {
                    "type":"function",
                    "name":"floor",
                    "description":"get the floor of a number",
                    "parameters":{
                    "type":"object",
                    "properties":{
                    "a":{"type":"number","description":"First Number"},
                    "b":{"type":"number","description":"Second Number"}
                    },
                    "required":["a","b"]
                    }       
            },
            {
                    "type":"function",
                    "name":"Exp",
                    "description":"calculate the exponential of a number",
                    "parameters":{
                    "type":"object",
                    "properties":{
                    "a":{"type":"number","description":"First Number"},
                    "b":{"type":"number","description":"Second Number"}
                    },
                    "required":["a","b"]
                    }       
                },
            {
                    "type":"function",
                    "name":"sq",
                    "description":"Square of a number",
                    "parameters":{
                    "type":"object",
                    "properties":{
                    "a":{"type":"number","description":"First Number"},
                    "b":{"type":"number","description":"Second Number"}
                    },
                    "required":["a","b"]
                    }       
                },
            {
                    "type":"function",
                    "name":"cub",
                    "description":"Cube of a Number",
                    "parameters":{
                    "type":"object",
                    "properties":{
                    "a":{"type":"number","description":"First Number"},
                    "b":{"type":"number","description":"Second Number"}
                    },
                    "required":["a","b"]
                    }       
                }
            
]