import re

path = "/home/darth/Documents/Projects/kubeidea/src/kubeidea/kube/resources.py"

with open(path, "r") as f:
    content = f.read()

# Replace try-except blocks that return []
pattern_list = re.compile(
    r"    except Exception:\n        logger\.exception\([^)]+\)\n        return \[\]"
)

def repl_list(m):
    return """    except Exception as exc:
        from kubeidea.core.exceptions import KubeAPIError
        raise KubeAPIError(f"API request failed: {exc}") from exc"""

content = pattern_list.sub(repl_list, content)

# Replace try-except blocks that return False
pattern_del = re.compile(
    r"    except Exception:\n        logger\.exception\([^)]+\)\n        return False"
)

def repl_del(m):
    return """    except Exception as exc:
        from kubeidea.core.exceptions import KubeAPIError
        raise KubeAPIError(f"Action failed: {exc}") from exc"""

content = pattern_del.sub(repl_del, content)

with open(path, "w") as f:
    f.write(content)

print("Done refactoring resources.py")
