style: einkemmer
title:  Some fancy title
author: Lukas Einkemmer
institution: University of Innsbruck
workshop: Some fancy conference
jointwork: people that should be acknowledge

# Some section slide

This text is ignored

## Enumeration and referencing

An **important** conclusion is
* A is better than B
* C is not even worth implementing

This has been shown in Ref. \ref:Einkemmer.2018 and also demonstrated in some other papers\uref:Einkemmer.2020 .

## Columns and plots

\col[0.6]
In the column to the right we can see an electric potential plot
\col[0.4]
![w=0.7](images/potential_t600.png)
Plot caption that is attached to the left side of this column
\endcol

Some text that spans the entire width after the column enviroment ends.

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