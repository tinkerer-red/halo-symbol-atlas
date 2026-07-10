# Halo Symbol Atlas

Real Bungie/343 **function names** for Halo binaries, keyed by SHA-256 — ready to
load straight into IDA or Ghidra.

Hash a Halo binary you own, find `symbols/<game>/<sha256>.jsonl`, and you get the
original engine symbol at every function offset: `object_new`, `actor_stimulus`,
`c_rasterizer_states::set_tessellation_mode`, and ~360,000 others.

Names come from leaked/shipped MSVC linker `.map` files (ground truth) and are
propagated to every other build and game through proven function equivalence, so
builds that never had a `.map` still get named.

> No game code or assets are included — only function offsets and names derived
> from the binaries. You bring your own legally-obtained binary; this tells you
> what each function is called.

---

## By the numbers

- **274 binaries** across the series, keyed by SHA-256.
- **13.0M named function instances**; **402,709 distinct symbols**.
- Three provenance tiers: **7.69M `map`** (ground truth), **5.30M `exact`**
  (byte/structure-identical propagation), **9.6k `fuzzy`** (≥0.905, conflict-culled).
- Every symbol the maps carry — Bungie/343 **engine code and statically-linked
  libraries** (Havok, C-runtime, Bink). The `lib` field tags each one's origin
  (`ailib:`, `objectslib:`, `hkbase:`, `LIBCMT:` …) so you can filter to just game
  code if you want.

| game | binaries | names | map | exact (propagated) |
|---|---:|---:|---:|---:|
| Halo 4 | 161 | 10,362,930 | 6,929,166 | 3,427,279 |
| Halo 3 | 29 | 805,976 | 346,968 | 458,404 |
| Halo Reach | 17 | 730,183 | 410,003 | 318,085 |
| Halo 2 Anniversary | 13 | 551,913 | 0 | 551,912 |
| Halo 2 Anniversary MP alpha | 12 | 517,839 | 0 | 517,839 |
| Halo: CE Anniversary | 4 | 25,726 | 0 | 25,432 |
| Halo 3: ODST | 1 | 3,120 | 0 | 3,037 |

**Size floors (why some small functions aren't named).** Propagation is gated by
function size, because distinct trivial functions genuinely share identical code
(fifty different getters all compile to the same three instructions). Measured
against the map ground truth: `map` names are applied at **all sizes** (a build's
own map is truth for its own binary); `exact` propagation requires **>16
instructions** (~91%+ same-function precision); `fuzzy` requires **≥50
instructions** (n-gram identity is unreliable below that even when unambiguous).

H2A / H2A-MP / HCEA / ODST have **zero** maps of their own — every name reached
them by propagation from Halo 4's maps (shared MCC-era engine).

---

## How to use it

1. **Hash your binary** (SHA-256). Find `symbols/<game>/<sha256>.jsonl` — or look
   it up in [`index.csv`](index.csv).
2. **Apply the names.** Each line after the header is `{"off","name","lib","tier"}`.
   Load it in IDA or Ghidra with the scripts in [`scripts/`](scripts/), or apply the
   offsets yourself. Names are MSVC-mangled — IDA/Ghidra demangle them on load into
   readable `class::method(args)` form.

```
{"sha256":"1bde...","game":"halo_3","platform":"x360","arch":"ppc","date":"2007-03-08","symbol_count":...}
{"off":"0x82218600","name":"?set_tessellation_mode@c_rasterizer_states@@SAX...@Z","lib":"graphicslib:rasterizer_states.obj","tier":"exact"}
```

See [`docs/SCHEMA.md`](docs/SCHEMA.md) and [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md).

## Trust tiers

- **`map`** — the symbol is straight from that build's own linker map. Ground truth.
- **`exact`** — the function is byte- or structure-identical (across builds/games)
  to one that had a map name. Beyond reasonable doubt.
- **`fuzzy`** — a ≥90.5% n-gram match to a named function, rank-1 and unambiguous,
  with conflicting matches discarded. Trust but verify.

## Known gaps

- **Halo Online (ElDorado) and original-Xbox Halo 1/2 are nearly empty.** They are
  x86 recompiles; our maps are x360 PPC. Symbol propagation here is architecture-
  bound (byte/instruction identity), so it can't bridge PPC→x86. Cross-architecture
  naming (via decompiled-pseudocode / call-graph alignment) is a separate future
  layer.
- Names are MSVC-mangled; run them through a demangler (or let IDA/Ghidra do it) for
  readable signatures.

## Sources & credits

- Ground-truth names come from MSVC linker `.map` files shipped/leaked with various
  builds.
- Additional Halo 3 (build `08172.07.03.08.2240.delta`) names come from
  [twist84's ReXGlue recomp configs](https://github.com/twist84/halo3_cache_release_recomp)
  ([debug](https://github.com/twist84/halo3_cache_debug_recomp)). These are
  **demangled** and tagged `"lib":"recomp:twist84"` in the data (most other names are
  MSVC-mangled). They fill gaps the release map's public symbols missed, then
  propagate like any other seed.

## License

Data under **CC BY 4.0** ([`LICENSE`](LICENSE)). No Bungie/343/Microsoft code or
assets included — only offsets and names derived from static analysis. "Halo" is a
Microsoft trademark; unaffiliated fan research.
