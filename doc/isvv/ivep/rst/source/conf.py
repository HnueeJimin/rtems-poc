# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
#
import os
#import sys
# sys.path.insert(0, os.path.abspath('.'))

HEADER_LOGO_SCALE = str(0.30)  #varies with number of logos

if os.path.isdir(os.path.abspath('header_logos')):
    pass
else:
    os.mkdir(os.path.abspath('header_logos'))


# -- Project information -----------------------------------------------------

project = 'RTEMS SMP ISVV - Independent Verification Plan'
copyright = '2023 Critical Software'
author = 'Critical Software'
contract_num = '4000136288/21/NL/AR'

# The full version, including alpha/beta/rc tags
release = '2'


# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
]

# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = []


# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = 'alabaster'

# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ['_static']

latex_engine = 'pdflatex'

numfig = True

#numfig_secnum_depth = 0,

latex_elements = {

    'figure_align': 'H',

    'passoptionstopackages': r'\PassOptionsToPackage{nobottomtitles*}{titlesec}',
    
    # The paper size ('letterpaper' or 'a4paper').
    #
    'papersize': 'a4paper',

    # The font size ('10pt', '11pt' or '12pt').
    #
    # 'pointsize': '10pt',

    'tableofcontents' : r'''
    \newpage
    \tableofcontents
    \newpage
    \listoffigures
    \listoftables
    \newpage
    ''',

    'maketitle': r'''
    \newpage
    \includepdf[fitpaper=true, pages=-]{''' + os.path.abspath('report-cover.pdf') + r'''}
    \newgeometry{textwidth=466pt,textheight=674pt}
    \setlength{\voffset}{-30pt} 
    ''',

    'extraclassoptions': 'openany,oneside',




###################################################################################
################################  Preamble  #######################################
###################################################################################
    # Additional stuff for the LaTeX preamble.
    #
    'preamble': r"""
    \usepackage[numbered]{bookmark}
    \usepackage{pdfpages}
    \usepackage{longtable}
    \usepackage{booktabs}
    \usepackage{array}
    \usepackage{float}
    %%\usepackage{sphinx}
    \usepackage{geometry}
    \usepackage{colortbl}
    \usepackage{tabulary}
    \usepackage{fancyhdr}
    \usepackage{hyperref}
    \definecolor{sphinxcolortableheader}{rgb}{0.126,0.263,0.361}
    \protected\def\sphinxstyletheadfamily {\color{sphinxcolortableheader}\sffamily\bfseries}
    \usepackage{graphicx}
    \usepackage{setspace}
    \usepackage{caption}
    \usepackage{subcaption}
    \usepackage{titlesec}
    %%\usepackage[titles]{tocloft}
    %%\setlength{\cftbeforechapskip}{2mm}
    %%\tocloftpagestyle{fancy}
    %%\addtocontents{toc}{\protect\enlargethispage{35mm}}
    \setstretch{1.3}    
    \setlength{\tabcolsep}{6pt}
    \usepackage{stackengine}
    \usepackage{pdflscape}
    \usepackage[utf8]{inputenc}
    %%\setlength{\voffset}{-30pt} 
    %%\setlength{\footskip}{0pt}
    %%\let\oldhref\href
    %%\renewcommand{\href}[2]{\oldhref{#1}{\bfseries#2}}

    %%\usepackage[tocindentauto]{tocstyle}
    %%\usetocstyle{KOMAlike} %the previous line resets it

    \usepackage{tocbasic}
    \DeclareTOCStyleEntry[%
    entryformat=\bfseries\textsf,
    pagenumberformat=\bfseries\textsf,
    ]{tocline}{chapter}
    \DeclareTOCStyleEntries[
    pagenumberbox=\hbox,
    dynnumwidth
    ]{tocline}{%
    chapter,section,subsection,subsubsection,paragraph,subparagraph,%
    figure,table
    }


    %%\addto\captionsenglish{\renewcommand{\contentsname}{Table of contents}}
    \addto\captionsenglish{\renewcommand{\listfigurename}{List of figures}}
    \addto\captionsenglish{\renewcommand{\listtablename}{List of tables}}
    

    %\pagestyle{fancy}
    \fancyhf{}
    \fancypagestyle{normal}{
        \setlength{\headheight}{47pt}
        \renewcommand\appendixname{Annex}
        \rhead{\sffamily\bfseries\tiny{ESA Contract No. """ + contract_num + r"""}}
        \lhead{\small\sffamily\bfseries{""" + project + r""" \\ \tiny{Issue """ + release + r"""}}}
        \lfoot{\sffamily\bfseries{""" + copyright + r"""}}
        \rfoot{\sffamily\bfseries{\thepage}}
        \renewcommand{\headrulewidth}{0.5pt}
        \renewcommand{\footrulewidth}{0.5pt}
        \chead{
            \parbox{\textwidth}{
            \begin{figure}[H]
            \resizebox{\textwidth}{!}{
                """
}


number_files = len(os.listdir(os.path.abspath('header_logos')))
if number_files > 0:
    len_ratio = round(1/number_files,2)
for filename in os.listdir(os.path.abspath('header_logos')):
    latex_elements['preamble'] += r"""\begin{subfigure}{""" + str(len_ratio) + r"""\textwidth}
                \centering
                \includegraphics[width=""" + HEADER_LOGO_SCALE + r"""\linewidth]{ """ + os.path.abspath(f'header_logos/{filename}') + r"""}
            \end{subfigure}"""
            

latex_elements['preamble'] += r"""}\end{figure}
\addtocounter{figure}{-1}}
    }
    }

    %%to change the header and footer on the new chapter page
    \fancypagestyle{plain}{
        \setlength{\headheight}{47pt}
        \renewcommand\appendixname{Annex}
        \rhead{\sffamily\bfseries\tiny{ESA Contract No. """ + contract_num + r"""}}
        \lhead{\small\sffamily\bfseries{""" + project + r""" \\ \tiny{Issue """ + release + r"""}}}
        \lfoot{\sffamily\bfseries{""" + copyright + r"""}}
        \rfoot{\sffamily\bfseries{\thepage}}
        \renewcommand{\headrulewidth}{0.5pt}
        \renewcommand{\footrulewidth}{0.5pt}
        \chead{
            \parbox{\textwidth}{
            \begin{figure}[H]
            \resizebox{\textwidth}{!}{
                """



for filename in os.listdir(os.path.abspath('header_logos')):
    latex_elements['preamble'] += r"""\begin{subfigure}{""" + str(len_ratio) + r"""\textwidth}
                \centering
                \includegraphics[width=""" + HEADER_LOGO_SCALE + r"""\linewidth]{ """ + os.path.abspath(f'header_logos/{filename}') + r"""}
            \end{subfigure}"""
            
latex_elements['preamble'] += r"""}\end{figure}
\addtocounter{figure}{-1}}
        }
    }

    """

