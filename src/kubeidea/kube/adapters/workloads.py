"""Adapters for workload resources (Pods, Deployments, etc.)."""

from typing import Any
import flet as ft
from kubeidea.kube.adapters.base import ResourceAdapter
from kubeidea.kube.models import PodInfo, ContainerInfo, DeploymentInfo

class PodAdapter(ResourceAdapter):
    @property
    def kind(self) -> str:
        return "Pod"

    @property
    def plural(self) -> str:
        return "Pods"

    def list_items(self, api_client: Any, namespace: str = "default") -> list[PodInfo]:
        from kubernetes.client import CoreV1Api
        from kubeidea.core.exceptions import KubeAPIError
        try:
            v1 = CoreV1Api(api_client=api_client)
            pod_list = v1.list_namespaced_pod(namespace=namespace)
        except Exception as exc:
            raise KubeAPIError(f"API request failed: {exc}") from exc

        results = []
        for pod in pod_list.items:
            if not pod.metadata:
                continue
            containers = []
            total_restarts = 0
            ready_count = 0
            total_count = 0
            if pod.status and pod.status.container_statuses:
                for cs in pod.status.container_statuses:
                    total_count += 1
                    total_restarts += cs.restart_count or 0
                    if cs.ready:
                        ready_count += 1
                    
                    state_dict = cs.state.to_dict() if cs.state else {}
                    state_keys = [k for k, v in state_dict.items() if v is not None]
                    state = state_keys[0] if state_keys else "Unknown"

                    containers.append(
                        ContainerInfo(
                            name=cs.name,
                            image=cs.image,
                            ready=cs.ready,
                            restarts=cs.restart_count or 0,
                            state=state,
                        )
                    )
            
            status = pod.status.phase if pod.status else "Unknown"
            
            from kubeidea.kube.resources import _resource_age
            results.append(
                PodInfo(
                    name=pod.metadata.name,
                    namespace=pod.metadata.namespace or namespace,
                    status=status,
                    age=_resource_age(pod.metadata.creation_timestamp),
                    ready=f"{ready_count}/{total_count}",
                    restarts=total_restarts,
                    node=pod.spec.node_name if pod.spec else None,
                    ip=pod.status.pod_ip if pod.status else None,
                    containers=containers,
                )
            )
        return results

class DeploymentAdapter(ResourceAdapter):
    @property
    def kind(self) -> str:
        return "Deployment"

    @property
    def plural(self) -> str:
        return "Deployments"

    def list_items(self, api_client: Any, namespace: str = "default") -> list[DeploymentInfo]:
        from kubernetes.client import AppsV1Api
        from kubeidea.core.exceptions import KubeAPIError
        try:
            apps_v1 = AppsV1Api(api_client=api_client)
            dep_list = apps_v1.list_namespaced_deployment(namespace=namespace)
        except Exception as exc:
            raise KubeAPIError(f"API request failed: {exc}") from exc

        results = []
        for dep in dep_list.items:
            if not dep.metadata:
                continue
            status = dep.status
            spec = dep.spec
            
            from kubeidea.kube.resources import _resource_age
            results.append(
                DeploymentInfo(
                    name=dep.metadata.name,
                    namespace=dep.metadata.namespace or namespace,
                    age=_resource_age(dep.metadata.creation_timestamp),
                    replicas=spec.replicas if spec else 0,
                    ready_replicas=status.ready_replicas if status and status.ready_replicas else 0,
                    available_replicas=status.available_replicas if status and status.available_replicas else 0,
                    strategy=spec.strategy.type if spec and spec.strategy else "Unknown",
                )
            )
        return results
