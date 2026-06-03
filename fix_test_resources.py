import re
import sys

path = "/home/darth/Documents/Projects/kubeidea/tests/test_resources.py"

with open(path, "r") as f:
    content = f.read()

# Replace test functions that have side_effect = Exception(...) and assert result == []
pattern = re.compile(r"""
            result = ([a-zA-Z0-9_]+)\(mock_client(?:,[^\)]+)?\)
            assert result == \[\]
""", re.VERBOSE)

def repl(m):
    return f"""
            import pytest
            from kubeidea.core.exceptions import KubeAPIError
            with pytest.raises(KubeAPIError):
                {m.group(1)}(mock_client)
"""

content = pattern.sub(repl, content)

# Also handle test_delete_exception_returns_false
pattern_del = re.compile(r"""
            result = delete_resource\(mock_client, "Pod", "test", "default"\)
            assert result is False
""", re.VERBOSE)

def repl_del(m):
    return """
            import pytest
            from kubeidea.core.exceptions import KubeAPIError
            with pytest.raises(KubeAPIError):
                delete_resource(mock_client, "Pod", "test", "default")
"""

content = pattern_del.sub(repl_del, content)

# Also handle test_scale_exception, test_restart_exception
pattern_scale = re.compile(r"""
            result = scale_resource\(mock_client, "Deployment", "test", "default", 3\)
            assert result is False
""", re.VERBOSE)

def repl_scale(m):
    return """
            import pytest
            from kubeidea.core.exceptions import KubeAPIError
            with pytest.raises(KubeAPIError):
                scale_resource(mock_client, "Deployment", "test", "default", 3)
"""

content = pattern_scale.sub(repl_scale, content)

pattern_restart = re.compile(r"""
            result = restart_resource\(mock_client, "Deployment", "test", "default"\)
            assert result is False
""", re.VERBOSE)

def repl_restart(m):
    return """
            import pytest
            from kubeidea.core.exceptions import KubeAPIError
            with pytest.raises(KubeAPIError):
                restart_resource(mock_client, "Deployment", "test", "default")
"""

content = pattern_restart.sub(repl_restart, content)

# Also handle replace failure
pattern_replace = re.compile(r"""
            result = apply_resource\(mock_client, manifest\)
            assert result is False
""", re.VERBOSE)

def repl_replace(m):
    return """
            import pytest
            from kubeidea.core.exceptions import KubeAPIError
            with pytest.raises(KubeAPIError):
                apply_resource(mock_client, manifest)
"""

content = pattern_replace.sub(repl_replace, content)

with open(path, "w") as f:
    f.write(content)

print("Tests updated.")
