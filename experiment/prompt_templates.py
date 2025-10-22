"""
Prompt templates for LLM test generation.
"""

BASE_PROMPT = """Generate pytest test cases for the following Python code. Include tests for:
1. Normal cases
2. Edge cases
3. Error conditions
4. Boundary values

Focus on white-box testing principles:
- Statement coverage
- Branch coverage
- Path coverage
- Error handling
- State management (if applicable)

Source code to test:

{source_code}

Requirements for test generation:
1. Use pytest framework
2. Include proper imports
3. Follow test naming convention: test_*
4. Add docstrings explaining test purpose
5. Use descriptive variable names
6. Include assertions with clear messages
7. Handle setup and teardown if needed
8. Test both valid and invalid inputs
9. Verify error conditions raise correct exceptions
10. Test boundary conditions and edge cases

Generate complete test file content with imports and test cases."""

GPT4_PROMPT = BASE_PROMPT + """
Additional instructions for GPT-4:
- Use pytest.mark.parametrize for similar test cases
- Include type hints in test functions
- Add comments explaining complex assertions
"""

CLAUDE_PROMPT = BASE_PROMPT + """
Additional instructions for Claude:
- Organize tests by functionality
- Include performance considerations
- Add detailed docstrings with examples
"""

CODELLAMA_PROMPT = BASE_PROMPT + """
Additional instructions for CodeLlama:
- Focus on code correctness
- Minimize external dependencies
- Keep tests focused and atomic
"""

def get_prompt_template(llm: str) -> str:
    """Get the appropriate prompt template for the specified LLM."""
    templates = {
        'gpt4': GPT4_PROMPT,
        'claude': CLAUDE_PROMPT,
        'codellama': CODELLAMA_PROMPT
    }
    return templates.get(llm, BASE_PROMPT)