# Index Moment

A bounded, modern plain-list semantic model inspired by the list-subscript rules in Sapra, Minea, Chaki, Gurfinkel and Clarke's ICTSS 2013 CutiePy paper. This is a component-level adaptation. The custom interpreter, concolic solver, dnuos and the paper's approximately 400-constraint example are not reproduced.

Across 1,989 authored cases, the temporal model matched direct native Python list subscription in every semantic signature: returned value or exception class, final list contents, and custom index-call count. Each method received a fresh list/key pair. The cohort crosses initial lengths 0–8, ordinary indices −10–10, ten key families, boolean/invalid scalar cases, and selected huge indices ±2**100. All large indices remain decimal strings in saved records.

The independently authored earlier-length control differed from native signatures in 36 cases, all in the returned outcome. Its guard falsely admitted 88 cases and falsely rejected 36 among 1,584 comparable conversions. A wrong admission can be hidden by the later subscription raising the same IndexError as native; signature agreement alone does not validate the guard.

The independently authored double-conversion control differed in 380 cases: 240 had different outcomes, 236 different final lists, and all 380 different callback counts. These component counts overlap and must not be added as independent cases. Neither control is attributed to CutiePy.

Case 104 begins with an empty list and an index object that appends 101 before returning index 0. Native subscription and the temporal model return 101, leave [101] and call the object once. The earlier-length control reads zero too early and rejects the now-valid index. The double-conversion control returns the same value 101 but leaves [101,102] after two callbacks. Comparing the value alone would miss that extra observable work and mutation.

The temporal model normalizes the index once, then reads the current list length and reuses the normalized integer. The exact native operation remains the strongest simple reference and is preferable for ordinary runtime indexing. The modeled guard is useful as an inspectable semantic component; no speedup, new Python semantics, vulnerability or general program-correctness result is claimed.

A conservative instantiation of the paper's displayed nonnegative exact-int guard covered 108 cases and agreed with native outcomes in all 108. The remaining 1,881 were explicitly unknown/concrete fallback, not erroneous predictions. These counts are the scope of our chosen instantiation, not a measurement of the unavailable CutiePy prototype's actual coverage. The paper already discusses mutable-object tracking and concretization.

Native calls totaled 1,548 callbacks. The temporal and earlier-length arms also had 1,548; the double-conversion arm had 1,928. Native subscription was attempted in all 1,989 cases; modeled arms can reject before retrieval. These are distinct operation counts, not runtime comparisons. Coercion failures have no bounds decision and are excluded from the 1,584 comparable-conversion denominator.

The first attempt failed in the event logger on an expected native IndexError because two fields used the same keyword. Its traceback is retained. The first complete outputs also exposed a terminal event-label collision; the corrected outcome envelope preserves all 7,956 arm signatures, guards and metrics, verified against the retained first complete records. No input, protocol or hypothesis changed after scoring.

An independent immutable-state simulator checked all 1,989 native observations, all 7,956 execution arms and their event logs without using the producer's classes or operator.index. Eight analytic fixtures, 12 invalid fixtures and eight planted corruptions passed. A clean second local run reproduced all 1,990 scientific files byte for byte. Fresh Linux checks remain separate until observed.

This finite result depends on exact built-in lists, authored callbacks and single-threaded local execution. It excludes slices, list subclasses, arbitrary user callbacks, signals, asynchronous mutation, threads, interpreter changes and Python 2 equivalence. Exception classes are compared; messages, warnings and memory addresses are not. The independent simulator shares the declared fixture semantics and Python arithmetic. No statistical estimate for natural programs or blanket correctness proof follows.

The final seven-page paper and earlier six-page preprint were fully read, including all page renders. A verified public CutiePy release was not found in scoped searches; a Qt/Python console namesake and PyExZ3 were excluded. Source-level ordering was checked against CPython v3.14.7, commit 823f0323ee6ec1402088b73bce1a38473cac36dc. See SOURCE_LEDGER.md and PROTOCOL.md for exact coverage and exclusions.
