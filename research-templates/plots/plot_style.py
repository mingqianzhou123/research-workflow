# Shared matplotlib style for result figures. Every result figure imports this so
# the set looks like one set. Schematics (pipeline/teaser) do NOT use this — draw
# those in TikZ/Inkscape, never AI image generation.
import matplotlib as mpl

COLUMN_WIDTH_IN = 3.3   # single column; measure exactly via \the\columnwidth in your .tex
TEXT_WIDTH_IN   = 7.0   # full width for figure*
# Okabe-Ito colorblind-safe palette; also distinguish series by linestyle+marker
# (reviewers print grayscale), never by color alone.
OKABE_ITO = ['#000000', '#E69F00', '#56B4E9', '#009E73', '#D55E00', '#0072B2', '#CC79A7']

def set_style():
    mpl.rcParams.update({
        'font.family': 'serif', 'font.size': 8, 'axes.titlesize': 9, 'axes.labelsize': 8,
        'legend.fontsize': 7, 'xtick.labelsize': 7, 'ytick.labelsize': 7,
        'axes.spines.top': False, 'axes.spines.right': False,
        'axes.grid': True, 'grid.alpha': 0.25, 'grid.linewidth': 0.4,
        'lines.linewidth': 1.2, 'lines.markersize': 4,
        'figure.dpi': 300, 'savefig.bbox': 'tight', 'savefig.pad_inches': 0.02,
        'pdf.fonttype': 42, 'ps.fonttype': 42,   # embed real fonts, not type-3
        'axes.prop_cycle': mpl.cycler(color=OKABE_ITO),
    })

# Rules: width = COLUMN_WIDTH_IN or TEXT_WIDTH_IN (never larger then shrink);
# save vector PDF (fig.savefig(path)); inspect at true print size + in grayscale.
