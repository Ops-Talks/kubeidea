"""Legacy adapter to bridge unmigrated functions."""

from typing import Any, Callable
from kubeidea.kube.adapters.base import ResourceAdapter

class LegacyAdapter(ResourceAdapter):
    """Wrapper for legacy list functions in resources.py."""
    
    def __init__(self, kind: str, list_func: Callable[..., list[Any]], is_cluster_scoped: bool = False):
        self._kind = kind
        self._list_func = list_func
        self._is_cluster_scoped = is_cluster_scoped

    @property
    def kind(self) -> str:
        return self._kind

    @property
    def plural(self) -> str:
        return self._kind + "s"

    def list_items(self, api_client: Any, namespace: str = "default") -> list[Any]:
        if self._is_cluster_scoped:
            return self._list_func(api_client)
        return self._list_func(api_client, namespace=namespace)
