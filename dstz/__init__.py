"""用 DSTZ 表示和融合证据、度量不确定性，或构建证据学习模型。"""

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.adjacency import decode_adjacency, encode_adjacency
from dstz.element.combination import max_deng_codes, ternary_codes, ternary_features
from dstz.element.graph import Graph
from dstz.evpiece.continuous import IntervalEvidence
from dstz.evpiece.dual import ds_rule, graph_rule, rps_left_rule, rps_right_rule
from dstz.evpiece.eprm import eprm, pattern_fusion
from dstz.evpiece.rps import adjacency_rule, rps_measures
from dstz.math.backend import get_backend, use_backend
from dstz.math.func import bel, pl, q
from dstz.math.matrix.spectral import (
    fourier_transform,
    inverse_fourier_transform,
    walsh_hadamard_transform,
)
from dstz.math.matrix.transforms import combine_vectors, from_mass_vector, mass_vector
from dstz.visualization import plot_evidence, plot_focals

__all__ = [
    "Element",
    "Evidence",
    "Graph",
    "IntervalEvidence",
    "adjacency_rule",
    "bel",
    "combine_vectors",
    "decode_adjacency",
    "ds_rule",
    "encode_adjacency",
    "eprm",
    "fourier_transform",
    "from_mass_vector",
    "get_backend",
    "graph_rule",
    "inverse_fourier_transform",
    "mass_vector",
    "max_deng_codes",
    "pattern_fusion",
    "pl",
    "plot_evidence",
    "plot_focals",
    "q",
    "rps_left_rule",
    "rps_measures",
    "rps_right_rule",
    "ternary_codes",
    "ternary_features",
    "use_backend",
    "walsh_hadamard_transform",
]
