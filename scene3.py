from manim import (
    Scene,
    MathTex,
    Text,
    VGroup,
    AnimationGroup,
    Write,
    Create,
    FadeIn,
    FadeOut,
    Arrow,
    RoundedRectangle,
    Rectangle,
    Line,
    config,
    UP, DOWN, LEFT, RIGHT, UR, UL, DR, DL, ORIGIN,
    BOLD, ITALIC,
    BLUE_D, BLUE, GREEN, RED, YELLOW, ORANGE,
    BLACK, WHITE, DARK_GRAY,
)
import numpy as np


# =================================
# Color Palette and Configuration
# =================================

COL_BACKGROUND = BLACK
COL_GRAPH = WHITE
COL_DATA = ORANGE
COL_TEXT = WHITE
COL_CERTAIN = GREEN
COL_UNCERTAIN = RED
COL_QUANTUM = BLUE_D
COL_CLASSICAL = YELLOW

config.background_color = COL_BACKGROUND
config.frame_rate = 60
config.pixel_height = 1080
config.pixel_width = 1920
config.media_dir = "C:/tmp/manim_output"  # Use ASCII-only path to avoid ffmpeg issues with Chinese characters


# =================================
# Main Scene: Quantum Connection
# =================================

class QuantumBridge(Scene):
    """
    A simplified scene that connects the classical wave trade-off
    to the quantum Heisenberg Uncertainty Principle using the
    De Broglie relation.
    VERSION 7: Corrected text alignment and margins in scale comparison boxes.
    """

    def construct(self):
        """Main animation sequence"""
        self.introduce_de_broglie()
        self.show_scale_comparison()
        self.connect_waves_to_particles()
        self.state_heisenberg_principle()


    def introduce_de_broglie(self):
        """Part 1: Introduce the De Broglie Relation"""
        title = Text("The Quantum Connection", font_size=48, weight=BOLD, color=COL_TEXT).to_edge(UP, buff=0.3)
        self.play(Write(title))
        debroglie_eq = MathTex(r"\lambda = \frac{h}{p}", font_size=72, color=COL_TEXT).center()
        explanation = Text(
            "De Broglie's relation connects a particle's momentum (p)\n"
            "to its fundamental wave property, its wavelength (λ).",
            font_size=28, line_spacing=1.5, color=COL_TEXT
        ).next_to(debroglie_eq, DOWN, buff=0.7)
        self.play(Write(debroglie_eq), run_time=2)
        self.play(Write(explanation), run_time=2)
        self.wait(3)
        self.play(FadeOut(title), FadeOut(debroglie_eq), FadeOut(explanation), run_time=1.5)


    def show_scale_comparison(self):
        """Part 2: Compares De Broglie wavelength for different scales."""
        title = Text("But... why don't we see waves in daily life?", font_size=42, color=COL_TEXT).to_edge(UP, buff=0.5)
        self.play(Write(title))

        electron_box = self.create_comparison_box(
            title_text="ELECTRON (Quantum Scale)",
            mass_text="Mass (m) ≈ 9.1 x 10⁻³¹ kg",
            vel_text="Velocity (v) ≈ 2.2 x 10⁶ m/s",
            lambda_text="λ ≈ 0.33 nm (Size of an atom!)",
            conclusion_text="WAVELENGTH IS OBSERVABLE",
            box_color=COL_QUANTUM
        ).shift(LEFT * 3)

        baseball_box = self.create_comparison_box(
            title_text="BASKETBALL (Classical Scale)",
            mass_text="Mass (m) ≈ 0.6 kg",
            vel_text="Velocity (v) ≈ 10 m/s (22 mph)",
            lambda_text="λ ≈ 1.1 x 10⁻³⁴ m (Absurdly small!)",
            conclusion_text="WAVELENGTH IS NEGLIGIBLE",
            box_color=COL_CLASSICAL
        ).shift(RIGHT * 3)

        self.play(FadeIn(electron_box), FadeIn(baseball_box), run_time=1.5)
        self.wait(1) # Reduced wait

        # Animate the data and conclusion sequentially within each box
        self.play(Write(electron_box.data_group), run_time=2)
        self.wait(0.5)
        self.play(Write(electron_box.conclusion_text), run_time=1.5)
        self.wait(1)

        self.play(Write(baseball_box.data_group), run_time=2)
        self.wait(0.5)
        self.play(Write(baseball_box.conclusion_text), run_time=1.5)
        self.wait(2)


        summary_text = Text(
            "Quantum effects are 'hidden' when the wavelength is too small to observe.",
            font_size=28, color=COL_TEXT, slant=ITALIC
        ).next_to(VGroup(electron_box, baseball_box), DOWN, buff=0.6)

        self.play(Write(summary_text))
        self.wait(4)

        self.play(FadeOut(title), FadeOut(electron_box), FadeOut(baseball_box), FadeOut(summary_text), run_time=1.5)

    # --- MODIFIED: Helper function for better text alignment and margins ---
    def create_comparison_box(self, title_text, mass_text, vel_text, lambda_text, conclusion_text, box_color):
        """Helper to create the comparison boxes with corrected alignment/margins."""
        box_width = 6.0
        box_height = 4.5
        h_padding = 0.5 # Horizontal padding inside the box
        v_padding_top = 0.3 # Vertical padding below title
        v_padding_bottom = 0.4 # Vertical padding above conclusion

        box = Rectangle(width=box_width, height=box_height, color=box_color).round_corners(0.2)

        title = Text(title_text, font_size=24, weight=BOLD, color=box_color)
        title.next_to(box.get_top(), DOWN, buff=v_padding_top) # Use v_padding

        # Create the data VGroup
        data_group = VGroup(
            Text(mass_text, font_size=20, color=COL_TEXT),
            Text(vel_text, font_size=20, color=COL_TEXT),
            Text(lambda_text, font_size=20, color=COL_TEXT),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)

        # ** FIX ** Position data group relative to title AND align left edge with padding
        data_group.next_to(title, DOWN, buff=0.3)
        # Align the group's left edge to the box's left edge + horizontal padding
        data_group.align_to(box.get_left() + RIGHT * h_padding, LEFT)

        conclusion = Text(conclusion_text, font_size=24, weight=BOLD, color=box_color)
        conclusion.next_to(box.get_bottom(), UP, buff=v_padding_bottom) # Use v_padding

        full_box = VGroup(box, title, data_group, conclusion)
        # Store references for animation access
        full_box.data_group = data_group
        full_box.conclusion_text = conclusion
        return full_box
    # --- End MODIFIED section ---

    def connect_waves_to_particles(self):
        """Part 3: The 'Aha!' moment"""
        tone_box = self.create_summary_box_v2(
            title="Pure Tone", wave_desc="Precise Wavelength (λ)", wave_color=COL_CERTAIN,
            pos_desc="Uncertain Position (x)", pos_color=COL_UNCERTAIN
        ).shift(LEFT * 4)
        click_box = self.create_summary_box_v2(
            title="Sharp Click", wave_desc="Uncertain Wavelength (λ)", wave_color=COL_UNCERTAIN,
            pos_desc="Precise Position (x)", pos_color=COL_CERTAIN
        ).shift(RIGHT * 4)

        arrow = Arrow(LEFT, RIGHT, color=COL_DATA, buff=0.5).scale(2.5)
        debroglie_text = MathTex(r"\lambda \leftrightarrow p", color=COL_DATA, font_size=48).next_to(arrow, UP, buff=0.2)
        connection_group = VGroup(arrow, debroglie_text).move_to(ORIGIN)

        self.play(FadeIn(tone_box, shift=RIGHT), run_time=1.5)
        self.play(FadeIn(click_box, shift=LEFT), run_time=1.5)
        self.wait(2)
        self.play(Write(connection_group), run_time=1.5)
        self.wait(3)

        tone_consequence = Text("Precise Momentum (p)\nUncertain Position (x)", font_size=28, line_spacing=1.5, color=COL_QUANTUM).next_to(tone_box, DOWN, buff=0.3)
        click_consequence = Text("Uncertain Momentum (p)\nPrecise Position (x)", font_size=28, line_spacing=1.5, color=COL_QUANTUM).next_to(click_box, DOWN, buff=0.3)

        self.play(Write(tone_consequence), Write(click_consequence), run_time=2)
        self.wait(4)

        self.play(FadeOut(tone_box), FadeOut(click_box), FadeOut(connection_group), FadeOut(tone_consequence), FadeOut(click_consequence), run_time=1.5)

    def create_summary_box_v2(self, title, wave_desc, wave_color, pos_desc, pos_color):
        """Helper for the 'Aha!' moment boxes"""
        box = Rectangle(width=6, height=5, color=COL_GRAPH).round_corners(0.2)
        title_text = Text(title, font_size=32, weight=BOLD, color=COL_TEXT).next_to(box.get_top(), DOWN, buff=0.4)
        wave_text = Text(wave_desc, font_size=28, color=wave_color)
        pos_text = Text(pos_desc, font_size=28, color=pos_color)
        content = VGroup(wave_text, pos_text).arrange(DOWN, buff=0.7).move_to(box)
        return VGroup(box, title_text, content)

    def state_heisenberg_principle(self):
        """Part 4: State the final principle."""
        title = Text("This is the Heisenberg Uncertainty Principle", font_size=42, weight=BOLD, color=COL_TEXT).to_edge(UP, buff=1.0)
        final_equation = MathTex(r"\Delta x \cdot \Delta p \geq \frac{\hbar}{2}", font_size=96, color=COL_DATA)
        explanation = Text(
            "It's not magic. It's a fundamental rule for all waves,\n"
            "from a sound wave to an electron.",
            font_size=28, line_spacing=1.5, color=COL_TEXT, slant=ITALIC
        ).next_to(final_equation, DOWN, buff=0.8)

        self.play(Write(title), run_time=1.5)
        self.play(Write(final_equation), run_time=2)
        self.play(Write(explanation), run_time=2)
        self.wait(4)
