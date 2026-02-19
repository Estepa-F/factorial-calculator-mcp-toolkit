"""
Simple MCP client to test the factorial server tools.
"""
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def test_factorial_tools():
    """Test the factorial tools via MCP protocol."""
    
    # Server parameters - run the server script
    server_params = StdioServerParameters(
        command="python",
        args=["src/server.py"],
        env=None
    )
    
    print("=" * 70)
    print("MCP Factorial Server Test")
    print("=" * 70)
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the session
            await session.initialize()
            
            # List available tools
            print("\n1. LISTING AVAILABLE TOOLS")
            print("-" * 70)
            tools = await session.list_tools()
            for tool in tools.tools:
                print(f"\n  Tool: {tool.name}")
                print(f"  Description: {tool.description}")
                if hasattr(tool, 'inputSchema'):
                    print(f"  Input Schema: {tool.inputSchema}")
            
            # Test factorial_value with small numbers
            print("\n\n2. TESTING factorial_value TOOL")
            print("-" * 70)
            test_values = [0, 1, 5, 10, 20]
            
            for n in test_values:
                result = await session.call_tool("factorial_value", {"n": n})
                print(f"  factorial_value({n}) = {result.content[0].text}")
            
            # Test factorial_digits with various numbers
            print("\n\n3. TESTING factorial_digits TOOL")
            print("-" * 70)
            test_values = [0, 1, 5, 10, 20, 50, 100, 500, 1000]
            
            for n in test_values:
                result = await session.call_tool("factorial_digits", {"n": n})
                print(f"  factorial_digits({n}) = {result.content[0].text} digits")
            
            # Test with large number to show usefulness of factorial_digits
            print("\n\n4. COMPARISON: Large Factorial")
            print("-" * 70)
            n = 100
            
            # Get the actual value
            value_result = await session.call_tool("factorial_value", {"n": n})
            value_str = value_result.content[0].text
            
            # Get the digit count
            digits_result = await session.call_tool("factorial_digits", {"n": n})
            digits = digits_result.content[0].text
            
            print(f"  {n}! has {digits} digits")
            print(f"  First 50 digits: {value_str[:50]}...")
            print(f"  Last 50 digits:  ...{value_str[-50:]}")
            
            # Test error handling
            print("\n\n5. TESTING ERROR HANDLING")
            print("-" * 70)
            try:
                result = await session.call_tool("factorial_value", {"n": -5})
                print(f"  factorial_value(-5) = {result.content[0].text}")
            except Exception as e:
                print(f"  factorial_value(-5) raised error (expected): {type(e).__name__}")
            
            print("\n" + "=" * 70)
            print("All tests completed successfully!")
            print("=" * 70)


if __name__ == "__main__":
    asyncio.run(test_factorial_tools())

# Made with Bob
