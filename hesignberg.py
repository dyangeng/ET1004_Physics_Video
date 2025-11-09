from manim import *

COL_POSITION = BLUE_D
COL_MOMENTUM = RED_E
COL_CONSTANT = GREEN_E
COL_DATA = ORANGE
COL_TEXT = WHITE

class EquationToggleAndTradeoff(Scene):
    def construct(self):
        # Title Text
        title = Text(
            "This is the Heisenberg Uncertainty Principle", 
            font_size=42, weight=BOLD, color=COL_TEXT
        ).to_edge(UP, buff=0.7)
        self.play(Write(title), run_time=1.5)

        # Main Equation with hbar/2
        main_equation = MathTex(
            r"\Delta x", r"\cdot", r"\Delta p", r"\geq", r"\frac{\hbar}{2}", 
            font_size=84, color=COL_DATA
        ).next_to(title, DOWN, buff=0.7)
        main_equation.set_color_by_tex(r"\Delta x", COL_POSITION)
        main_equation.set_color_by_tex(r"\Delta p", COL_MOMENTUM)
        main_equation.set_color_by_tex(r"\hbar", COL_CONSTANT)
        self.play(Write(main_equation), run_time=2)
        self.wait(1)

        # Position and momentum boxes
        pos_box = Rectangle(width=5.5, height=2.8, color=COL_POSITION, fill_opacity=0.1, fill_color=COL_POSITION).round_corners(0.2)
        pos_title = MathTex(r"\Delta x =", r"\text{ Uncertainty in }", r"\text{POSITION}", font_size=28).set_color_by_tex("POSITION", COL_POSITION)
        pos_desc = Text('"Where is it?"', font_size=20, color=GRAY, slant=ITALIC)
        pos_units = Text("Units: meters (m)", font_size=20, color=COL_TEXT)
        pos_content = VGroup(pos_title, pos_desc, pos_units).arrange(DOWN, buff=0.25).move_to(pos_box)
        pos_display = VGroup(pos_box, pos_content).shift(LEFT * 4.5 + DOWN * 0.5)

        mom_box = Rectangle(width=5.5, height=2.8, color=COL_MOMENTUM, fill_opacity=0.1, fill_color=COL_MOMENTUM).round_corners(0.2)
        mom_title = MathTex(r"\Delta p =", r"\text{ Uncertainty in }", r"\text{MOMENTUM}", font_size=28).set_color_by_tex("MOMENTUM", COL_MOMENTUM)
        mom_desc = Text('"How fast is it?"', font_size=20, color=GRAY, slant=ITALIC)
        mom_units = Text("Units: kg·m/s", font_size=20, color=COL_TEXT)
        mom_content = VGroup(mom_title, mom_desc, mom_units).arrange(DOWN, buff=0.25).move_to(mom_box)
        mom_display = VGroup(mom_box, mom_content).shift(RIGHT * 4.5 + DOWN * 0.5)

        # hbar box (green)
        hbar_box = Rectangle(width=7, height=2.2, color=COL_CONSTANT, fill_opacity=0.1, fill_color=COL_CONSTANT).round_corners(0.2)
        hbar_title = MathTex(r"\hbar = \text{Reduced Planck's Constant}", font_size=28, color=COL_CONSTANT)
        hbar_value = MathTex(r"\hbar = \frac{h}{2\pi} \approx 1.055 \times 10^{-34} \text{ J·s}", font_size=24, color=COL_TEXT)
        hbar_content = VGroup(hbar_title, hbar_value).arrange(DOWN, buff=0.25).move_to(hbar_box)
        hbar_display = VGroup(hbar_box, hbar_content).shift(DOWN * 3.0)

        # Show all boxes
        self.play(
            AnimationGroup(
                FadeIn(pos_display, shift=UP),
                FadeIn(mom_display, shift=UP),
                FadeIn(hbar_display, shift=UP),
                lag_ratio=0.4
            ), run_time=2.5
        )
        self.wait(1.3)

        # Fade title as the equation starts to shrink
        shrink_eq = main_equation.animate.scale(0.7).to_edge(UP, buff=1.0)
        self.play(
            shrink_eq,
            FadeOut(title),
            run_time=1
        )
        self.wait(0.5)

        # Toggle equation hbar/2 -> h/4pi
        main_equation_target = MathTex(
            r"\Delta x", r"\cdot", r"\Delta p", r"\geq", r"\frac{h}{4\pi}",
            font_size=84, color=COL_DATA
        ).move_to(main_equation)
        main_equation_target.set_color_by_tex(r"\Delta x", COL_POSITION)
        main_equation_target.set_color_by_tex(r"\Delta p", COL_MOMENTUM)
        main_equation_target.set_color_by_tex(r"h", COL_CONSTANT)
        self.play(
            ReplacementTransform(main_equation, main_equation_target),
            FadeOut(hbar_display),  # ONLY the green box fades out here
            run_time=1.2
        )
        self.wait(0.8)

        # The position and momentum boxes remain!


