from manim import *

from scene4 import COL_CONSTANT

COL_POSITION = BLUE_D
COL_MOMENTUM = RED_E
COL_TEXT = WHITE
COL_DATA = ORANGE

class SqueezeTradeoffScene(Scene):
    def construct(self):
        """Reveal the equation and definitions, toggle to h/4pi, fade boxes, then animate the squeeze rectangles."""

        # Title and initial equation
        title = Text("This is the Heisenberg Uncertainty Principle", font_size=42, weight=BOLD, color=COL_TEXT).to_edge(UP, buff=0.7)
        self.play(Write(title), run_time=1.5)

        main_equation = MathTex(r"\Delta x", r"\cdot", r"\Delta p", r"\geq", r"\frac{\hbar}{2}", font_size=84, color=COL_DATA).next_to(title, DOWN, buff=0.7)
        main_equation.set_color_by_tex(r"\Delta x", COL_POSITION)
        main_equation.set_color_by_tex(r"\Delta p", COL_MOMENTUM)
        main_equation.set_color_by_tex(r"\hbar", COL_CONSTANT)

        self.play(Write(main_equation), run_time=2)
        self.wait(1)
        self.play(main_equation.animate.scale(0.7).to_edge(UP, buff=1.0), run_time=1)
        self.wait(0.5)

        # Boxes for definitions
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

        hbar_box = Rectangle(width=7, height=2.2, color=COL_CONSTANT, fill_opacity=0.1, fill_color=COL_CONSTANT).round_corners(0.2)
        hbar_title = MathTex(r"\hbar = \text{Reduced Planck's Constant}", font_size=28, color=COL_CONSTANT)
        hbar_value = MathTex(r"\hbar = \frac{h}{2\pi} \approx 1.055 \times 10^{-34} \text{ J·s}", font_size=24, color=COL_TEXT)
        hbar_content = VGroup(hbar_title, hbar_value).arrange(DOWN, buff=0.25).move_to(hbar_box)
        hbar_display = VGroup(hbar_box, hbar_content).shift(DOWN * 3.0)

        # Show all boxes together
        self.play(
            AnimationGroup(
                FadeIn(pos_display, shift=UP),
                FadeIn(mom_display, shift=UP),
                FadeIn(hbar_display, shift=UP),
                lag_ratio=0.4
            ), run_time=2.5
        )
        self.wait(1.3)

        # Toggle equation to h/4pi, with boxes still on screen
        main_equation_target = MathTex(
            r"\Delta x", r"\cdot", r"\Delta p", r"\geq", r"\frac{h}{4\pi}",
            font_size=84, color=COL_DATA
        ).move_to(main_equation)
        main_equation_target.set_color_by_tex(r"\Delta x", COL_POSITION)
        main_equation_target.set_color_by_tex(r"\Delta p", COL_MOMENTUM)
        main_equation_target.set_color_by_tex(r"h", COL_CONSTANT)

        self.play(
            ReplacementTransform(main_equation, main_equation_target),
            run_time=1.1
        )
        self.wait(0.7)

        # Fade out all three boxes together
        self.play(
            FadeOut(pos_display), 
            FadeOut(mom_display), 
            FadeOut(hbar_display),
            run_time=0.9
        )
        self.wait(0.2)

        # --- Rectangle Squeeze Animation ---
        # Add tradeoff statement below equation
        tradeoff = MathTex(
            r"\text{If } ", r"\Delta x \downarrow", r"\text{ (more certain position) }\quad \Longrightarrow\quad ", r"\Delta p \uparrow", r"\text{ (less certain momentum)}",
            font_size=48
        )
        tradeoff.set_color_by_tex(r"\Delta x", COL_POSITION)
        tradeoff.set_color_by_tex(r"\Delta p", COL_MOMENTUM)
        tradeoff.next_to(main_equation_target, DOWN, buff=1.1)
        self.play(Write(tradeoff), run_time=1.1)
        self.wait(0.6)

        # Animated rectangles below
        particle = Dot(color=YELLOW, radius=0.10).shift(DOWN * 1.5)
        self.play(FadeIn(particle), run_time=0.5)

        width_tracker = ValueTracker(5.0)
        x_center = particle.get_center()

        position_box = always_redraw(lambda: Rectangle(
            width=width_tracker.get_value(),
            height=0.7,
            color=COL_POSITION,
            fill_opacity=0.23,
            fill_color=COL_POSITION
        ).move_to(x_center + UP * 0.65))
        position_label = always_redraw(lambda: MathTex(
            r"\Delta x", color=COL_POSITION, font_size=34
        ).next_to(position_box, UP, buff=0.1))

        momentum_box = always_redraw(lambda: Rectangle(
            width=12.0 / width_tracker.get_value(),
            height=0.7,
            color=COL_MOMENTUM,
            fill_opacity=0.23,
            fill_color=COL_MOMENTUM
        ).move_to(x_center + DOWN * 0.65))
        momentum_label = always_redraw(lambda: MathTex(
            r"\Delta p", color=COL_MOMENTUM, font_size=34
        ).next_to(momentum_box, DOWN, buff=0.1))

        self.play(Create(position_box), Write(position_label), run_time=0.8)
        self.play(Create(momentum_box), Write(momentum_label), run_time=0.8)
        self.wait(0.6)

        # Animate squeeze: Δx shrinks, Δp grows
        self.play(width_tracker.animate.set_value(1.0), run_time=2.2)
        self.wait(1)
        # Animate back to wide
        self.play(width_tracker.animate.set_value(5.0), run_time=2.0)
        self.wait(1)

        
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.2)
