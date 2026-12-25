#!/usr/bin/env python3
"""Build the descriptive comparison manuscript, without model API calls."""

import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def keep_profile_table_together(latex):
    pattern = r"\\begin\{longtable\}\[\]\{(.*?)\}\n\\caption\{(.*?)\}\\tabularnewline(.*?)\\endfirsthead.*?\\endlastfoot(.*?)\\end\{longtable\}"

    def render(match):
        return (r"\begin{table}[t]" + "\n" + r"\centering\footnotesize" + "\n"
                + r"\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.2}" + "\n"
                + r"\caption{" + match[2] + "}\n" + r"\begin{tabular}{" + match[1] + "}\n"
                + match[3] + match[4] + "\n" + r"\bottomrule\end{tabular}" + "\n" + r"\end{table}")

    return re.sub(pattern, render, latex, flags=re.S)


def convert(text):
    latex = subprocess.run(
        ["pandoc", "--from=markdown+tex_math_dollars+raw_tex", "--to=latex", "--ascii", "--shift-heading-level-by=-1"],
        input=text, text=True, capture_output=True, check=True, cwd=ROOT,
    ).stdout.strip()
    latex = latex.replace(r"{\def\LTcaptype{none} % do not increment counter", "{")
    # Keep charts at source paragraph boundaries and the quoted prompt intact.
    latex = latex.replace(r"\begin{figure}", r"\begin{figure}[H]")
    return keep_profile_table_together(latex)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--compile", action="store_true")
    args = parser.parse_args()
    source = (ROOT / "ipip50_comparison.md").read_text()
    title = re.search(r"^# (.+)$", source, re.M)[1]
    status_match = re.search(r"\*\*Draft status\.\*\* (.+)", source)
    status = status_match[1] if status_match else None
    abstract = re.search(r"## Abstract\n\n(.*?)\n\n_\*\*Keywords", source, re.S)[1]
    keywords = re.search(r"_\*\*Keywords\*\*_: (.+)", source)[1]
    body, refs = source.split("## 1. Introduction", 1)[1].split("## References", 1)
    body = "## 1. Introduction" + body
    for start in ("Each attempt presented",):
        body = re.sub(r"(?m)^(" + re.escape(start) + r"[^\n]+)$", r"\\begin{samepage}\n\n\1\n\n\\end{samepage}", body)
    body = body.replace("## 5. Discussion", "\\FloatBarrier\n\n## 5. Discussion")
    body = re.sub(r"^(#{2,3}) \d+(?:\.\d+)?\.? ", r"\1 ", body, flags=re.M)
    body = re.sub(r"\*\*Table \d+\. (.*?)\*\*\n\n", r"Table: \1\n\n", body)
    body = re.sub(r"\[(\d+(?:,\s*\d+)*)\]", lambda m: r"\cite{" + ",".join("ref" + n.strip() for n in m[1].split(",")) + "}", body)
    references = []
    for entry in re.finditer(r"^(\d+)\. (.*?)(?=\n\n\d+\. |\Z)", refs.strip(), re.S | re.M):
        references.append(r"\bibitem{ref" + entry[1] + "}\n" + convert(entry[2]))
    assert references, "The manuscript must contain references"
    document = r"""\documentclass{article}
\usepackage{../agent-infrastructure-stack/iclr2024_conference,times}
\usepackage[T1]{fontenc}
\usepackage{amsmath,booktabs,longtable,array,calc}
\usepackage{graphicx,float}
\usepackage{placeins}
\providecommand{\pandocbounded}[1]{#1}
\usepackage{hyperref,microtype,caption,etoolbox,url}
\setcitestyle{numbers,square}
\iclrfinalcopy
\AtBeginEnvironment{longtable}{\footnotesize}
\setlength{\emergencystretch}{2em}
\hyphenpenalty=5000
\tolerance=1000
\title{""" + title + r"""}
\author{Vedang Ratan Vatsa \\ \texttt{vedangvats@gmail.com}}
\begin{document}
\raggedbottom
\maketitle
\lhead{\small LLM Personality: IPIP-50 comparison}
"""
    if status:
        document += "\\begin{quote}\\small\\textbf{Draft status.} " + convert(status) + "\n\\end{quote}\n"
    document += "\\begin{abstract}\n"
    document += convert(abstract) + "\n\\end{abstract}\n\\noindent\\textit{Keywords: " + convert(keywords) + "}\n\n"
    document += convert(body) + "\n\n\\par\\medskip\\noindent\\begin{minipage}{\\linewidth}\n\\small\n\\begin{thebibliography}{" + str(len(references)) + "}\n\\raggedright\n"
    document += "\n\n".join(references) + "\n\\end{thebibliography}\n\\end{minipage}\n\\end{document}\n"
    (ROOT / "template.tex").write_text(document)
    print(f"Generated empirical comparison draft with {len(references)} references")
    if args.compile:
        subprocess.run(["tectonic", "--keep-logs", "template.tex"], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
