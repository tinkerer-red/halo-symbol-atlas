# Apply a Halo Symbol Atlas file in Ghidra (Script Manager > run this).
# Prompts for the <sha256>.jsonl file. Names are MSVC-mangled; enable the
# "Demangler" analyzer (or Demangle All) afterward for readable signatures.
# @category Halo
import json
from ghidra.program.model.symbol import SourceType

f = askFile("Halo Symbol Atlas file", "Open")
applied = 0
st = currentProgram.getSymbolTable()
fm = currentProgram.getFunctionManager()
af = currentProgram.getAddressFactory().getDefaultAddressSpace()
with open(f.getAbsolutePath()) as fh:
    header = json.loads(fh.readline())
    for line in fh:
        r = json.loads(line)
        addr = af.getAddress(int(r["off"], 16))
        func = fm.getFunctionAt(addr)
        if func is None:
            func = createFunction(addr, None)
        try:
            if func is not None:
                func.setName(r["name"], SourceType.IMPORTED)
            else:
                createLabel(addr, r["name"], True, SourceType.IMPORTED)
            applied += 1
        except Exception as e:
            pass
print("Halo Symbol Atlas: applied %d names (%s / %s)"
      % (applied, header.get("game"), header.get("build_tag")))
