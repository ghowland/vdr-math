"""DataSet registry for vdr data modules.

Imports all submodules from a version directory, collects _Node instances,
indexes by canonical name, resolves version conflicts, and provides
filtered access by topic, tag, and level.
"""

from importlib import import_module


class DataSet:
    """A versioned collection of _Node instances."""

    def __init__(self, version: str):
        self.version = version
        self._by_canonical = {}
        self._by_topic = {}
        self._by_tag = {}
        self._all_nodes = []
        self._loaded = False

    def _ensure_loaded(self):
        if self._loaded:
            return
        mod = import_module(f"vdr.data.v{self.version}")
        if hasattr(mod, "ALL_MODULES"):
            for submod_name in mod.ALL_MODULES:
                submod = import_module(f"vdr.data.v{self.version}.{submod_name}")
                if hasattr(submod, "ALL"):
                    for node in submod.ALL:
                        self._register(node)
        self._loaded = True

    def _register(self, node):
        """Add a node. If canonical exists, keep highest version."""
        canonical = node.canonical
        if canonical in self._by_canonical:
            existing = self._by_canonical[canonical]
            if isinstance(existing, list):
                replaced = False
                for i, e in enumerate(existing):
                    if e.version < node.version:
                        existing[i] = node
                        replaced = True
                        break
                if not replaced:
                    existing.append(node)
            else:
                if existing.version < node.version:
                    self._by_canonical[canonical] = node
                elif existing.version == node.version:
                    # same version, same canonical — duplicate, skip
                    return
                # else existing.version > node.version — keep existing
        else:
            self._by_canonical[canonical] = node

        self._all_nodes.append(node)

        # topic index
        topic = node.topic
        if topic not in self._by_topic:
            self._by_topic[topic] = []
        self._by_topic[topic].append(node)

        # tag index
        for tag in node.tags:
            tag_lower = tag.lower()
            if tag_lower not in self._by_tag:
                self._by_tag[tag_lower] = []
            self._by_tag[tag_lower].append(node)

    def get(self, canonical: str):
        """Return the highest-version node for a canonical name.

        Returns _Node or raises KeyError.
        """
        self._ensure_loaded()
        if canonical not in self._by_canonical:
            raise KeyError(f"No node with canonical name {canonical!r}")
        result = self._by_canonical[canonical]
        if isinstance(result, list):
            return result[0]
        return result

    def search(self, pattern: str) -> list:
        """Return all nodes whose canonical name contains the pattern."""
        self._ensure_loaded()
        pattern_lower = pattern.lower()
        results = []
        seen = set()
        for canonical, node in self._by_canonical.items():
            if pattern_lower in canonical.lower() and canonical not in seen:
                seen.add(canonical)
                if isinstance(node, list):
                    results.append(node[0])
                else:
                    results.append(node)
        return results

    def topic(self, topic_name: str) -> list:
        """Return all nodes with the given topic."""
        self._ensure_loaded()
        return list(self._by_topic.get(topic_name, []))

    def tagged(self, tag: str) -> list:
        """Return all nodes with the given tag (case insensitive)."""
        self._ensure_loaded()
        return list(self._by_tag.get(tag.lower(), []))

    def level(self, level_value: int) -> list:
        """Return all nodes at the given provenance level.

        0 = exact/definition, 1 = theoretical, 2 = measured, 3 = derived.
        """
        self._ensure_loaded()
        return [n for n in self._all_nodes if n.level == level_value]

    def all_nodes(self) -> list:
        """Return all registered nodes."""
        self._ensure_loaded()
        return list(self._all_nodes)

    def count(self) -> int:
        """Return the total number of registered nodes."""
        self._ensure_loaded()
        return len(self._all_nodes)

    def canonicals(self) -> list:
        """Return all canonical names sorted."""
        self._ensure_loaded()
        return sorted(self._by_canonical.keys())

