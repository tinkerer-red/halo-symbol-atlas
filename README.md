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
- **10.8M named function instances**; **371,143 distinct symbols**.
- Three provenance tiers: **6.46M `map`** (ground truth), **4.35M `exact`**
  (byte/structure-identical propagation), **12.7k `fuzzy`** (≥0.905, conflict-culled).
- Game code only — Havok / C-runtime / D3D / XAudio symbols are excluded (you'd
  import those from FLIRT/SDKs anyway).

| game | binaries | names | map | exact (propagated) |
|---|---:|---:|---:|---:|
| Halo 4 | 161 | 8,485,952 | 5,820,853 | 2,656,173 |
| Halo 3 | 29 | 775,244 | 285,328 | 489,116 |
| Halo Reach | 17 | 649,694 | 354,157 | 293,107 |
| Halo 2 Anniversary | 13 | 466,197 | 0 | 466,114 |
| Halo 2 Anniversary MP alpha | 12 | 434,175 | 0 | 434,107 |
| Halo: CE Anniversary | 4 | 8,774 | 0 | 8,552 |
| Halo 3: ODST | 1 | 2,171 | 0 | 2,092 |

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
