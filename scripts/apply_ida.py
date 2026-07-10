# Apply a Halo Symbol Atlas file in IDA.
#   IDA > File > Script file... > apply_ida.py, then pick the <sha256>.jsonl
# Names are MSVC-mangled; IDA demangles them for display automatically.
import json
import ida_kernwin, ida_name, ida_funcs

path = ida_kernwin.ask_file(False, "*.jsonl", "Halo Symbol Atlas file")
if path:
    applied = 0
    with open(path, "r", encoding="utf-8") as f:
        header = json.loads(f.readline())
        for line in f:
            r = json.loads(line)
            ea = int(r["off"], 16)
            # SN_NOWARN keeps it quiet; IDA stores the mangled name and demangles on view
            if ida_name.set_name(ea, r["name"], ida_name.SN_NOWARN | ida_name.SN_FORCE):
                if ida_funcs.get_func(ea) is None:
                    ida_funcs.add_func(ea)
                applied += 1
    print("Halo Symbol Atlas: applied %d names (%s / %s)"
          % (applied, header.get("game"), header.get("build_tag")))
