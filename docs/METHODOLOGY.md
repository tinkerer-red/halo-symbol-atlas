# Methodology

The dataset is built from static analysis of the binaries plus MSVC linker map
files. No copyrighted code or assets are included — every entry is an offset and a
symbol name.

## 1. Ground-truth names from `.map` files

Some Halo builds shipped or leaked with their MSVC linker **`.map`** file — a text
table mapping every function's address to its symbol and originating
`lib:object.obj`. We parse these (auto-detecting each map's CODE sections, since
the section layout varies by title/era) and keep **every** code symbol — Bungie/343
engine libraries (`blamlib`, `ailib`, `objectslib`, `graphicslib`, `corelib`,
`baselib`, `networkinglib`, …) *and* the statically-linked libraries compiled into
the binary (Havok, Bink, the C runtime). The `lib:object` column is preserved on
every entry so consumers can filter to game code if they wish. (Only import slots
and read-only string constants are dropped.)

Maps were available for a subset of builds: most Halo 4 builds, several Halo 3 and
Reach builds. Each map is matched to its exact corpus binary by **address overlap**
(the correct build overlaps 85–98%), cross-checked against the build's date and
cache variant so a map is never applied to a neighboring build.

## 2. Propagation across builds and games

Independently, all 278 builds were disassembled and every function hashed on
several lanes (raw bytes, basic-block multiset, decompiler pseudocode, AST). Byte-
or structure-identical functions form **equivalence classes** (see the sibling
analysis). A name proven on one build's function propagates to every function in
its class — so a build that never had a `.map` still gets named, and names cross
between games that share engine code (Halo 4 → H2A / HCEA / ODST).

Propagation tiers:

- **`map`** — the name is from that binary's own linker map.
- **`exact`** — the function is in an equivalence class containing a `map`-named
  function; it is byte/structure-identical to it.
- **`fuzzy`** — the function had no exact twin, but an on-disk n-gram search found a
  ≥0.905-similar, rank-1, unambiguous match to a named function, and no conflicting
  match. Lowest confidence; tagged so you can treat it with care.

When an equivalence class contains two different map names (a function renamed
across versions, or a rare structural false-merge), the majority name wins and the
case is counted as a conflict (~0.8% of named classes).

## 3. What this does not cover

- **Cross-architecture builds.** Halo Online (ElDorado) and the original-Xbox Halo
  1/2 are x86 recompiles of code whose maps are x360 PPC. Byte/instruction identity
  cannot bridge different instruction sets, so almost nothing propagates to them.
  Naming those requires architecture-independent matching (decompiled-pseudocode
  similarity or import-fingerprint / call-graph alignment) — a separate future
  layer.
- **Demangling.** Names are kept in MSVC-mangled form (canonical, unambiguous, and
  what IDA/Ghidra expect); demangle them for readable signatures.
- **Types / structs / args beyond the mangled signature.** The mangled name encodes
  the parameter types; full struct/tag schemas are not part of this release.
