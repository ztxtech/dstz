"""证据分布和数值后端的公共入口。"""

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.graph import Graph
from dstz.evpiece.dual import ds_rule, graph_rule, rps_left_rule, rps_right_rule
from dstz.math.backend import get_backend, use_backend
from dstz.math.func import bel, pl, q
from dstz.visualization import plot_evidence, plot_focals

__all__ = [
    "Element", "Evidence", "Graph", "bel", "pl", "q", "ds_rule", "graph_rule",
    "rps_left_rule", "rps_right_rule", "get_backend", "use_backend", "plot_evidence", "plot_focals",
]
