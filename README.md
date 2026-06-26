# LaTeX & Manim Custom Handwriting Font

Demonstrates how to use a custom font in both LaTeX documents and Manim animations.

## XeLaTeX Requirement
To render custom OpenType (`.otf`) fonts, you **must use the XeLaTeX compiler engine**, not the standard `pdfLaTeX` compiler. 

Ensure your LaTeX editor (like VS Code's LaTeX Workshop) is configured to build with xelatex.

## Using Your Own Handwriting Font
This repository includes a sample `CustomFont-Regular.otf` file. You can easily swap this out with your own handwriting font:

1. Generate your personal font using **[Calligraphr](https://calligraphr.com)** or any other handwriting font generator.
2. Download your custom `.otf` file.
4. Replace the existing font file in this project.

## Limitations
Some animations like TransformMatchingTex will not work in Manim, being incompatible with XeLaTeX.