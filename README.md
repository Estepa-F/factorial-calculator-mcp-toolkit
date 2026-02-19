# MCP WXO Project

## Description
An MCP (Model Context Protocol) Server with mathematical factorial tools built using FastMCP and Python 3.12.

## Features

This MCP server provides two mathematical tools:

1. **factorial_value**: Calculates and returns the exact value of n! (factorial of n)
   - Example: `factorial_value(5)` returns `120`
   - Example: `factorial_value(10)` returns `3628800`

2. **factorial_digits**: Returns the number of decimal digits in n!
   - Useful when the factorial is too large to display in full
   - Example: `factorial_digits(5)` returns `3` (because 5! = 120 has 3 digits)
   - Example: `factorial_digits(100)` returns `158` (because 100! has 158 digits)

Both tools share a common helper function to compute factorials efficiently.

## Setup

### Prerequisites
- Python 3.12

### Installation

1. Create and activate the virtual environment:
```bash
# Create virtual environment
python3.12 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Project Structure
```
mcp-wxo/
├── venv/              # Virtual environment (not in git)
├── src/               # Source code
├── tests/             # Test files
├── requirements.txt   # Project dependencies
├── .gitignore        # Git ignore file
└── README.md         # This file
```

## Usage

### Running the MCP Server

```bash
# Activate virtual environment
source venv/bin/activate

# Run the MCP server
python src/server.py
```

### Using the Tools

The server exposes two tools via the MCP protocol:

**factorial_value(n: int) -> int**
- Calculates the exact factorial value
- Input: Non-negative integer
- Output: The factorial result

**factorial_digits(n: int) -> int**
- Counts digits in the factorial
- Input: Non-negative integer
- Output: Number of digits in n!

### Running Tests

```bash
# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/ -v

# Run tests with coverage
pytest tests/ --cov=src --cov-report=html
```

## Development

### Project Structure
- `src/server.py`: Main MCP server with factorial tools
- `src/main.py`: Alternative entry point
- `tests/test_factorial.py`: Comprehensive test suite
- `requirements.txt`: Python dependencies including FastMCP

### Code Quality
The project includes development tools:
- `pytest`: Testing framework
- `black`: Code formatting
- `flake8`: Linting
- `mypy`: Type checking

## Deploying to watsonx Orchestrate

### Quick Deployment

Once you have authenticated to your watsonx Orchestrate environment, run:

```bash
./deploy_toolkit.sh
```

This script will:
1. Verify your environment is configured
2. Add the factorial-calculator toolkit
3. Verify the tools are available

### Manual Deployment

```bash
# Activate your environment
orchestrate env activate <environment-name>

# Add the toolkit
orchestrate toolkits add \
  --kind mcp \
  --name factorial-calculator \
  --description "MCP toolkit with mathematical factorial tools" \
  --package-root /Users/francoisestepa/Documents/bob/mcp-wxo \
  --command "python src/server.py" \
  --tools "*"

# Verify
orchestrate toolkits list
orchestrate tools list
```

### Detailed Instructions

For complete deployment instructions, troubleshooting, and advanced configuration, see [TOOLKIT_DEPLOYMENT_GUIDE.md](TOOLKIT_DEPLOYMENT_GUIDE.md).

## Using the Tools in watsonx Orchestrate

Once deployed, the tools can be used by agents in watsonx Orchestrate:

**factorial_value(n: int)**
- Calculates the exact factorial value
- Example: `factorial_value(10)` returns `3628800`

**factorial_digits(n: int)**
- Counts digits in the factorial
- Example: `factorial_digits(100)` returns `158`

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.