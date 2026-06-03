"""Adapters package for Kubernetes resources."""

from kubeidea.kube.adapters.registry import AdapterRegistry
from kubeidea.kube.adapters.workloads import PodAdapter, DeploymentAdapter
from kubeidea.kube.adapters.legacy import LegacyAdapter

from kubeidea.kube.resources import (
    list_configmaps,
    list_cronjobs,
    list_daemonsets,
    list_events,
    list_hpa,
    list_ingresses,
    list_jobs,
    list_networkpolicies,
    list_nodes,
    list_persistentvolumeclaims,
    list_persistentvolumes,
    list_secrets,
    list_serviceaccounts,
    list_services,
    list_statefulsets,
)

def init_registry():
    AdapterRegistry.register(PodAdapter())
    AdapterRegistry.register(DeploymentAdapter())
    
    # Legacy adapters
    AdapterRegistry.register(LegacyAdapter("StatefulSet", list_statefulsets))
    AdapterRegistry.register(LegacyAdapter("DaemonSet", list_daemonsets))
    AdapterRegistry.register(LegacyAdapter("Job", list_jobs))
    AdapterRegistry.register(LegacyAdapter("CronJob", list_cronjobs))
    AdapterRegistry.register(LegacyAdapter("Service", list_services))
    AdapterRegistry.register(LegacyAdapter("Ingress", list_ingresses))
    AdapterRegistry.register(LegacyAdapter("NetworkPolicy", list_networkpolicies))
    AdapterRegistry.register(LegacyAdapter("ConfigMap", list_configmaps))
    AdapterRegistry.register(LegacyAdapter("Secret", list_secrets))
    AdapterRegistry.register(LegacyAdapter("ServiceAccount", list_serviceaccounts))
    AdapterRegistry.register(LegacyAdapter("PersistentVolume", list_persistentvolumes, True))
    AdapterRegistry.register(LegacyAdapter("PersistentVolumeClaim", list_persistentvolumeclaims))
    AdapterRegistry.register(LegacyAdapter("Node", list_nodes, True))
    AdapterRegistry.register(LegacyAdapter("HorizontalPodAutoscaler", list_hpa))
    AdapterRegistry.register(LegacyAdapter("Event", list_events))

init_registry()
