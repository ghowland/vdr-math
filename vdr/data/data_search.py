"""Search and display all vdr.data values.

Usage:
    python -m vdr.data.data_search              # show all values grouped by module
    python -m vdr.data.data_search alpha         # filter by substring match
    python -m vdr.data.data_search --module q335 # show only one module
    python -m vdr.data.data_search --level 0     # show only exact/definition values
    python -m vdr.data.data_search --tag measured # show only nodes with this tag
"""

import sys
from importlib import import_module
from vdr.data import load

DEFAULT_VERSION = "2026_00"


def format_vdr(node):
    """Return a string representation of the node value."""
    if node.vdr is not None:
        v = node.vdr.v
        d = node.vdr.d
        v_str = str(v)
        d_str = str(d)
        # Truncate display for very large numerators (Laporta, Q335)
        if len(v_str) > 60:
            v_str = v_str[:30] + "..." + v_str[-10:] + f" ({len(v_str)} digits)"
        if len(d_str) > 60:
            d_str = d_str[:30] + "..." + d_str[-10:] + f" ({len(d_str)} digits)"
        if d == 1:
            return v_str
        return f"{v_str} / {d_str}"
    if node.classification is not None:
        return f'"{node.classification}"'
    if node.ref is not None:
        return f"deferred: {node.ref}"
    return "None"


def format_level(level):
    """Return a human-readable level string."""
    names = {0: "exact", 1: "theoretical", 2: "measured", 3: "derived"}
    if level is None:
        return "—"
    return f"{level} ({names.get(level, '?')})"


def print_node(node, indent="  "):
    """Print a single node with full metadata."""
    print(f"{indent}{node.canonical}")
    print(f"{indent}  value:  {format_vdr(node)}")
    print(f"{indent}  unit:   {node.unit}")
    print(f"{indent}  level:  {format_level(node.level)}")
    print(f"{indent}  source: {node.source}")
    if node.uncertainty_vdr is not None:
        uv = node.uncertainty_vdr
        if uv.d == 1:
            print(f"{indent}  unc:    {uv.v}")
        else:
            print(f"{indent}  unc:    {uv.v} / {uv.d}")
    if node.digits is not None:
        print(f"{indent}  digits: {node.digits}")
    if node.notes:
        print(f"{indent}  notes:  {node.notes}")
    if node.supersedes:
        print(f"{indent}  supersedes: {node.supersedes}")
    if node.pitfalls:
        for p in node.pitfalls:
            print(f"{indent}  pitfall: wrong={p.get('wrong')}, right={p.get('right')}")
    if node.legacy_refs:
        refs = ", ".join(f"{k}={v}" for k, v in node.legacy_refs.items())
        print(f"{indent}  legacy: {refs}")
    if node.tags:
        print(f"{indent}  tags:   {', '.join(node.tags)}")
    print()


def main():
    args = sys.argv[1:]

    text_filter = None
    module_filter = None
    level_filter = None
    tag_filter = None

    i = 0
    while i < len(args):
        if args[i] == "--module" and i + 1 < len(args):
            module_filter = args[i + 1]
            i += 2
        elif args[i] == "--level" and i + 1 < len(args):
            level_filter = int(args[i + 1])
            i += 2
        elif args[i] == "--tag" and i + 1 < len(args):
            tag_filter = args[i + 1].lower()
            i += 2
        elif args[i] == "--help" or args[i] == "-h":
            print(__doc__)
            sys.exit(0)
        else:
            text_filter = args[i].lower()
            i += 1

    version = DEFAULT_VERSION
    version_mod = import_module(f"vdr.data.v{version}")
    all_modules = version_mod.ALL_MODULES

    if module_filter:
        if module_filter not in all_modules:
            print(f"Unknown module: {module_filter}")
            print(f"Available: {', '.join(all_modules)}")
            sys.exit(1)
        all_modules = [module_filter]

    total_nodes = 0
    shown_nodes = 0

    for mod_name in all_modules:
        submod = import_module(f"vdr.data.v{version}.{mod_name}")
        if not hasattr(submod, "ALL"):
            continue

        nodes = submod.ALL
        total_nodes += len(nodes)

        # Apply filters
        filtered = []
        for node in nodes:
            if text_filter:
                searchable = " ".join([
                    node.canonical,
                    node.term,
                    node.topic,
                    node.source,
                    node.unit,
                    " ".join(node.tags),
                    node.notes or "",
                ]).lower()
                if text_filter not in searchable:
                    continue
            if level_filter is not None and node.level != level_filter:
                continue
            if tag_filter and tag_filter not in [t.lower() for t in node.tags]:
                continue
            filtered.append(node)

        if not filtered:
            continue

        shown_nodes += len(filtered)
        print(f"{'=' * 70}")
        print(f"  {mod_name}.py  ({len(filtered)}/{len(nodes)} nodes)")
        print(f"{'=' * 70}")
        print()

        for node in filtered:
            print_node(node)

    print(f"{'-' * 70}")
    if text_filter or module_filter or level_filter is not None or tag_filter:
        print(f"Showing {shown_nodes} of {total_nodes} total nodes")
    else:
        print(f"Total: {total_nodes} nodes across {len(version_mod.ALL_MODULES)} modules")
    print(f"Dataset version: {version}")


if __name__ == "__main__":
    main()

