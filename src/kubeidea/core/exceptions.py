"""Core exception classes for the Kube-IDEA application."""

class KubeIdeaError(Exception):
    """Base exception for all custom Kube-IDEA errors."""
    pass

class KubeAPIError(KubeIdeaError):
    """Raised when a Kubernetes API call fails."""
    pass

class ResourceNotFoundError(KubeAPIError):
    """Raised when a requested Kubernetes resource is not found (HTTP 404)."""
    pass

class RBACAccessError(KubeAPIError):
    """Raised when the user lacks permissions to perform an action (HTTP 403)."""
    pass
