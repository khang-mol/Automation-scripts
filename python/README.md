# Automation-scripts

Detailed posts will be available at my [website](https://khang-mol.github.io/ "my website").

## svg2eps.py

### What does it do?

This python script converts .eps files to .svg files.

### Why is this useful?

When I wrote my (an)organic chemistry report in LaTeX, I dabbled into the [chemnum](https://ctan.org/pkg/chemnum "Link to the package") package to enable easier numbering of compounds. The [Chemdraw](https://revvitysignals.com/products/research/chemdraw "Chemdraw product") drawing software only saved the the scripts as eps 2, but the package needed eps 3 to work. Therefore I saved the molecules as .svg files first and used [Inkscape](https://inkscape.org/release/inkscape-1.4.3/ "Inkscape releases"), which can transform .svg files into eps 3 files.

### How to use?

> Detailed post can be found [here](https://khang-mol.github.io/blogs/eps3_from_svg.html).


## orca_out_reader.py

### What does it do?

Takes orca output file and returns the final single point energy, final Gibbs free energy and a few vibrational frequencies on the console and as an output file calles "short.out"

### Why is this useful?

For my Master's thesis, I needed these specific values to calculate some energetic barriers. The vibrational frequencies are there to ensure, I got the correct enantiomer / transition state.

### How to use?

Go to the folder with your orca output file. Self explanatory after typing this inside your terminal:

```
python3 orca_out_reader.py "name_of_orca_file.out"
```