# Factorial Calculator MCP Toolkit - Deployment Guide

## Overview
This guide explains how to deploy the Factorial Calculator MCP toolkit to watsonx Orchestrate.

## Prerequisites
- watsonx Orchestrate ADK installed (`pip install ibm-watsonx-orchestrate`)
- Access to a watsonx Orchestrate environment (SaaS, AWS, or on-premises)
- Proper authentication credentials configured

## Toolkit Information
- **Name**: factorial-calculator
- **Description**: MCP toolkit with mathematical factorial tools
- **Tools**: 
  - `factorial_value`: Calculate exact factorial value of n!
  - `factorial_digits`: Count digits in n! (useful for large factorials)
- **Location**: `/Users/francoisestepa/Documents/bob/mcp-wxo`
- **Command**: `python src/server.py`

## Deployment Steps

### Step 1: Configure Your Environment

First, ensure you have a watsonx Orchestrate environment configured:

```bash
# List available environments
orchestrate env list

# If you need to add a new environment, use one of these:

# For IBM Cloud:
orchestrate env add -n my-env -u <service-instance-url>

# For AWS:
orchestrate env add -n my-env -u <service-instance-url>

# For on-premises:
orchestrate env add -n my-env -u <service-instance-url>
```

### Step 2: Activate Your Environment

```bash
# Activate the environment you want to use
orchestrate env activate <environment-name>

# For example:
orchestrate env activate WXO_SaaS
```

You'll be prompted for credentials (API key or username/password depending on your environment type).

### Step 3: Add the Toolkit

Once authenticated, run the following command from the project directory:

```bash
orchestrate toolkits add \
  --kind mcp \
  --name factorial-calculator \
  --description "MCP toolkit with mathematical factorial tools. Provides factorial_value to calculate exact factorial values and factorial_digits to count digits in large factorials." \
  --package-root /Users/francoisestepa/Documents/bob/mcp-wxo \
  --command "python src/server.py" \
  --tools "*"
```

**Command Explanation:**
- `--kind mcp`: Specifies this is an MCP toolkit
- `--name`: Unique name for the toolkit
- `--description`: Description of what the toolkit does
- `--package-root`: Absolute path to the project directory
- `--command`: Command to start the MCP server
- `--tools "*"`: Import all tools (both factorial_value and factorial_digits)

### Step 4: Verify the Toolkit

After adding the toolkit, verify it was imported successfully:

```bash
# List all toolkits
orchestrate toolkits list

# List all tools (should show factorial_value and factorial_digits)
orchestrate tools list
```

### Step 5: Test the Tools

You can test the tools using the watsonx Orchestrate MCP server tools:

```bash
# Using Python
from ibm_watsonx_orchestrate import APIClient

client = APIClient()

# Test factorial_value
result = client.tools.run("factorial_value", {"n": 10})
print(result)  # Should return 3628800

# Test factorial_digits
result = client.tools.run("factorial_digits", {"n": 100})
print(result)  # Should return 158
```

## Alternative: Using MCP Server Tools

If you have the watsonx Orchestrate MCP server configured in your MCP client, you can also use:

```python
# Use the add_toolkit tool from watsonx-orchestrate-adk MCP server
{
  "options": {
    "kind": "mcp",
    "name": "factorial-calculator",
    "description": "MCP toolkit with mathematical factorial tools",
    "package_root": "/Users/francoisestepa/Documents/bob/mcp-wxo",
    "command": "python src/server.py",
    "tools": ["*"]
  }
}
```

## Troubleshooting

### Connection Refused Error
If you get a "Connection refused" error, ensure:
1. You've activated an environment that's properly configured
2. For local environments, the server is running (`orchestrate server start`)
3. Your credentials are valid and not expired

### Authentication Issues
- For IBM Cloud: Ensure you have a valid API key from the watsonx Orchestrate settings
- For AWS: Ensure your API key is valid
- For on-premises: Ensure your username/password or API key is correct

### Toolkit Not Found
If the toolkit doesn't appear after adding:
1. Check the command output for errors
2. Verify the package-root path is correct
3. Ensure the server.py file exists and is executable
4. Check that FastMCP is installed in your environment

### Tool Execution Errors
If tools fail to execute:
1. Verify Python 3.12 is available
2. Check that all dependencies are installed (fastmcp, etc.)
3. Test the server locally first: `python src/server.py`

## Updating the Toolkit

To update the toolkit after making changes:

```bash
# Remove the existing toolkit
orchestrate toolkits remove factorial-calculator

# Add it again with the updated code
orchestrate toolkits add \
  --kind mcp \
  --name factorial-calculator \
  --description "MCP toolkit with mathematical factorial tools" \
  --package-root /Users/francoisestepa/Documents/bob/mcp-wxo \
  --command "python src/server.py" \
  --tools "*"
```

## Exporting the Toolkit

To export the toolkit for sharing or backup:

```bash
orchestrate toolkits export \
  --name factorial-calculator \
  --output-path ./factorial-calculator-toolkit.zip
```

## Next Steps

After successfully deploying the toolkit:
1. Create agents that use these tools
2. Test the tools in the watsonx Orchestrate UI
3. Monitor tool usage and performance
4. Consider adding more mathematical tools to the toolkit

## Support

For issues or questions:
- Check the watsonx Orchestrate ADK documentation: https://developer.watson-orchestrate.ibm.com
- Review the MCP toolkit documentation
- Check the project README.md for tool-specific information