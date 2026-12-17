"""vdr.data — Versioned physical constants and data for exact arithmetic.

Usage:

    from vdr.data import v, u, node, search

    alpha_inv = v("coupling_alpha_em_inverse")
    val, unc = u("coupling_alpha_inv_rb_recoil")
    n = node("mass_electron")
    results = search("pion")

Direct module import for static analysis:

    from vdr.data.v2026_00.mass_lepton import electron

The default dataset version is 2026_00. Pass a version string to load()
to access a different dataset.
"""

from vdr.data._registry import DataSet

DEFAULT_VERSION = "2026_00"

_cache: dict = {}


def load(version: str = None) -> DataSet:
    """Return the DataSet for the given version. Cached after first call."""
    version = version or DEFAULT_VERSION
    if version not in _cache:
        _cache[version] = DataSet(version)
    return _cache[version]


def v(canonical: str, version: str = None):
    """Return the VDR value for a canonical name.

    This is the primary short accessor for use in scripts.
    Raises KeyError if the canonical name does not exist.
    Raises ValueError if the node has no VDR (classification or deferred).
    """
    n = load(version).get(canonical)
    if n.vdr is None:
        raise ValueError(
            f"Node {canonical!r} has no VDR value"
            f" (value_type={n.value_type!r})"
        )
    return n.vdr


def u(canonical: str, version: str = None) -> tuple:
    """Return (VDR, uncertainty_VDR or None) for a canonical name.

    The uncertainty is a VDR if the original data included one,
    otherwise None.
    """
    n = load(version).get(canonical)
    if n.vdr is None:
        raise ValueError(
            f"Node {canonical!r} has no VDR value"
            f" (value_type={n.value_type!r})"
        )
    return (n.vdr, n.uncertainty_vdr)


def node(canonical: str, version: str = None):
    """Return the full _Node with all metadata for a canonical name."""
    return load(version).get(canonical)


def search(pattern: str, version: str = None) -> list:
    """Search canonical names by substring. Returns list of matching Nodes."""
    return load(version).search(pattern)

