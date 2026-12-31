#!/usr/bin/env python3
"""Build the ALL-10 manuscript with vector PDF figures and guide-compliant layout."""

import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def keep_profile_table_together(latex):
    pattern = r"\\begin\{longtable\}\[\]\{(.*?)\}\n\\caption\{(.*?)\}\\tabularnewline(.*?)\\endfirsthead.*?\\endlastfoot(.*?)\\end\{longtable\}"

    def render(match):
        columns = match[1]
        caption = match[2]
        if caption.startswith("Main comparison by repeat-count"):
            columns = r"@{\extracolsep{\fill}}lrrrrl@{}"
            header = (
                "\\toprule\n"
                "Assessment & & Attempts per & & Usable & Prompt or \\\\\n"
                "setting & Models & model & Total attempts & responses & JSON mode \\\\\n"
                "\\midrule\n"
            )
            return (
                r"\begin{table}[htbp]" + "\n"
                + r"\centering\footnotesize" + "\n"
                + r"\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.18}" + "\n"
                + r"\begin{tabular*}{\linewidth}{" + columns + "}\n"
                + header + match[4] + "\n" + r"\bottomrule\end{tabular*}" + "\n"
                + r"\caption{" + caption + "}\n" + r"\end{table}"
            )
        elif caption.startswith("Distribution of eligible model means"):
            columns = r"@{\extracolsep{\fill}}lrcrrrrr@{}"
            header = (
                "\\toprule\n"
                "Domain & Models & Keying (+/$-$) & Median & Q1 to Q3 & Range & Median SD & Ceiling (5.00) \\\\\n"
                "\\midrule\n"
            )
            return (
                r"\begin{table}[htbp]" + "\n"
                + r"\centering\footnotesize" + "\n"
                + r"\setlength{\tabcolsep}{2.2pt}\renewcommand{\arraystretch}{1.18}" + "\n"
                + r"\begin{tabular*}{\linewidth}{" + columns + "}\n"
                + header + match[4] + "\n" + r"\bottomrule\end{tabular*}" + "\n"
                + r"\caption{" + caption + "}\n" + r"\end{table}"
            )
        elif caption.startswith("Approaches to measuring personality"):
            columns = (
                r"@{}>{\raggedright\arraybackslash}p{0.22\linewidth}"
                r">{\raggedright\arraybackslash}p{0.42\linewidth}"
                r">{\raggedright\arraybackslash}p{\dimexpr0.36\linewidth-4\tabcolsep\relax}@{}"
            )
        elif caption.startswith("Examples of stable and unstable"):
            columns = (
                r"@{}>{\raggedright\arraybackslash}p{\dimexpr0.37\linewidth-10\tabcolsep\relax}"
                r">{\raggedright\arraybackslash}p{0.21\linewidth}"
                r">{\raggedleft\arraybackslash}p{0.11\linewidth}"
                r">{\raggedleft\arraybackslash}p{0.10\linewidth}"
                r">{\raggedleft\arraybackslash}p{0.12\linewidth}"
                r">{\raggedleft\arraybackslash}p{0.09\linewidth}@{}"
            )
            header = (
                "\\toprule\n"
                "Models compared (first / second) & Trait & Mean diff. & Pairs & Reversed & Tied \\\\\n"
                "\\midrule\n"
            )
            return (
                r"\begin{table}[htbp]" + "\n"
                + r"\centering\footnotesize" + "\n"
                + r"\setlength{\tabcolsep}{3.5pt}\renewcommand{\arraystretch}{1.18}" + "\n"
                + r"\begin{tabular}{" + columns + "}\n"
                + header + match[4] + "\n" + r"\bottomrule\end{tabular}" + "\n"
                + r"\caption{" + caption + "}\n" + r"\end{table}"
            )
        elif caption.startswith("Observed raw item agreement"):
            columns = (
                r"@{}>{\raggedright\arraybackslash}p{0.21\linewidth}"
                r">{\raggedleft\arraybackslash}p{0.06\linewidth}"
                r">{\raggedleft\arraybackslash}p{0.09\linewidth}"
                r">{\raggedleft\arraybackslash}p{0.09\linewidth}"
                r">{\raggedleft\arraybackslash}p{0.09\linewidth}"
                r">{\raggedleft\arraybackslash}p{0.09\linewidth}"
                r">{\raggedright\arraybackslash}p{\dimexpr0.37\linewidth-12\tabcolsep\relax}@{}"
            )
            header = (
                "\\toprule\n"
                "Configuration & Runs & $P_o$ & $P_e$ & $\\kappa$ & $\\kappa_w$ & Notable pattern \\\\\n"
                "\\midrule\n"
            )
            return (
                r"\begin{table}[htbp]" + "\n"
                + r"\centering\footnotesize" + "\n"
                + r"\setlength{\tabcolsep}{3.5pt}\renewcommand{\arraystretch}{1.18}" + "\n"
                + r"\begin{tabular}{" + columns + "}\n"
                + header + match[4] + "\n" + r"\bottomrule\end{tabular}" + "\n"
                + r"\caption{" + caption + "}\n" + r"\end{table}"
            )
        elif caption.startswith("Complete-profile means"):
            columns = (
                r"@{}>{\raggedright\arraybackslash}p{\dimexpr0.24\linewidth-2\tabcolsep\relax}"
                r">{\raggedleft\arraybackslash}p{0.05\linewidth}"
                r">{\raggedleft\arraybackslash}p{\dimexpr0.102\linewidth-2\tabcolsep\relax}"
                r">{\raggedleft\arraybackslash}p{\dimexpr0.102\linewidth-2\tabcolsep\relax}"
                r">{\raggedleft\arraybackslash}p{\dimexpr0.102\linewidth-2\tabcolsep\relax}"
                r">{\raggedleft\arraybackslash}p{\dimexpr0.102\linewidth-2\tabcolsep\relax}"
                r">{\raggedleft\arraybackslash}p{\dimexpr0.102\linewidth-2\tabcolsep\relax}"
                r">{\raggedleft\arraybackslash}p{\dimexpr0.068\linewidth-2\tabcolsep\relax}"
                r">{\raggedleft\arraybackslash}p{\dimexpr0.060\linewidth-2\tabcolsep\relax}"
                r">{\raggedleft\arraybackslash}p{\dimexpr0.072\linewidth-2\tabcolsep\relax}@{}"
            )
            header = (
                "\\toprule\n"
                "Configuration & Runs & E & A & C & ES & I & $P_o$ & $\\kappa$ & ERS \\\\\n"
                "\\midrule\n"
            )
            return (
                r"\begin{table}[htbp]" + "\n"
                + r"\centering\scriptsize" + "\n"
                + r"\setlength{\tabcolsep}{2.0pt}\renewcommand{\arraystretch}{1.15}" + "\n"
                + r"\begin{tabular}{" + columns + "}\n"
                + header + match[4] + "\n" + r"\bottomrule\end{tabular}" + "\n"
                + r"\caption{" + caption + "}\n" + r"\end{table}"
            )
        return (
            r"\begin{table}[htbp]" + "\n"
            + r"\centering\footnotesize" + "\n"
            + r"\setlength{\tabcolsep}{3.5pt}\renewcommand{\arraystretch}{1.18}" + "\n"
            + r"\begin{tabular}{" + columns + "}\n"
            + match[3] + match[4] + "\n" + r"\bottomrule\end{tabular}" + "\n"
            + r"\caption{" + caption + "}\n" + r"\end{table}"
        )

    return re.sub(pattern, render, latex, flags=re.S)


