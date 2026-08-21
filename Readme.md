# Slider

Slider is a program to generate presentations (in the pdf format) from source files based on a markdown like syntax. Internally, Slider uses LaTeX Beamer to generate the output pdf file and thus can, to supplement the markdown syntax, make use of LaTeX formulas (and virtually any other LaTeX command, if necessary).

**Why not use LaTex Beamer directly?** LaTeX syntax is quite verbose. Thus, in making presentations often more boilerplate code than actual content is necessary. That also makes reading and modifying the source difficult. In addition, presentations usually require only a limited number of elements (bullet points, pictures, highlighting) that can be represented in a much more human friendly form.

**Why not use Pandoc to generate LaTex Beamer?** Pandoc lacks many of the additional features that are required to turn Markdown into a viable alternative for making presentation. For example, better control over how pictures are placed, a way to automatically insert appropriate spacing on the slide, possibility to start an enumeration immediately after a line of text, etc.

## Usage

Install slider using

    git clone https://github.com/leinkemmer/slider.git
    cd slider
    sudo python3 setup.py install

Then just run slider on a file (test.md in this case)

    $ slider example.md

If you want to use a bibliography file for citations, append the .bib file as

    $ slider example.md example_bibfile.bib

By navigating to the exaples folder, and running the latter command, the example code in the next section can be compiled. This results in a pdf called example.pdf. In addition, example.tex is generated, which contains the LaTeX code used to build the pdf. This file is overwritten on the next run of 'slider' and we do not have to worry about it (it is mostly there for debugging).

## Syntax example 

The source file starts with providing information for the style and title slide (all entries are optional)

    style: einkemmer
    title:  Some fancy title
    author: Lukas Einkemmer
    institution: University of Innsbruck
    workshop:    Some fancy conference
    jointwork:   people that should be acknowledge
    preamble:    will be inserted into the preamble of the LaTeX document (for usepackage, ...)

Section slides can be generates by stating a line with a single #. The section title is the only thing present on the slide, so anything following that, until the start of the next slide, will be ignored.

    # Some section slide

    This text is ignored

Normal (non-section) slides then looks like

    ## Enumeration and referencing
        
    An **important** conclusion is
    * A is better than B
    * C is not even worth implementing

    This has been shown in Ref. \ref:Einkemmer.2018 and also demonstrated in some other papers\uref:Einkemmer.2020 .

This creates a slide separated into three parts (parts or blocks are started by a blank line). The first block includes an enumeration and the second contains the references. The program takes care of distributing the empty space available appropriately.

Different elements (text, images, ...) can be put side by side using the column statement.

    ## Columns and plots

    \col[0.6]
    In the column to the right we can see an electric potential plot
    \col[0.4]
    ![w=0.7](images/potential_t600.png)
    Plot caption that is attached to the left side of this column
    \endcol

    Some text that spans the entire width after the column enviroment ends.

Code blocks can also be inserted using a custom enviroment. The code formatting is handled by the style (explained in its seperate section below).

    ## Code

    The Python code to generating this plot is

    \code
    import matplotlib.cm as cm
    import matplotlib.colors as mcolors
    import matplotlib.pyplot as plt
    import netCDF4
    import numpy as np
    from matplotlib.widgets import Slider
    ...
    \endcode

## Available commands

**Highlighting:** \*\*bold\*\* results in bold text (as in Markdown).

**Enumeration:**  All lines which start with \* form an enumeration (as in Markdown).

**Images:** The command \!\[\]\(image.png\) inserts an image. Multiple images can be put side by side by using \!\[\]\(image1.png,image2.pdf,image3.pdf\). The width or the height of the image (as fraction of the total width/height) can be specified by using \!\[w=0.5\]\(image.png\) and \!\[h=0.3\]\(image.png\), respectively. A specific part of the image can be selected by specifying a file name of the form '\[left right lower upper\]test.pdf'. Coordinates start at the lower left and units of cm are used. Using \!\[box\]\(test.png\) a box is drawn around the image.

**Code:** A line starting with \\\\code starts a code block that ends once a line starting with \\\\endcode is encountered.

**Columns:** Columns can be used to put text or other elements side by side. A column is started by \\col\[w=0.4\](in this case 40% of the width is used for the column). After the content of the first column \\col[w=0.6] starts the second column, and so on. The command \\endcol terminates the current column layout.

**References:** A line starting with '\\ref:\<reference\>' adds a reference block. If an external .bib file is used, the \<reference\> should be replaced by an entries identifier. The selected style then handles the display of references globally.

**Colors:** The LaTex commands \\re (red), \\bl (blue), \\gr (green), \\ora (orange), and \\vi (violet) are defined. They should correspond to colors that are legible even on bad projectors.

**Comments:** Lines starting with % are treated as comments.

**Sections:** A line starting with a single # will generate a slide that starts the section.

## Styles

Different styles may be installed to slider by placing the style files in /slider_util/styles/. Note however that slider must be uninstalled and then reinstalled after either installing a new style or making changes to a style. This can be done for example using pip by executing

    $ python3 -m pip uninstall -y slider && python3 -m pip install -e .

from the slider root directory. Styles may then be selected by the 'styles: \<style\>' preamble at the beginning of a markdown file (see the example). Note that style files MUST be named 'beamertheme\<style\>.sty', as for example style 'styles: einkemmer' is declared for using style file 'beamerthemeeinkemmer.sty'.

