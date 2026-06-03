import re

path = "/home/darth/Documents/Projects/kubeidea/tests/test_resources.py"

with open(path, "r") as f:
    content = f.read()

# Replace exception assertions that check for `[]` or `False`
# Example:
#     result = list_pods(mock_client)
#     assert result == []
# into:
#     with pytest.raises(KubeAPIError):
#         list_pods(mock_client)

# Find all test methods that test exceptions
pattern = re.compile(
    r"    def (test_[a-zA-Z0-9_]+_exception[^:]*)\(self\) -> None:\n(?:.*?)        result = ([a-zA-Z0-9_]+)\([^)]+\)\n        assert result == (\[\]|False)\n",
    re.DOTALL
)

def fix_test(match):
    full_text = match.group(0)
    func_call_match = re.search(r"        result = ([a-zA-Z0-9_]+\([^)]+\))", full_text)
    if not func_call_match: return full_text
    func_call = func_call_match.group(1)
    
    # We replace the result = ... and assert with pytest.raises
    replacement = f"""        from kubeidea.core.exceptions import KubeAPIError
        import pytest
        with pytest.raises(KubeAPIError):
            {func_call}
"""
    return re.sub(r"        result = .*\n        assert result == (?:\[\]|False)\n", replacement, full_text)

content = pattern.sub(fix_test, content)

with open(path, "w") as f:
    f.write(content)
print("Done fixing test_resources.py")