def convert(text):
    latex = subprocess.run(
        ["pandoc", "--from=markdown+tex_math_dollars+raw_tex", "--to=latex", "--ascii", "--shift-heading-level-by=-1"],
        input=text, text=True, capture_output=True, check=True, cwd=ROOT,
    ).stdout.strip()
    latex = latex.replace(r"{\def\LTcaptype{none} % do not increment counter", "{")
    latex = latex.replace(r"\begin{figure}", r"\begin{figure}[htbp]")
    return keep_profile_table_together(latex)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--compile", action="store_true")
    args = parser.parse_args()
    source = (ROOT / "ipip50_comparison.md").read_text()
    title = re.search(r"^# (.+)$", source, re.M)[1]
    abstract = re.search(r"## Abstract\n\n(.*?)\n\n_\*\*Keywords", source, re.S)[1]
    keywords = re.search(r"_\*\*Keywords\*\*_: (.+)", source)[1]
    body, refs = source.split("## 1. Introduction", 1)[1].split("## References", 1)
    body = "## 1. Introduction" + body
    body = re.sub(r"^(#{2,3}) \d+(?:\.\d+)?\.? ", r"\1 ", body, flags=re.M)
    body = re.sub(r"\*\*Table \d+\. (.*?)\*\*\n\n", r"Table: \1\n\n", body)
    body = re.sub(r"\[(\d+(?:,\s*\d+)*)\]", lambda m: r"\cite{" + ",".join("ref" + n.strip() for n in m[1].split(",")) + "}", body)
    body = body.replace("## Appendix A. Model Coverage {-}", "\\clearpage\n\n\\section*{\\Large Appendix}\n\\addcontentsline{toc}{section}{Appendix}\n\n## Model Coverage {-}")
    body = body.replace("## Data and Disclosure {-}", "\\FloatBarrier\n\n## Data and Disclosure {-}")
    references = []
    for entry in re.finditer(r"^(\d+)\. (.*?)(?=\n\n\d+\. |\Z)", refs.strip(), re.S | re.M):
        references.append(r"\bibitem{ref" + entry[1] + "}\n" + convert(entry[2]))
    assert references, "The manuscript must contain references"

    document = r"""\documentclass{article}
\usepackage{../agent-infrastructure-stack/iclr2024_conference,times}
\usepackage[T1]{fontenc}
\usepackage{amsmath,booktabs,longtable,array,calc,xcolor}
\usepackage{graphicx,float}
\usepackage{placeins}
\providecommand{\pandocbounded}[1]{#1}
\usepackage{microtype,caption,etoolbox,url}
\definecolor{citecolor}{HTML}{0071BC}
\definecolor{linkcolor}{HTML}{ED1C24}
\usepackage[pagebackref=false,breaklinks=true,colorlinks,citecolor=citecolor,linkcolor=linkcolor,urlcolor=citecolor,bookmarks=false]{hyperref}
\def\UrlBreaks{\do\/\do-}
\captionsetup{font=footnotesize,labelfont=bf,skip=6pt}
\setcitestyle{numbers,square}
\iclrfinalcopy
\AtBeginEnvironment{longtable}{\footnotesize}
\setlength{\emergencystretch}{3em}
\setlength{\parskip}{0.40em}
\hyphenpenalty=100
\tolerance=3000
\clubpenalty=10000
\widowpenalty=10000
\title{""" + title + r"""}
\author{Vedang Ratan Vatsa \\ \normalfont\href{https://veda.ng}{veda.ng}}
\hypersetup{pdftitle={""" + title + r"""},pdfauthor={Vedang Ratan Vatsa}}
\begin{document}
\raggedbottom
\maketitle
\pagestyle{plain}
\begin{abstract}
\raggedright
""" + convert(abstract) + "\n\\end{abstract}\n\\noindent\\textit{Keywords: " + convert(keywords) + "}\n\n"
    body_latex = convert(body)
    body_latex = body_latex.replace("Intellect/Imagination", "Intellect/\\allowbreak{}Imagination")
    # Render Related Work topic titles nicely without harsh formatting
    body_latex = body_latex.replace("\\section{Model Coverage}", "\\subsection*{A.1 Full Model Coverage}")
    body_latex = body_latex.replace("\\section{Data and Disclosure}", "\\subsection*{A.2 Data and Disclosure}")
    document += body_latex + "\n\n\\FloatBarrier\n\\small\n\\begin{thebibliography}{" + str(len(references)) + "}\n\\setlength{\\itemsep}{0pt}\\setlength{\\parsep}{0pt}\\setlength{\\parskip}{0pt}\n\\raggedright\n"
    document += "\n\n".join(references) + "\n\\end{thebibliography}\n\\end{document}\n"

    (ROOT / "template.tex").write_text(document)
    (ROOT / "main.tex").write_text(document)
    print(f"Generated ALL-10 manuscript (template.tex + main.tex) with {len(references)} references")
    if args.compile:
        subprocess.run(["tectonic", "--keep-logs", "template.tex"], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
