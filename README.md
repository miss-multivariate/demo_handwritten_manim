<img width="434" height="121" alt="Using Custom Handwriting Fonts with Manim and LaTeX" src="https://github.com/user-attachments/assets/905bdc36-1e8b-438b-b059-0a78f5f9dc72" />

<img width="720" height="405" alt="Sample Manim Scene with Custom Handwriting Font" src="https://github.com/user-attachments/assets/696ca67a-3994-49d1-a35b-2f5d88801a7f" />


## Using Your Own Handwriting Font
This repository includes a sample `CustomFont-Regular.otf` file. You can easily swap this out with your own handwriting font:

1. Generate your personal font using **[Calligraphr](https://calligraphr.com)** or any other handwriting font generator.
2. Download your custom `.otf` file.
4. Replace the existing font file in this project.

Below are characters included in the sample font, though you can add any additional characters you need in your own font. 

**You do not need to create symbols that require dynamic size scaling, such as brackets, braces, or integrals.**

Supporting these symbols properly requires a difficult configuration of custom OpenType math layout rules. Instead, this demo uses the opensource handwriting math font ([**PennstanderMath**](https://github.com/juliusross1/Pennstander)) to provide scalable symbols and manage their sizing behavior.

<img width="531" height="738" alt="image" src="https://github.com/user-attachments/assets/83167868-38bb-46a9-828b-5bc8b9aef456" />

The easiest way to get the correct unicode characters from your desired set of LaTeX commands is simply to compile a LaTeX document, then highlight and copy all the resulting characters.

You can paste the characters into Calligraphr’s automatic template generator. (Templates → Arbitrary characters → Add)

## LuaLaTeX or XeLaTeX Requirement
To render custom OpenType (`.otf`) fonts, you **must use the `LuaLaTeX` or `XeLaTeX` compiler engine**, not the standard `pdfLaTeX` compiler.

Ensure your LaTeX editor (like VS Code's LaTeX Workshop) is configured to build with lualatex or xelatex.

For instance, add this to `settings.json` if you are using VSCode with the LaTeX Workshop extension:
```
"latex-workshop.latex.tools": [
        {
            "name": "xelatexmk",
            "command": "latexmk",
            "args": [
                "-synctex=1",
                "-interaction=nonstopmode",
                "-file-line-error",
                "-xelatex",
                "-outdir=%OUTDIR%",
                "%DOC%"
            ],
            "env": {}
        }
    ],
    "latex-workshop.latex.recipes": [
        {
            "name": "XeLaTeX Build",
            "tools": [
                "xelatexmk"
            ]
        }
    ],
    "latex-workshop.latex.recipe.default": "XeLaTeX Build",
```
If a glyph looks wrong, then there is a bad glyph mapping. Due to a quirk of unicode-math, this this will happen for \mathbb, \mathcal, \mathfrak symbols, and a handful of other symbols. If this is the case, you can tell fontspec to override the mapping, as shown in `latex/handwriting.sty`.  
