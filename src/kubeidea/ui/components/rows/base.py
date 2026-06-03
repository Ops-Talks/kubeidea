"""Base classes for resource rows."""

from typing import Any, Callable
import flet as ft

ClickHandler = Callable[[str, Any], None]

class ResourceRow(ft.Container):
    """Base component for resource rows. Inherits from ft.Container since UserControl is deprecated."""
    
    def __init__(self, resource: Any, on_click: ClickHandler, kind: str):
        super().__init__()
        self.resource = resource
        self.on_click_handler = on_click
        self.kind = kind
        
        self.padding = ft.Padding.symmetric(horizontal=12, vertical=5)
        self.border_radius = 4
        self.on_click = self._handle_click
        
        self.content = ft.Row(
            controls=self.build_controls(),
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
        )

    def _handle_click(self, _e: Any) -> None:
        self.on_click_handler(self.kind, self.resource)
        
    def build_controls(self) -> list[ft.Control]:
        """Override to provide row-specific controls."""
        return [ft.Text(getattr(self.resource, "name", "Unknown"))]

    # Utility methods for subclasses
    def _pill(self, text: str, color: str) -> ft.Container:
        return ft.Container(
            content=ft.Text(text, size=11, color=color),
            bgcolor=ft.Colors.with_opacity(0.12, color),
            padding=ft.Padding.symmetric(horizontal=6, vertical=1),
            border_radius=4,
        )

    def _dim(self, text: str) -> ft.Text:
        return ft.Text(text, size=11, color=ft.Colors.GREY_400)
