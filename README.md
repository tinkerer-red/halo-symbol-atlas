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
- **17.5M named function instances** — **~80% of all 21.8M functions**; **522,098 distinct symbols**.
- Three provenance tiers: **12.83M `map`** (ground truth), **4.67M `exact`**
  (byte/structure-identical propagation), **14k `fuzzy`** (≥0.905, conflict-culled).
- Ground truth comes from MSVC linker **maps** *and* debug **PDBs** (parsed via DIA,
  which also resolves x360 OMAP and gives demangled names).
- Now includes **original-Xbox Halo 1 & Halo 2** (x86) from their 2001/2003 maps,
  and **Halo: CE Anniversary** direct from its Xbox-360 PDB.
- Every symbol the maps carry — Bungie/343 **engine code and statically-linked
  libraries** (Havok, C-runtime, Bink). The `lib` field tags each one's origin
  (`ailib:`, `objectslib:`, `hkbase:`, `LIBCMT:` …) so you can filter to just game
  code if you want.

`% named` = share of *all* functions in that game family with a name.
`flagship` = the single best-covered binary (the one to reverse-engineer first) —
its own name count and its own coverage.

| game | binaries | names | % named | flagship binary — names (its coverage) |
|---|---:|---:|---:|---|
| Halo 4 | 161 | 14,159,490 | 90.6% | `21267` debug (2013-01-18) — 229,388 (97%) |
| Halo Reach | 17 | 917,506 | 74.3% | `2011-07-07` tag_debug — 160,270 (99%) |
| Halo 3 | 29 | 806,368 | 79.8% | `2007-03-08` debug — 56,215 (81%) |
| Halo 2 Anniversary | 13 | 714,423 | 54.1% | `21652` proto — 92,792 (39%) |
| Halo 2 Anniversary MP alpha | 12 | 657,669 | 54.0% | `21652` debug — 92,792 (39%) |
| Halo: CE Anniversary | 4 | 136,790 | 47.0% | `HCEX` PDB build — 62,428 (96%) |
| Halo 2 (original Xbox) | 11 | 67,280 | 39.5% | `halo2tagdebug` (2003-05-03) — 19,830 (99%) |
| Halo CE (original Xbox) | 12 | 47,971 | 50.2% | `2001-09-25` cache — 9,025 (98%) |
| Halo 3: ODST | 1 | 5,262 | 25.3% | disc1 default — 5,262 (25%) |

Overall, **~80% of all 21.8M functions are named.** The flagship builds are the
debug/PDB variants — a decompiler starting fresh should grab those first (they
carry ~96–99% coverage), then use the atlas to fan names out to every other build.

**Size floors (why some small functions aren't named).** Propagation is gated by
function size, because distinct trivial functions genuinely share identical code
(fifty different getters all compile to the same three instructions). Measured
against the map ground truth: `map` names are applied at **all sizes** (a build's
own map is truth for its own binary); `exact` propagation requires **>16
instructions** (~91%+ same-function precision); `fuzzy` requires **≥50
instructions** (n-gram identity is unreliable below that even when unambiguous).

H2A / H2A-MP / ODST have **zero** ground truth of their own — every name reached
them by propagation from Halo 4 / HCEA (shared MCC-era engine). HCEA is now seeded
directly from its own Xbox-360 PDB.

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

- **Halo Online (ElDorado) is nearly empty.** It is an x86 recompile of Halo 3's
  x360 PPC code, and no ElDorado-specific map exists. Symbol propagation is
  architecture-bound (byte/instruction identity), so PPC names can't bridge to it.
  Original-Xbox Halo 1 & 2 are now covered because they had their *own* x86 maps;
  ElDorado would need the same, or cross-architecture (pseudocode/call-graph)
  matching — a separate future layer.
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
