"""Restore the text of GUM's 18 Reddit documents, layer by layer.

Stan accepted Reddit's non-commercial terms on 2026-12-18 ("Do you accept Reddit's
non-commercial-use terms ... - yes"), so get_text.py's confirmation prompts are answered Y.

Why a wrapper: upstream get_text.py skips its primary proxy (gucorpling.org) with a
deliberate `raise ConnectionError` and falls back to a mirror on coptic-dictionary.org,
which on 2026-12-18 served a web page instead of data. The primary server served all 137
posts. This removes only that line, in memory (the upstream file is not edited), loads the
module without its __main__ block, and runs each restore call in try/except so one failing
layer cannot stop the rest.

Result on 2026-12-18 at GUM 1d999e5a0327: restored in xml, the four coref formats, the four
RST formats and rst/disrpt (Reddit words 16,769 of 16,770; token and EDU counts unchanged).
Not restored: dep/ and coref/ontogum/conllu (upstream make_text raises IndexError: the text
runs out before the tokens; both folders were reset to the pin with git checkout), rst/gdtb
and const (no change). The DISRPT conllu files carry the full UD parse, so dep/'s gap does not
block the UD-to-EDU work. Run it on a clean clone (git checkout -- . first).

Usage: py -3 5-machinery/scripts/gum_restore_reddit.py <path to gum clone>
"""
import builtins, os, sys, traceback

gum = os.path.abspath(sys.argv[1])
path = os.path.join(gum, "get_text.py")
src = open(path, encoding="utf-8").read()
skip = "\t\t# Try fetching from corpling server\n\t\traise ConnectionError\n"
assert src.count(skip) == 1
src = src.replace(skip, "\t\t# Try fetching from corpling server\n")
os.chdir(gum)
sys.path.insert(0, gum)
sys.argv = [path]
builtins.input = lambda prompt="": (print(prompt + "Y"), "Y")[1]
ns = {"__name__": "gum_get_text", "__file__": path}
exec(compile(src, path, "exec"), ns)
sep = os.sep
d = gum + sep
text_dict = ns["run_fetch"]()
print("posts fetched:", len(text_dict))

results = []
def step(name, fn, *a, **k):
    try:
        r = fn(*a, **k)
        results.append((name, "ok"))
        return r
    except Exception as e:
        results.append((name, f"FAILED: {e.__class__.__name__}: {e}"))
        traceback.print_exc(limit=1)
        return None

mt, mtr, rd = ns["make_text"], ns["make_text_rst"], ns["restore_disrpt"]
r = step("xml", mt, d + "xml" + sep, text_dict, 0, lemma_col=2)
docs2lemmas, docs2tokens = r if r else (None, None)
step("coref/gum/tsv", mt, d + f"coref{sep}gum{sep}tsv{sep}", text_dict, 2, unescape_xml=True)
step("coref/ontogum/tsv", mt, d + f"coref{sep}ontogum{sep}tsv{sep}", text_dict, 2, unescape_xml=True)
step("coref/gum/conll", mt, d + f"coref{sep}gum{sep}conll{sep}", text_dict, 1, unescape_xml=True)
step("coref/ontogum/conll", mt, d + f"coref{sep}ontogum{sep}conll{sep}", text_dict, 1, unescape_xml=True)
step("coref/ontogum/conllu", mt, d + f"coref{sep}ontogum{sep}conllu{sep}", text_dict, 1, unescape_xml=True, docs2lemmas=docs2lemmas, docs2tokens=docs2tokens)
step("dep", mt, d + "dep" + sep, text_dict, 1, unescape_xml=True, docs2lemmas=docs2lemmas, docs2tokens=docs2tokens)
step("rst/rstweb", mtr, d + f"rst{sep}rstweb{sep}", text_dict)
step("rst/dependencies", mtr, d + f"rst{sep}dependencies{sep}", text_dict, unescape_xml=True, extension="rsd", edu_regex=r"^([^\t\n]+\t)([^\t\n]+)(\t[^\n]+)")
step("rst/lisp_binary", mtr, d + f"rst{sep}lisp_binary{sep}", text_dict, unescape_xml=True, extension="dis", edu_regex=r"^([^\n]+text _!)(.*?)(_![^\n]+)")
step("rst/lisp_nary", mtr, d + f"rst{sep}lisp_nary{sep}", text_dict, unescape_xml=True, extension="dis", edu_regex=r"^([^\n]+text _!)(.*?)(_![^\n]+)")
step("rst/disrpt", rd, d + f"rst{sep}disrpt{sep}", text_dict)
step("rst/gdtb/disrpt", rd, d + f"rst{sep}gdtb{sep}disrpt{sep}", text_dict)
step("rst/gdtb/pdtb/raw", ns["make_text_raw"], d + f"rst{sep}gdtb{sep}pdtb{sep}raw{sep}00{sep}", text_dict)
step("const", ns["make_text_const"], d + "const" + sep, text_dict)
print()
for name, res in results:
    print(f"{name:22s} {res}")
