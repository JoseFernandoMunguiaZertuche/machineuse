"""Machineuse client package."""

from .manager import ContainerInstance, ContainerManager

# Backwards-compatible alias used by the documentation examples.
ClusterManager = ContainerManager

__all__ = ["ClusterManager", "ContainerInstance", "ContainerManager"]
