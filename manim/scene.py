from manim import *
import manim_config

class HandwritingExample(Scene):
    def construct(self):

        title_text = Text(
            "The Four Fundamental Theorems of Vector Calculus",
            font_size=36
        ).to_edge(UP, buff=0.5)
        
        self.play(Write(title_text))
        self.wait(1)

        ftli_title = Text("1. The Fundamental Theorem of Line Integrals", font_size=40, color=BLUE)
        ftli_title.next_to(title_text, DOWN, buff=0.8)
        
        ftli_eq = MathTex(
            r"\int_a^b \nabla f \cdot d\mathbf{r} = f(\mathbf{b}) - f(\mathbf{a})",
            font_size=60
        ).next_to(ftli_title, DOWN, buff=0.5)

        self.play(Write(ftli_title), Write(ftli_eq))
        self.wait(2)

        greens_title = Text("2. Green's Theorem", font_size=40, color=PURPLE)
        greens_title.next_to(title_text, DOWN, buff=0.8)

        greens_eq = MathTex(
            r"\oint_{C} (P\,dx + Q\,dy) = \iint_{D} \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dA",
            font_size=60
        ).next_to(greens_title, DOWN, buff=0.5)

        self.play(
            ReplacementTransform(ftli_title, greens_title),
            ReplacementTransform(ftli_eq, greens_eq)
        )
        self.wait(2)

        stokes_title = Text("3. Stokes' Theorem", font_size=40, color=GREEN)
        stokes_title.next_to(title_text, DOWN, buff=0.8)

        stokes_eq = MathTex(
            r"\oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} = \iint_S (\nabla \times \mathbf{F}) \cdot d\mathbf{S}",
            font_size=60
        ).next_to(stokes_title, DOWN, buff=0.5)

        self.play(
            ReplacementTransform(greens_title, stokes_title),
            ReplacementTransform(greens_eq, stokes_eq)
        )
        self.wait(2)

        div_title = Text("4. The Divergence Theorem", font_size=40, color=GOLD)
        div_title.next_to(title_text, DOWN, buff=0.8)

        div_eq = MathTex(
            r"\iiint_V (\nabla \cdot \mathbf{F}) \, dV = \iint_{\partial V} \mathbf{F} \cdot d\mathbf{S}",
            font_size=60
        ).next_to(div_title, DOWN, buff=0.5)

        self.play(
            ReplacementTransform(stokes_title, div_title),
            ReplacementTransform(stokes_eq, div_eq)
        )
        self.wait(2)

        self.play(
            FadeOut(title_text),
            FadeOut(div_title),
            FadeOut(div_eq)
        )
        self.wait(1)