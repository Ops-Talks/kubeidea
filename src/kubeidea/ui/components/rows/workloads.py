"""Workload rows for Explorer."""

import flet as ft
from kubeidea.kube.models import PodInfo, DeploymentInfo
from kubeidea.ui.components.rows.base import ResourceRow
from kubeidea.ui.views._explorer_rows import STATUS_COLORS

class PodRow(ResourceRow):
    def build_controls(self) -> list[ft.Control]:
        pod: PodInfo = self.resource
        color = STATUS_COLORS.get(pod.status, ft.Colors.GREY_500)
        return [
            ft.Icon(ft.Icons.CIRCLE, size=10, color=color),
            ft.Text(pod.name, size=12, expand=True),
            self._dim(pod.ready),
            self._dim(f"↻{pod.restarts}"),
            self._dim(pod.age),
        ]

class DeploymentRow(ResourceRow):
    def build_controls(self) -> list[ft.Control]:
        dep: DeploymentInfo = self.resource
        color = ft.Colors.GREEN_400 if dep.ready_replicas == dep.replicas else ft.Colors.ORANGE_400
        return [
            ft.Icon(ft.Icons.LAYERS, size=14, color=color),
            ft.Text(dep.name, size=12, expand=True),
            self._dim(f"{dep.ready_replicas}/{dep.replicas}"),
            self._dim(dep.age),
        ]
