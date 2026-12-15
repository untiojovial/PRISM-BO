"""Single self-contained LaTeX file of the Elsevier version, for the submission system.

Inlines every ``\\input`` and ``\\rows`` file and the compiled bibliography
(``ras.bbl``) into ``OUTDIR/manuscript.tex``, then compiles it twice in an empty
folder to check that it needs nothing else. Run after building ``ras.pdf``:

    python paper/ras/make.py && (cd paper/ras && latexmk -pdf ras.tex)
    python paper/ras/bundle.py OUTDIR
"""

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
INCLUDE = re.compile(r"\\(input|rows)\{([^}]+)\}")
# fig-saving.tex loads its coordinates by a macro argument: \savingfigure{test} reads
# generated/testOrb-dots.tex if it exists. The single file inserts them for the one value used.
DOTS = re.compile(r"\\IfFileExists\{generated/#1(\w+)-dots\.tex\}\{\\input\{generated/#1\1-dots\.tex\}\}\{\}")
FIGURE = {"value": None}


def resolve(name):
    for base in (HERE, PAPER):
        for candidate in (base / name, base / f"{name}.tex"):
            if candidate.is_file():
                return candidate
    raise FileNotFoundError(name)


def dots(backend):
    path = PAPER / "generated" / f"{FIGURE['value']}{backend}-dots.tex"
    return path.read_text().rstrip("\n") if path.is_file() else ""


def inline(text, depth=0):
    if depth > 10:
        raise RecursionError("nested inputs too deep")

    def expand(match):
        content = resolve(match.group(2)).read_text().rstrip("\n")
        content = inline(content, depth + 1)
        return content if match.group(1) == "input" else content + " "

    out = []
    for line in text.splitlines(keepends=True):
        if line.lstrip().startswith("%") or r"\newcommand{\rows}" in line:
            out.append(line)  # comments and the definition of \rows stay as they are
        else:
            line = DOTS.sub(lambda m: dots(m.group(1)), line)
            out.append(INCLUDE.sub(expand, line))  # a function replacement is inserted verbatim
    return "".join(out)


def main():
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    text = (HERE / "ras.tex").read_text()
    bbl = (HERE / "ras.bbl").read_text()
    text = text.replace(r"\bibliographystyle{elsarticle-num}" + "\n" + r"\bibliography{refs}", bbl)
    calls = set(re.findall(r"\\savingfigure\{(\w+)\}", text))
    assert len(calls) == 1, f"the single file supports one use of \\savingfigure, found {calls}"
    FIGURE["value"] = calls.pop()
    text = inline(text)
    assert r"\bibliography{" not in text and not INCLUDE.search(
        "\n".join(l for l in text.splitlines() if r"\newcommand{\rows}" not in l and not l.lstrip().startswith("%")))
    target = out / "manuscript.tex"
    target.write_text(text)
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(target, tmp)
        for _ in range(2):
            subprocess.run(["pdflatex", "-interaction=nonstopmode", "manuscript.tex"], cwd=tmp,
                           stdout=subprocess.DEVNULL, check=False)
        log = (Path(tmp) / "manuscript.log").read_text(errors="replace")
        errors = [l for l in log.splitlines() if l.startswith("! ") or "undefined" in l]
        if errors:
            raise SystemExit("standalone build failed: " + "; ".join(errors[:5]))
        pages = subprocess.run(["pdfinfo", "manuscript.pdf"], cwd=tmp, capture_output=True, text=True).stdout
        shutil.copy(Path(tmp) / "manuscript.pdf", out / "manuscript.pdf")
    print(target, [l for l in pages.splitlines() if l.startswith("Pages")][0])


if __name__ == "__main__":
    main()
