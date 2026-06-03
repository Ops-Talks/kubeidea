"""Base interfaces for Kubernetes resource adapters."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

import flet as ft

class ResourceAdapter(ABC):
    """Base class for all Kubernetes resource adapters."""

    @property
    @abstractmethod
    def kind(self) -> str:
        """The Kubernetes API Kind (e.g. 'Pod', 'Deployment')."""
        pass

    @property
    @abstractmethod
    def plural(self) -> str:
        """The plural display name (e.g. 'Pods', 'Deployments')."""
        pass

    @abstractmethod
    def list_items(self, api_client: Any, namespace: str = "default") -> list[Any]:
        """Fetch all resources of this kind in the given namespace.
        
        Must raise kubeidea.core.exceptions.KubeAPIError on failure,
        instead of returning empty lists silently.
        """
        pass

    def delete_item(self, api_client: Any, name: str, namespace: str) -> bool:
        """Delete a resource of this kind by name and namespace.
        
        Raises:
            NotImplementedError: If deletion is not supported.
            KubeAPIError: On API failure.
        """
        raise NotImplementedError(f"Delete not supported for {self.kind}")
        
    def build_row(self, resource: Any, on_click: Any) -> ft.Control:
        """Build the UI row for the explorer list."""
        raise NotImplementedError(f"UI row building not supported for {self.kind}")
        
    def build_detail(self, resource: Any, rows: list[ft.Control]) -> None:
        """Append UI detail rows to the given list for the explorer detail panel."""
        raise NotImplementedError(f"UI detail building not supported for {self.kind}")
