"""ValueNode for the vdr data system.

Each node holds a VDR value plus full provenance metadata.
Nodes with classification or deferred values store vdr=None.
"""


class _Node:
    """A single physical or mathematical constant with provenance."""

    __slots__ = (
        "vdr",
        "key",
        "canonical",
        "version",
        "topic",
        "term",
        "level",
        "source",
        "unit",
        "value_type",
        "digits",
        "uncertainty_vdr",
        "tags",
        "notes",
        "section",
        "supersedes",
        "pitfalls",
        "legacy_refs",
        "classification",
        "ref",
    )

    def __init__(
        self,
        vdr=None,
        key="",
        canonical="",
        version=0,
        topic="",
        term="",
        level=None,
        source="",
        unit="dimensionless",
        value_type="exact_fraction",
        digits=None,
        uncertainty_vdr=None,
        tags=None,
        notes=None,
        section=None,
        supersedes=None,
        pitfalls=None,
        legacy_refs=None,
        classification=None,
        ref=None,
    ):
        self.vdr = vdr
        self.key = key
        self.canonical = canonical
        self.version = version
        self.topic = topic
        self.term = term
        self.level = level
        self.source = source
        self.unit = unit
        self.value_type = value_type
        self.digits = digits
        self.uncertainty_vdr = uncertainty_vdr
        self.tags = tags if tags is not None else []
        self.notes = notes
        self.section = section
        self.supersedes = supersedes
        self.pitfalls = pitfalls
        self.legacy_refs = legacy_refs
        self.classification = classification
        self.ref = ref

    def __repr__(self):
        if self.vdr is not None:
            return f"Node({self.canonical}, {self.vdr}, {self.unit})"
        if self.classification is not None:
            return f"Node({self.canonical}, {self.classification!r}, {self.unit})"
        return f"Node({self.canonical}, deferred, {self.unit})"


class _LazyNode(_Node):
    """A node whose VDR is parsed from a decimal string on first access.

    Used for Laporta master integrals with 4926-digit values.
    The string is stored in _raw_str and parsed once via _parse_decimal.
    After first access, the node behaves like a regular _Node.
    """

    __slots__ = ("_raw_str", "_parsed")

    def __init__(self, raw_str, **kw):
        super().__init__(**kw)
        self._raw_str = raw_str
        self._parsed = False

    def __getattribute__(self, name):
        if name == "vdr":
            parsed = object.__getattribute__(self, "_parsed")
            if not parsed:
                from vdr.data._parse import parse_decimal

                raw = object.__getattribute__(self, "_raw_str")
                result = parse_decimal(raw)
                object.__setattr__(self, "vdr", result)
                object.__setattr__(self, "_parsed", True)
                return result
        return object.__getattribute__(self, name)
    