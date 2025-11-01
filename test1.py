import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from typing import Callable, Dict, Any

# Setup OpenAI
BASE_DIR = os.path.dirname(__file__)
load_dotenv(os.path.join(BASE_DIR, ".env"))

API_KEY = os.getenv("OPENAI_API_KEY")
if not API_KEY:
    raise RuntimeError(
        "OPENAI_API_KEY not found in environment. "
        "Create .env file with OPENAI_API_KEY=sk-... or set system environment variable."
    )

try:
    # Initialize OpenAI client with only required parameters
    client = OpenAI(
        api_key=API_KEY
    )
except Exception as e:
    raise RuntimeError(f"Failed to initialize OpenAI client: {str(e)}")

# Define Tools (pure functions that do the actual math)
class MathTools:
    @staticmethod
    def add(a: float, b: float) -> float:
        return a + b

    @staticmethod
    def subtract(a: float, b: float) -> float:
        return a - b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        return a * b

# Define Agents (manage tool execution and logging)
class MathAgent:
    def __init__(self, name: str, tool: Callable):
        self.name = name
        self.tool = tool
        print(f"[INIT] {name} Agent initialized with its tool")

    def execute(self, a: float, b: float) -> float:
        print(f"[{self.name.upper()} AGENT] Starting computation")
        print(f"[{self.name.upper()} TOOL] Executing operation")
        result = self.tool(a, b)
        print(f"[{self.name.upper()} RESULT] {a} {self.get_symbol()} {b} = {result}")
        return result

    def get_symbol(self) -> str:
        symbols = {"Addition": "+", "Subtraction": "-", "Multiplication": "×"}
        return symbols.get(self.name, "?")

# Initialize tools and agents separately
tools = {
    "add": MathTools.add,
    "sub": MathTools.subtract,
    "mul": MathTools.multiply
}

agents = {
    "add": MathAgent("Addition", tools["add"]),
    "sub": MathAgent("Subtraction", tools["sub"]),
    "mul": MathAgent("Multiplication", tools["mul"])
}

PLANNER_PROMPT = """
You are a mathematical expression parser that follows BODMAS rules strictly.
Convert the expression into ordered calculation steps.

Rules (BODMAS):
1. Process Brackets first (innermost to outermost)
2. Multiplication operations
3. Addition and Subtraction from left to right

Return ONLY a valid JSON object with this exact format:
{
  "steps": [
    {
      "id": "s1",
      "tool": "mul",  
      "a": number or "sN", 
      "b": number or "sN",
      "description": "human readable step"
    }
    ... more steps ...
  ],
  "final": "sN"
}

Available tools:
- "mul" for multiplication
- "add" for addition  
- "sub" for subtraction

Example output for "2 + 3 * 4":
{
  "steps": [
    {
      "id": "s1",
      "tool": "mul",
      "a": 3,
      "b": 4,
      "description": "multiply 3 and 4"
    },
    {
      "id": "s2", 
      "tool": "add",
      "a": 2,
      "b": "s1",
      "description": "add 2 to previous result"
    }
  ],
  "final": "s2"
}

Expression to process:
"""

def solve_expression(expression: str):
    print(f"\n[INPUT] Processing expression: {expression}")
    print("[PLAN] Planning solution steps using BODMAS...")
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a math expression parser. Return only valid JSON."},
            {"role": "user", "content": PLANNER_PROMPT + expression}
        ],
        temperature=0
    )
    
    try:
        # Parse JSON from response and handle potential formatting
        content = response.choices[0].message.content.strip()
        if content.startswith("```"):
            content = content[content.find("{"):content.rfind("}")+1]
        plan = json.loads(content)
        
        print("\n[EXECUTE] Executing steps in BODMAS order:")
        results = {}
        
        for step in plan["steps"]:
            print(f"\n[STEP] {step['description']}")
            
            # Resolve operands (either numbers or previous results)
            a = results[step["a"]] if isinstance(step["a"], str) else float(step["a"])
            b = results[step["b"]] if isinstance(step["b"], str) else float(step["b"])
            
            # Execute operation using appropriate agent
            agent = agents[step["tool"]]
            result = agent.execute(a, b)
            results[step["id"]] = result
            
        final_result = results[plan["final"]]
        print(f"\n[FINAL] {expression} = {final_result}")
        return final_result
        
    except json.JSONDecodeError as e:
        print(f"[ERROR] Invalid JSON from LLM: {str(e)}")
        return None
    except Exception as e:
        print(f"[ERROR] Failed to process: {str(e)}")
        return None

if __name__ == "__main__":
    print("\n=== Math Expression Solver with BODMAS ===")
    print("Enter expressions using +, -, * and () for brackets")
    print("Example: 8 + 19 * 5 - 5")
    
    while True:
        expr = input("\nEnter expression (or 'quit' to exit): ")
        if expr.lower() == 'quit':
            break
        solve_expression(expr)