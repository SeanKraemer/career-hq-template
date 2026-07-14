% resume.cls — career-hq resume/cover-letter class
% Source of truth: resume/resume.cls (copies elsewhere are snapshots).
% Compile with: tectonic resume.tex
%
% Design constraints: single column, ATS-friendly (no tables/multicol for
% content, no icon fonts, real selectable text), tectonic-bundle-safe
% packages only, dense enough for a one-page resume at 10pt.

\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{resume}[2026/06/10 career-hq resume class]
\LoadClass[10pt]{article}

% fontspec (tectonic = XeTeX) with f-ligatures disabled: with T1/lmodern,
% pdftotext extracts "Office"/"profit" as "Oﬃce"/"proﬁt" (U+FB01-style glyphs),
% which naive ATS keyword matchers fail on. TeX ligatures (-- ---) stay on.
\RequirePackage{fontspec}
\setmainfont{lmroman10-regular.otf}[
  BoldFont=lmroman10-bold.otf,
  ItalicFont=lmroman10-italic.otf,
  BoldItalicFont=lmroman10-bolditalic.otf,
  SmallCapsFont=lmromancaps10-regular.otf,
  Ligatures={TeX, NoCommon}]
\RequirePackage[top=0.45in, bottom=0.45in, left=0.6in, right=0.6in]{geometry}
\RequirePackage{enumitem}
\RequirePackage{titlesec}
\RequirePackage{microtype}
% hyperref is preloaded here with hidelinks — in documents use \hypersetup{...},
% never \usepackage{hyperref} (option clash).
\RequirePackage[hidelinks]{hyperref}
% pdfauthor/pdftitle are set per-document via \hypersetup{...} in the .tex files.

\pagestyle{empty}
\setlength{\parindent}{0pt}
\raggedbottom

% Sections: large small-caps with a full-width rule underneath
\titleformat{\section}{\large\scshape}{}{0pt}{}[\vspace{-7pt}\rule{\textwidth}{0.4pt}]
\titlespacing*{\section}{0pt}{6pt}{3pt}

% --- Header ----------------------------------------------------------------
% \resumeheader{Name}{City}{Phone}{Email}{LinkedIn}{GitHub}
% LinkedIn/GitHub are bare domains (linkedin.com/in/...) so ATS parsers read
% them as text; hyperref makes them clickable.
\newcommand{\resumeheader}[6]{%
  \begin{center}
    {\Huge\bfseries #1}\\[3pt]
    {\small #2 \;|\; #3 \;|\; \href{mailto:#4}{#4} \;|\; \href{https://#5}{#5} \;|\; \href{https://#6}{#6}}%
  \end{center}\vspace{-8pt}}

% --- Experience / education ------------------------------------------------
% \resumeentry{Org}{Location} — employer or school line
\newcommand{\resumeentry}[2]{%
  \vspace{4pt}{\textbf{#1} \hfill #2\par}}

% \resumesubentry{Title}{Dates} — role line under an employer
\newcommand{\resumesubentry}[2]{%
  \vspace{2pt}{\textit{#1} \hfill \textit{#2}\par}}

% \edentry{Degree}{Detail}{Dates} — degree line; Detail (e.g. GPA) may be empty
\newcommand{\edentry}[3]{%
  \vspace{1pt}{\textit{#1}\if\relax\detokenize{#2}\relax\else{ --- #2}\fi \hfill #3\par}}

% --- Projects / skills -----------------------------------------------------
% \project{Name}{Stack}{URL} — URL is a bare domain path
\newcommand{\project}[3]{%
  \vspace{4pt}{\textbf{#1} \,$|$\, \textit{#2} \hfill \href{https://#3}{#3}\par}}

% \skillline{Category}{Items}
\newcommand{\skillline}[2]{{\textbf{#1:} #2\par}\vspace{1pt}}

% Tight bullet list
\newenvironment{bullets}
  {\begin{itemize}[leftmargin=0.18in, itemsep=1pt, parsep=0pt, topsep=2pt, label=\textbullet]}
  {\end{itemize}}

% --- Cover letter ----------------------------------------------------------
% Call \letterstyle after \begin{document} in cover letters ONLY — it loosens
% paragraph spacing, which would break the resume's tight layout.
\newcommand{\letterstyle}{\setlength{\parskip}{8pt}}
% \letterdateline{Date}, \letterrecipient{lines}, \lettersignoff{Name}
\newcommand{\letterdateline}[1]{\vspace{10pt}{#1\par}\vspace{10pt}}
\newcommand{\letterrecipient}[1]{{#1\par}\vspace{14pt}}
\newcommand{\lettersignoff}[1]{\vspace{14pt}{Best regards,\\[18pt]#1\par}}
