# Schema

## `index.csv`

One row per binary (274). Use it to find the file for a given SHA-256, or to see
coverage at a glance.

| column | meaning |
|---|---|
| `game` | game family (also the subfolder under `symbols/`) |
| `file_key` | the symbol file's name (the SHA-256, or `build_id` if no SHA was recorded) |
| `sha256` | SHA-256 of the original binary (empty for a few builds) |
| `build_tag` | build label (date, build number, cache variant) |
| `date` | ISO date if present in the tag |
| `platform` / `arch` | `xbox`/`x360`/`pc` · `x86`/`ppc` |
| `symbols` | number of named functions in the file |
| `n_map` / `n_exact` / `n_fuzzy` | symbol count by provenance tier |

## `symbols/<game>/<sha256>.jsonl`

One file per binary. **Line 1 is a metadata header**; every subsequent line is one
named function.

Header:
```json
{"sha256":"...","md5":"...","byte_size":123,"game":"halo_3","platform":"x360",
 "arch":"ppc","build_tag":"...","date":"2007-03-08","symbol_count":673,
 "tiers":{"map":600,"exact":70,"fuzzy":3},"note":"offsets are absolute VAs; names are MSVC-mangled"}
```

Symbol lines:
```json
{"off":"0x82218600","name":"?set_tessellation_mode@c_rasterizer_states@@SAX...@Z","lib":"graphicslib:rasterizer_states.obj","tier":"exact"}
```

| field | meaning |
|---|---|
| `off` | function's absolute virtual address (hex string) |
| `name` | MSVC-mangled symbol name. Demangle for a readable `class::method(args)`. |
| `lib` | originating `lib:object.obj` from the linker map (e.g. `ailib:actor_types.obj`) — tells you the engine module. May be absent on fuzzy entries. |
| `tier` | `map` / `exact` / `fuzzy` — provenance/confidence (see README). |

Notes:
- Offsets are **absolute VAs**, matching the addresses IDA/Ghidra show for a binary
  loaded at its preferred base (0x82000000 for Xbox 360 titles).
- **Every** symbol the maps carry is included — Bungie/343 engine code plus
  statically-linked libraries (Havok, C-runtime, Bink). Use the `lib` field to
  filter: game modules look like `ailib:` / `objectslib:` / `graphicslib:`, while
  libraries look like `hkbase:` / `LIBCMT:` / `binkw:`. (Import slots and read-only
  string constants are excluded.)
- A binary with no recoverable names is omitted entirely.
