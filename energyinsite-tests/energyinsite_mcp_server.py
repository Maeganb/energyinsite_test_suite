#!/usr/bin/env python3
"""
MCP Server for EnergyInSite Test Suite
Provides tools to run, analyze, and manage pytest tests
"""

import asyncio
import subprocess
import json
import os
from pathlib import Path
from typing import Any, Dict, List
from mcp.server import Server
from mcp.server.studio import stdio_server
from mcp.types import Tool, TextContent

# Configure your test directory here
TEST_DIR = Path(r"C:\Users\maega\Downloads\energyinsite_test_suite\energyinsite-tests\tests")
REPORTS_DIR = TEST_DIR / "reports"

app = Server("energyinsite-tests")


@app.list_tools()
async def list_tools() -> List[Tool]:
    """List all available test tools"""
    return [
        Tool(
            name="run_tests",
            description="Run pytest tests with optional markers (smoke, regression, visual, etc.)",
            inputSchema={
                "type": "object",
                "properties": {
                    "marker": {
                        "type": "string",
                        "description": "Test marker to run (smoke, regression, all)",
                        "enum": ["smoke", "regression", "visual", "critical", "all"]
                    },
                    "file": {
                        "type": "string",
                        "description": "Specific test file to run (optional)"
                    }
                }
            }
        ),
        Tool(
            name="get_test_results",
            description="Get the latest test results from HTML report",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="get_screenshot",
            description="Get a screenshot from failed test",
            inputSchema={
                "type": "object",
                "properties": {
                    "test_name": {
                        "type": "string",
                        "description": "Name of the test"
                    }
                },
                "required": ["test_name"]
            }
        ),
        Tool(
            name="list_tests",
            description="List all available tests",
            inputSchema={
                "type": "object",
                "properties": {
                    "marker": {
                        "type": "string",
                        "description": "Filter by marker (optional)"
                    }
                }
            }
        ),
        Tool(
            name="analyze_failure",
            description="Analyze why a specific test failed",
            inputSchema={
                "type": "object",
                "properties": {
                    "test_name": {
                        "type": "string",
                        "description": "Name of the failed test"
                    }
                },
                "required": ["test_name"]
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
    """Handle tool execution"""
    
    if name == "run_tests":
        return await run_tests(arguments)
    elif name == "get_test_results":
        return await get_test_results()
    elif name == "get_screenshot":
        return await get_screenshot(arguments)
    elif name == "list_tests":
        return await list_tests(arguments)
    elif name == "analyze_failure":
        return await analyze_failure(arguments)
    else:
        return [TextContent(type="text", text=f"Unknown tool: {name}")]


async def run_tests(arguments: Dict[str, Any]) -> List[TextContent]:
    """Run pytest tests with optional filters"""
    marker = arguments.get("marker")
    test_file = arguments.get("file")
    
    # Build pytest command
    cmd = ["pytest", "-v", "--tb=short"]
    
    # Add HTML report
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    cmd.extend(["--html", str(REPORTS_DIR / "report.html"), "--self-contained-html"])
    
    # Add marker filter
    if marker and marker != "all":
        cmd.extend(["-m", marker])
    
    # Add specific file if provided
    if test_file:
        cmd.append(str(TEST_DIR / test_file))
    else:
        cmd.append(str(TEST_DIR))
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=TEST_DIR.parent,
            timeout=300  # 5 minute timeout
        )
        
        output = f"Command: {' '.join(cmd)}\n\n"
        output += f"Return Code: {result.returncode}\n\n"
        output += "STDOUT:\n" + result.stdout + "\n\n"
        if result.stderr:
            output += "STDERR:\n" + result.stderr
        
        return [TextContent(type="text", text=output)]
    
    except subprocess.TimeoutExpired:
        return [TextContent(type="text", text="Test execution timed out after 5 minutes")]
    except Exception as e:
        return [TextContent(type="text", text=f"Error running tests: {str(e)}")]


async def get_test_results() -> List[TextContent]:
    """Parse and return the latest test results from HTML report"""
    report_file = REPORTS_DIR / "report.html"
    
    if not report_file.exists():
        return [TextContent(type="text", text="No test results found. Run tests first.")]
    
    try:
        # Read the HTML report
        with open(report_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract summary info (basic parsing)
        summary = "Test Results Summary:\n\n"
        
        if "passed" in content.lower():
            summary += "✓ Some tests passed\n"
        if "failed" in content.lower():
            summary += "✗ Some tests failed\n"
        if "error" in content.lower():
            summary += "⚠ Some tests had errors\n"
        
        summary += f"\nFull report available at: {report_file}\n"
        summary += f"File size: {report_file.stat().st_size} bytes\n"
        
        return [TextContent(type="text", text=summary)]
    
    except Exception as e:
        return [TextContent(type="text", text=f"Error reading test results: {str(e)}")]


async def get_screenshot(arguments: Dict[str, Any]) -> List[TextContent]:
    """Get screenshot from a failed test"""
    test_name = arguments["test_name"]
    
    # Look for screenshots in common locations
    screenshot_dirs = [
        REPORTS_DIR / "screenshots",
        TEST_DIR / "screenshots",
        TEST_DIR / "artifacts"
    ]
    
    for screenshot_dir in screenshot_dirs:
        if screenshot_dir.exists():
            # Find screenshot matching test name
            for file in screenshot_dir.glob(f"*{test_name}*.png"):
                return [TextContent(
                    type="text",
                    text=f"Screenshot found: {file}\n\nYou can view it at: {file.absolute()}"
                )]
    
    return [TextContent(
        type="text",
        text=f"No screenshot found for test: {test_name}\n"
             f"Searched in: {', '.join(str(d) for d in screenshot_dirs)}"
    )]


async def list_tests(arguments: Dict[str, Any]) -> List[TextContent]:
    """List all available tests"""
    marker = arguments.get("marker")
    
    cmd = ["pytest", "--collect-only", "-q"]
    
    if marker:
        cmd.extend(["-m", marker])
    
    cmd.append(str(TEST_DIR))
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=TEST_DIR.parent,
            timeout=30
        )
        
        output = "Available Tests:\n\n"
        output += result.stdout
        
        if result.stderr:
            output += "\n\nWarnings/Errors:\n" + result.stderr
        
        return [TextContent(type="text", text=output)]
    
    except Exception as e:
        return [TextContent(type="text", text=f"Error listing tests: {str(e)}")]


async def analyze_failure(arguments: Dict[str, Any]) -> List[TextContent]:
    """Analyze a specific test failure"""
    test_name = arguments["test_name"]
    
    # Run the specific test with verbose output
    cmd = ["pytest", "-vv", "--tb=long", "-k", test_name, str(TEST_DIR)]
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=TEST_DIR.parent,
            timeout=60
        )
        
        output = f"Analysis for test: {test_name}\n\n"
        output += "=" * 80 + "\n\n"
        output += result.stdout
        
        if result.stderr:
            output += "\n\nErrors:\n" + result.stderr
        
        return [TextContent(type="text", text=output)]
    
    except Exception as e:
        return [TextContent(type="text", text=f"Error analyzing test: {str(e)}")]


async def main():
    """Main entry point for the MCP server"""
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())