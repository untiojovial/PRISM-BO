"""Builds the Robotics and Autonomous Systems (Elsevier) version of the manuscript.

The IEEE manuscript ``paper/main.tex`` stays the single source of the text: this
script copies its body into the ``elsarticle`` class, replaces the IEEE front
matter and end matter with the items Elsevier asks for (highlights, keywords,
declarations), and writes ``paper/ras/ras.tex``. Build with

    python paper/ras/make.py && (cd paper/ras && latexmk -pdf ras.tex)

The figures, tables and bibliography are read from ``paper/`` (see ``latexmkrc``).
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "main.tex"

AUTHOR = "Eduardo P\\'erez Gonz\\'alez"
EMAIL = "eduperez2000g@gmail.com"
REPOSITORY = "https://github.com/untiojovial/PRISM-BO"

KEYWORDS = ["Visual SLAM", "Benchmarking", "Parameter tuning", "Competitive analysis",
            "Explorable uncertainty", "Preregistration", "Nondeterminism"]

HIGHLIGHTS = [
    "Exact early stopping of replay audits that compare two SLAM configurations",
    "Cheapest certificate is a threshold cut; cheapest refutation, a matching",
    "Competitive bounds for online audits, the main ones machine-checked in Lean",
    "Two preregistered ORB-SLAM3 studies confirm the saving in replay cost",
    "Safety not confirmed: harm arose where run-to-run noise exceeded tolerance",
]

METHODS_AI = r"""
\paragraph*{Software and AI assistance} The experiment drivers, the analyses,
the tests and the Lean~4 formalization were written, and the experiments run,
with an AI system (Claude, by Anthropic, used through the Claude Code tool) under
the author's direction. All of them are public with the sealed records, and
every number in this article is generated from those records by that code.

"""

END_MATTER = r"""
\section*{CRediT authorship contribution statement}
\textbf{Eduardo P\'erez Gonz\'alez:} Conceptualization, Project administration,
Supervision, Validation, Writing -- review \& editing.

\section*{Declaration of competing interest}
The author declares no known competing financial interests or personal
relationships that could have appeared to influence the work reported in this
paper.

\section*{Funding}
This research did not receive any specific grant from funding agencies in the
public, commercial, or not-for-profit sectors.

\section*{Data availability}
Code, sealed records, tests and the Lean formalization are public under
GPL-3.0-or-later at \url{REPOSITORY}. The registrations of the two studies are
at \url{https://osf.io/49v8u} (Study~1) and \url{https://osf.io/zu6g3}
(Study~2). KITTI, TUM RGB-D and EuRoC MAV images and reference trajectories are
available from their publishers and are not redistributed.

\section*{Declaration of generative AI and AI-assisted technologies in the manuscript preparation process}
During the preparation of this work the author used Claude (Anthropic),
through the Claude Code tool, in order to design and run the experiments, write
the software and the analyses, draft the proofs, and write the text, tables and
figures of all sections of this article. After using this tool, the author
reviewed and edited the content as needed and takes full responsibility for the
content of the publication.

""".replace("REPOSITORY", REPOSITORY)


def body(source):
    """The text from the introduction to the conclusion, with IEEE-only commands removed."""
    start = source.index(r"\section{Introduction}")
    stop = source.index(r"\section*{Acknowledgment}")
    text = source[start:stop]
    text = text.replace(r"\IEEEPARstart{T}{he}", "The")
    # The two wide decision tables of the two-column version are scaled to the single column.
    wide = r"\begin{tabular}{@{}lllrrrrrl@{}}"
    assert text.count(wide) == 2
    text = text.replace(wide, r"\resizebox{\linewidth}{!}{" + wide)
    text = text.replace("\\end{tabular}\n\\end{table*}", "\\end{tabular}}\n\\end{table*}")
    # In one column, floats may sit where they are cited instead of only at page tops.
    for env in ("table", "table*", "figure"):
        text = text.replace("\\begin{%s}[t]" % env, "\\begin{%s}[htbp]" % env)
    marker = r"\section{Study 1: preregistration}"
    assert text.count(marker) == 1
    return text.replace(marker, METHODS_AI + marker)


def preamble(source):
    """Packages, theorem environments and macros of the IEEE preamble, with paths and natbib adapted."""
    start = source.index(r"\usepackage{amsmath")
    stop = source.index(r"\begin{document}")
    lines = []
    for line in source[start:stop].splitlines():
        if "natbib" in line:
            continue  # elsarticle loads natbib itself
        lines.append(line)
    return "\n".join(lines)


def abstract(source):
    start = source.index(r"\begin{abstract}")
    stop = source.index(r"\end{abstract}") + len(r"\end{abstract}")
    return source[start:stop]


def title(source):
    start = source.index(r"\title{") + len(r"\title{")
    return source[start:source.index("}\n", start)]


def build(source):
    assert all(len(h) <= 85 for h in HIGHLIGHTS) and 3 <= len(HIGHLIGHTS) <= 5
    assert 1 <= len(KEYWORDS) <= 7
    return "\n".join([
        "% Robotics and Autonomous Systems version, generated by paper/ras/make.py from paper/main.tex; do not edit.",
        r"\documentclass[preprint,12pt]{elsarticle}",
        r"\biboptions{sort&compress}",
        preamble(source),
        r"\usepackage{lineno}",
        r"\setlength{\emergencystretch}{3em}",
        r"\journal{Robotics and Autonomous Systems}",
        r"\begin{document}",
        r"\begin{frontmatter}",
        rf"\title{{{title(source)}}}",
        rf"\author{{{AUTHOR}}}",
        rf"\ead{{{EMAIL}}}",
        r"\affiliation{organization={Independent researcher},country={Spain}}",
        abstract(source),
        r"\begin{keyword}",
        " \\sep ".join(KEYWORDS),
        r"\end{keyword}",
        r"\end{frontmatter}",
        r"\linenumbers",
        body(source),
        END_MATTER,
        r"\bibliographystyle{elsarticle-num}",
        r"\bibliography{refs}",
        r"\appendix",
        r"\input{proofs}",
        r"\end{document}",
        "",
    ])


def plain(section):
    """Plain text of one unnumbered end-matter section, for pasting into the submission form."""
    import re
    start = END_MATTER.index("\\section*{" + section + "}")
    text = END_MATTER[start:].split("\n", 1)[1].split("\\section*")[0]
    text = re.sub(r"\\url\{([^}]*)\}", r"\1", text).replace("~", " ").replace("\\'e", "é").replace("\\'a", "á")
    return " ".join(text.split()) + "\n"


def main():
    source = SOURCE.read_text()
    (HERE / "ras.tex").write_text(build(source))
    (HERE / "ai-declaration.txt").write_text(plain(
        "Declaration of generative AI and AI-assisted technologies in the manuscript preparation process"))
    (HERE / "data-availability.txt").write_text(plain("Data availability"))
    (HERE / "highlights.txt").write_text("Highlights\n\n" + "".join(f"- {h}\n" for h in HIGHLIGHTS))
    print(HERE / "ras.tex")


if __name__ == "__main__":
    main()
