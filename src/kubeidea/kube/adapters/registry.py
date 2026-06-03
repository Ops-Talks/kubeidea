"""Registry for Kubernetes resource adapters."""

from __future__ import annotations

from kubeidea.kube.adapters.base import ResourceAdapter

class AdapterRegistry:
    """Central registry for ResourceAdapters."""

    _adapters: dict[str, ResourceAdapter] = {}

    @classmethod
    def register(cls, adapter: ResourceAdapter) -> None:
        """Register a resource adapter."""
        cls._adapters[adapter.kind] = adapter

    @classmethod
    def get(cls, kind: str) -> ResourceAdapter:
        """Get an adapter by kind.
        
        Raises ValueError if not found.
        """
        if kind not in cls._adapters:
            raise ValueError(f"No adapter registered for kind: {kind}")
        return cls._adapters[kind]
        
    @classmethod
    def get_all(cls) -> list[ResourceAdapter]:
        """Get all registered adapters."""
        return list(cls._adapters.values())
