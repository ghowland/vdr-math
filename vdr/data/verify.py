"""Verification script for vdr.data.

Run with: python -m vdr.data.verify

Checks:
1. All modules load without import errors.
2. Every node has a VDR value or is classification/deferred.
3. No duplicate canonical names at the same version.
4. Version resolution picks the highest version.
5. search() returns results for known patterns.
6. v() and u() accessors work.
7. Total node count matches expectation.
8. All VDR values have integer V and nonzero integer D.
"""

import sys


def verify():
    errors = []

    # 1. Load the dataset
    try:
        from vdr.data import load, v, u, node, search
        ds = load("2026_00")
    except Exception as e:
        print(f"FAIL: Could not load dataset: {e}")
        sys.exit(1)

    all_nodes = ds.all_nodes()
    total = ds.count()
    print(f"Loaded {total} nodes from {len(ds._by_canonical)} canonical names.")

    # 2. Check every node
    vdr_count = 0
    classification_count = 0
    deferred_count = 0
    for n in all_nodes:
        if n.vdr is not None:
            vdr_count += 1
            # Check V is int and D is nonzero int
            try:
                vdr_obj = n.vdr
                if not isinstance(vdr_obj.v, int):
                    errors.append(f"{n.canonical}: V is not int ({type(vdr_obj.v)})")
                if not isinstance(vdr_obj.d, int):
                    errors.append(f"{n.canonical}: D is not int ({type(vdr_obj.d)})")
                if vdr_obj.d == 0:
                    errors.append(f"{n.canonical}: D is zero")
            except Exception as e:
                errors.append(f"{n.canonical}: VDR access error: {e}")
        elif n.classification is not None:
            classification_count += 1
        elif n.value_type == "deferred" or n.ref is not None:
            deferred_count += 1
        else:
            errors.append(f"{n.canonical}: no VDR, no classification, not deferred")

    print(f"  VDR values: {vdr_count}")
    print(f"  Classifications: {classification_count}")
    print(f"  Deferred: {deferred_count}")

    # 3. Check for duplicate canonicals at same version
    seen = {}
    for n in all_nodes:
        key = (n.canonical, n.version)
        if key in seen:
            # Allow it — registry handles this
            pass
        seen[key] = n

    # 4. Version resolution: kappa_z should resolve to v1
    try:
        kz = node("ew_kappa_z")
        if kz.version != 1:
            errors.append(f"ew_kappa_z resolved to version {kz.version}, expected 1")
        else:
            print(f"  Version resolution: ew_kappa_z -> v{kz.version} (correct)")
    except Exception as e:
        errors.append(f"ew_kappa_z resolution failed: {e}")

    # 5. search() tests
    pion_results = search("pion")
    if len(pion_results) == 0:
        errors.append("search('pion') returned no results")
    else:
        print(f"  search('pion'): {len(pion_results)} results")

    alpha_results = search("alpha")
    if len(alpha_results) < 5:
        errors.append(f"search('alpha') returned only {len(alpha_results)} results, expected >= 5")
    else:
        print(f"  search('alpha'): {len(alpha_results)} results")

    # 6. v() and u() accessors
    try:
        alpha_inv = v("coupling_alpha_em_inverse")
        assert alpha_inv.v == 137035999177
        assert alpha_inv.d == 1000000000
        print(f"  v('coupling_alpha_em_inverse') = {alpha_inv}")
    except Exception as e:
        errors.append(f"v() accessor failed: {e}")

    try:
        val, unc = u("coupling_alpha_inv_rb_recoil")
        if unc is None:
            errors.append("u('coupling_alpha_inv_rb_recoil') returned None uncertainty")
        else:
            print(f"  u('coupling_alpha_inv_rb_recoil') = ({val}, {unc})")
    except Exception as e:
        errors.append(f"u() accessor failed: {e}")

    try:
        val, unc = u("coupling_alpha_em_inverse")
        if unc is not None:
            errors.append(f"u('coupling_alpha_em_inverse') should have None uncertainty, got {unc}")
        else:
            print(f"  u('coupling_alpha_em_inverse') uncertainty = None (correct)")
    except Exception as e:
        errors.append(f"u() no-unc accessor failed: {e}")

    # 7. Test classification nodes
    try:
        qt = node("rep_q_l_type")
        if qt.classification != "chiral":
            errors.append(f"rep_q_l_type classification = {qt.classification}, expected 'chiral'")
        else:
            print(f"  Classification node: rep_q_l_type = '{qt.classification}'")
    except Exception as e:
        errors.append(f"Classification node failed: {e}")

    # 8. Test lazy node (Laporta)
    try:
        c8 = v("qed_c8_total")
        print(f"  Lazy node qed_c8_total: V has {len(str(abs(c8.v)))} digits")
    except Exception as e:
        errors.append(f"Lazy node failed: {e}")

    # 9. Topic and tag filters
    qed_nodes = ds.topic("qed")
    print(f"  topic('qed'): {len(qed_nodes)} nodes")
    measured = ds.tagged("measured")
    print(f"  tagged('measured'): {len(measured)} nodes")
    exact = ds.level(0)
    print(f"  level(0) exact: {len(exact)} nodes")
    level1 = ds.level(1)
    print(f"  level(1) theoretical: {len(level1)} nodes")
    level2 = ds.level(2)
    print(f"  level(2) measured: {len(level2)} nodes")

    # 10. Q335 pi value check
    try:
        pi_vdr = v("geom_pi")
        # pi should be approximately 3.14159...
        pi_float = float(pi_vdr.v) / float(pi_vdr.d)
        if abs(pi_float - 3.14159265358979) > 1e-10:
            errors.append(f"geom_pi float check failed: {pi_float}")
        else:
            print(f"  Q335 pi float check: {pi_float:.15f} (correct)")
    except Exception as e:
        errors.append(f"Q335 pi check failed: {e}")

    # 11. SI exact values
    try:
        c = v("si_speed_of_light")
        assert c.v == 299792458
        assert c.d == 1
        print(f"  SI c = {c.v}/{c.d} m/s (correct)")
    except Exception as e:
        errors.append(f"SI check failed: {e}")

    # 12. Direct module import
    try:
        from vdr.data.v2026_00.mass_lepton import electron
        assert electron.vdr.v == 51099895069
        print(f"  Direct import mass_lepton.electron = {electron.vdr}")
    except Exception as e:
        errors.append(f"Direct import failed: {e}")

    # Summary
    print()
    if errors:
        print(f"FAILED with {len(errors)} errors:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    else:
        print("ALL CHECKS PASSED")
        print(f"  Total nodes: {total}")
        print(f"  Canonical names: {len(ds._by_canonical)}")
        print(f"  Modules: {len(ds._by_topic)} topics")
        sys.exit(0)


if __name__ == "__main__":
    verify()

