import os
from manim import config, MathTex, Tex, Write, Text
from manim import TexTemplate
import manimpango

# Change the default Text font 
FONT_DIR = "../CustomFontFiles"
FONT_NAME = 'CustomFont'
manimpango.register_font(FONT_DIR)

# Set default text font 
Text.set_default(font=FONT_NAME)

# Set Latex Custom handwriting font
def get_handwriting_template(font_dir=FONT_DIR):
    """
    Generates and returns a fully configured XeLaTeX TexTemplate 
    for custom handwriting fonts and math styles.
    """

    FONT_DIR_PATH = os.path.abspath(font_dir) + "/"

    # nitialize XeLaTeX configuration
    handwriting_template = TexTemplate()
    handwriting_template.tex_compiler = "xelatex"
    handwriting_template.output_format = ".pdf"

    # Tell Manim's dvisvgm tool to switch into PDF compilation mode
    # Without this Manim will crash when converting XelaTeX to SVG.
    handwriting_template.post_process_command = "dvisvgm --pdf"
    handwriting_template.output_format = ".xdv"  # MUST be .xdv, not .pdf
    handwriting_template.extra_compile_args = ["-no-pdf"] # Stops PDF generation
    
    # Add required package imports
    handwriting_template.add_to_preamble(r"\usepackage{amsmath}")
    handwriting_template.add_to_preamble(r"\usepackage{amssymb}")
    handwriting_template.add_to_preamble(r"\usepackage{amsfonts}")
    handwriting_template.add_to_preamble(r"\usepackage{unicode-math}")

    # Inject Macro Fixes for Mis-Mapped Glyphs
    handwriting_template.add_to_preamble(rf"""
    \AtBeginDocument{{
      \renewcommand{{\imath}}{{\text{{\fontspec{{CustomFont-Regular}}[Path={FONT_DIR_PATH}, Extension=.otf]\symbol{{"1D6A4}}}}}}
      \renewcommand{{\jmath}}{{\text{{\fontspec{{CustomFont-Regular}}[Path={FONT_DIR_PATH}, Extension=.otf]\symbol{{"1D6A5}}}}}}
      
      \let\oldmathbb\mathbb
      \renewcommand{{\mathbb}}[1]{{%
        \ifx\relax#1\relax\oldmathbb{{#1}}%
        \else
        \ifx#1R\text{{\fontspec{{CustomFont-Regular}}[Path={FONT_DIR_PATH}, Extension=.otf]\symbol{{"211D}}}}%
        \else\ifx#1N\text{{\fontspec{{CustomFont-Regular}}[Path={FONT_DIR_PATH}, Extension=.otf]\symbol{{"2115}}}}%
        \else\ifx#1C\text{{\fontspec{{CustomFont-Regular}}[Path={FONT_DIR_PATH}, Extension=.otf]\symbol{{"2102}}}}%
        \else\ifx#1Q\text{{\fontspec{{CustomFont-Regular}}[Path={FONT_DIR_PATH}, Extension=.otf]\symbol{{"211A}}}}%
        \else\ifx#1Z\text{{\fontspec{{CustomFont-Regular}}[Path={FONT_DIR_PATH}, Extension=.otf]\symbol{{"2124}}}}%
        \else\oldmathbb{{#1}}%
        \fi\fi\fi\fi\fi\fi
      }}
    }}
    """)

    # use handwriting for normal text
    handwriting_template.add_to_preamble(rf"""
    \setmainfont{{CustomFont}}[
        Path={FONT_DIR_PATH},
        Extension = .otf,
        UprightFont=*-Regular,
        BoldFont=*-Regular,
        ItalicFont=*-Regular,
        BoldItalicFont=*-Regular
    ]

    % set a fallback math font as universal baseline
    \setmathfont{{latinmodern-math.otf}}

    % Load Pennstander math font on top
    \setmathfont{{PennstanderMath-Light.otf}}[
        Path={FONT_DIR_PATH}
    ]

    % Layer handwriting font on top
    \setmathfont{{CustomFont-Regular}}[
        Path={FONT_DIR_PATH},
        Extension = .otf,
        range={{
        "0000-"FFFF,
        up, sfup, it, bfup, bfit
        }}
    ]

    % Layer Pennstander again on top again for delimiters and scalable symbols
    \setmathfont{{PennstanderMath-Light.otf}}[
    Path={FONT_DIR_PATH},
        range={{
        "0028, "0029, "005B, "005D, "007B, "007D,
        "2308-"230B, "27E8-"27E9, "222B-"2233,
        "2211, "220F, "2210, "22C0-"22C3,
        "007C, "2016, "2223, "2225
        }}
    ]
    """)

    return handwriting_template

handwriting_template = get_handwriting_template()
config["tex_template"] = handwriting_template