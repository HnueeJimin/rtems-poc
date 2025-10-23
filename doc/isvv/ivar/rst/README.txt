
Context
=======

The verification report is written reStructuredText (http://docutils.sourceforge.net/rst.html) pieces.
It is then processed by Sphinx (http://www.sphinx-doc.org/en/master/index.html) as to generate html, latex and pdf
versions.

For one to update the verification report, one shall edit the corresponding sources within 'source' directory
taking in consideration the reStructuredText (http://docutils.sourceforge.net/docs/user/rst/quickref.html) and
Sphinx (http://www.sphinx-doc.org/en/master/markup/index.html) syntaxes.

Requirements
------------

For one to be able to generate documentation the following is required:

- html and latex:
   - Python 2.7 or Python 3.3+
   - Sphinx (type 'pip install -U sphinx' after having python installed)
         - NOTE: it is possible to install via a python virtual environment (https://www.sphinx-doc.org/en/master/usage/installation.html)

- pdf:
   - texlive-latex-recommended
   - texlive-fonts-recommended
   - texlive-latex-extra
   - texlive-fonts-extra
      - optional, not mandatory, i.e. only if you have space for it
      - recommended for best rendering of special symbols in some manuals

   - To install these run:
        sudo apt-get install texlive-base texlive-latex-recommended \
        texlive-latex-extra texlive-fonts-recommended \
        texlive-latex-base texlive-font-utils

Commands
--------

Commands for generation within methods-handbook folder:

 - make html
 - make latex
 - make pdf
 - make latexpdf

NOTE: Before making any build, do "make clean" first
