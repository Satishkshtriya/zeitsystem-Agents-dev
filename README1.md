# Math Expression Solver with Agent-Tool Architecture

A Python application that solves mathematical expressions using separate tools and agents, following BODMAS rules and leveraging OpenAI's LLM for expression parsing.

## Features

- **BODMAS Rule Implementation**: Follows standard mathematical order of operations
- **Agent-Tool Architecture**: 
  - Tools: Pure mathematical functions
  - Agents: Manage tool execution and logging
- **Real-time Operation Logging**: Shows each step of computation
- **Interactive CLI**: Easy-to-use command line interface
- **Expression Support**: Handles complex expressions with multiple operations

## Setup

### Prerequisites
- Python 3.10+
- OpenAI API key
- Windows OS

### Installation

1. Clone/create project:
```powershell
mkdir pet_patient_summary
cd pet_patient_summary
```

2. Install dependencies:
```powershell
pip install python-dotenv openai
```

3. Create `.env` file:
```
OPENAI_API_KEY=your_openai_api_key_here
```

## Project Structure

```
pet_patient_summary/
├── test1.py          # Main application code
├── .env             # Environment configuration
└── README.md        # Documentation
```

## Components

### Tools (MathTools)
Pure mathematical operations:
```python
class MathTools:
    @staticmethod
    def add(a: float, b: float) -> float
    def subtract(a: float, b: float) -> float
    def multiply(a: float, b: float) -> float
```

### Agents (MathAgent)
Tool execution managers:
```python
class MathAgent:
    def __init__(self, name: str, tool: Callable)
    def execute(self, a: float, b: float) -> float
```

## Usage

1. Start the application:
```powershell
python test1.py
```

2. Enter mathematical expressions:
```
=== Math Expression Solver with BODMAS ===
Enter expression (or 'quit' to exit): 8 + 19 * 5 - 5
```

3. View step-by-step execution:
```
[INPUT] Processing expression: 8 + 19 * 5 - 5
[PLAN] Planning solution steps using BODMAS...

[MULTIPLICATION AGENT] Starting computation
[MULTIPLICATION TOOL] Executing operation
[MULTIPLICATION RESULT] 19 × 5 = 95

[ADDITION AGENT] Starting computation
[ADDITION TOOL] Executing operation
[ADDITION RESULT] 8 + 95 = 103

[SUBTRACTION AGENT] Starting computation
[SUBTRACTION TOOL] Executing operation
[SUBTRACTION RESULT] 103 - 5 = 98

[FINAL] 8 + 19 * 5 - 5 = 98
```

## Example Expressions

- Simple: `5 + 3`
- With multiplication: `2 * 3 + 4`
- Complex: `(5 + 3) * 2 - 1`
- Multiple operations: `8 + 19 * 5 - 5`

## Error Handling

The application handles:
- Invalid expressions
- JSON parsing errors
- API communication issues
- Invalid tool/agent calls

## Development

### Adding New Tools
1. Add method to `MathTools` class
2. Create tool entry in `tools` dictionary
3. Initialize corresponding agent

### Modifying Agents
- Extend `MathAgent` class
- Add logging capabilities
- Modify execution behavior

## Troubleshooting

- **OpenAI API Error**: Check `.env` file and API key
- **Expression Errors**: Verify syntax and supported operations
- **JSON Errors**: Check LLM response formatting

## Security Notes

- Keep OpenAI API key secure
- Don't commit `.env` file
- Use environment variables in production

 