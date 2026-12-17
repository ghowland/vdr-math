"""Numerical configuration parameters for integration and PSLQ."""

from vdr.core import VDR
from vdr.data._node import _Node

euler_step_count = _Node(
    vdr=VDR(10000, 1),
    key="config_euler_step_count_v0", canonical="config_euler_step_count",
    version=0, topic="config", term="euler_step_count", level=None,
    source="Numerical configuration. Euler integration step count.",
    unit="dimensionless",
    tags=["config", "numerical", "integration"],
    notes="Increased from 4000 to 10000 for two-loop convergence.",
)

euler_dps = _Node(
    vdr=VDR(100, 1),
    key="config_euler_dps_v0", canonical="config_euler_dps",
    version=0, topic="config", term="euler_dps", level=None,
    source="Numerical configuration. mpmath decimal places.",
    unit="dimensionless",
    tags=["config", "numerical", "precision"],
)

ALL = [euler_step_count, euler_dps]

