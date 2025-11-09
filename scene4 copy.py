from manim import (
    Scene,
    MathTex,
    Text,
    VGroup,
    Axes,
    AnimationGroup,
    Write,
    Create,
    FadeIn,
    FadeOut,
    Transform,
    ReplacementTransform,
    ValueTracker,
    always_redraw,
    DoubleArrow,
    Arrow,
    RoundedRectangle,
    Rectangle,
    Line,
    Dot,
    Circle,
    Polygon,
    config,
    linear,
    rate_functions,
    UP, DOWN, LEFT, RIGHT, UR, UL, DR, DL, ORIGIN,
    PI, TAU, DEGREES, BOLD, ITALIC,
    BLUE_D, BLUE_E, BLUE, GREEN_E, GREEN, RED_E, RED, YELLOW, ORANGE,
    PURPLE, BLACK, WHITE, DARK_GRAY, GRAY, LIGHT_GRAY,
)
import numpy as np

# =================================
# Color Palette and Configuration (MATCHING OTHERS)
# =================================
COL_BACKGROUND = BLACK
COL_GRAPH = WHITE
COL_DATA = ORANGE # For the equation itself
COL_TEXT = WHITE
COL_POSITION = BLUE_D # Specific color for position term
COL_MOMENTUM = RED_E  # Specific color for momentum term
COL_CONSTANT = GREEN_E # Specific color for hbar term
COL_CERTAIN = GREEN
COL_UNCERTAIN = RED
COL_QUANTUM = PURPLE
COL_KE = BLUE_E # Color for Kinetic Energy
COL_PE = RED_E  # Color for Potential Energy
COL_CLASSICAL = BLUE_D # Reusing Blue for Music/Classical Analogy
COL_SIGNAL = ORANGE # Reusing Orange for Signal Analogy


# Manim configuration (MATCHING OTHERS)
config.background_color = COL_BACKGROUND
config.frame_rate = 60
config.pixel_height = 1080
config.pixel_width = 1920
# config.media_dir = "C:/manim_output" # Ensure this path is ASCII if needed


# =================================
# Main Scene: Heisenberg Uncertainty Principle Stated
# =================================

class HeisenbergPrincipleScene(Scene):
    """
    Trimmed and restyled scene focusing on stating the
    Heisenberg Uncertainty Principle equation and its meaning.
    Includes the Oscillation Analogy and Universal Principle section.
    VERSION 8: Fixed layout for SHM analogy section (clean transition, higher pos).
    Designed to follow the QuantumBridge scene.
    Approximate duration: 80-90 seconds.
    """

    def construct(self):
        """Main animation sequence"""
        self.state_the_principle()
        self.explain_core_meaning()
        self.show_oscillation_analogy()
        self.show_universal_principle()


    def state_the_principle(self):
        """Reveal the equation and define the terms"""
        # --- This function remains the same as v7 ---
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

        pos_box = Rectangle(width=5.5, height=2.8, color=COL_POSITION, fill_opacity=0.1, fill_color=COL_POSITION).round_corners(0.2)
        pos_title = MathTex(r"\Delta x =", r"\text{ Uncertainty in }", r"\text{POSITION}", font_size=28).set_color_by_tex("POSITION", COL_POSITION)
        pos_desc = Text('"Where is it?"', font_size=20, color=GRAY, slant=ITALIC)
        pos_units = Text("Units: meters (m)", font_size=20, color=COL_TEXT)
        pos_content = VGroup(pos_title, pos_desc, pos_units).arrange(DOWN, buff=0.25).move_to(pos_box)
        pos_display = VGroup(pos_box, pos_content).shift(LEFT * 4.5 + DOWN * 0.5)

        mom_box = Rectangle(width=5.5, height=2.8, color=COL_MOMENTUM, fill_opacity=0.1, fill_color=COL_MOMENTUM).round_corners(0.2)
        mom_title = MathTex(r"\Delta p =", r"\text{ Uncertainty in }", r"\text{MOMENTUM}", font_size=28).set_color_by_tex("MOMENTUM", COL_MOMENTUM)
        mom_desc = Text('"How fast & where?"', font_size=20, color=GRAY, slant=ITALIC)
        mom_units = Text("Units: kg·m/s", font_size=20, color=COL_TEXT)
        mom_content = VGroup(mom_title, mom_desc, mom_units).arrange(DOWN, buff=0.25).move_to(mom_box)
        mom_display = VGroup(mom_box, mom_content).shift(RIGHT * 4.5 + DOWN * 0.5)

        hbar_box = Rectangle(width=7, height=2.2, color=COL_CONSTANT, fill_opacity=0.1, fill_color=COL_CONSTANT).round_corners(0.2)
        hbar_title = MathTex(r"\hbar = \text{Reduced Planck's Constant}", font_size=28, color=COL_CONSTANT)
        hbar_value = MathTex(r"\hbar = \frac{h}{2\pi} \approx 1.055 \times 10^{-34} \text{ J·s}", font_size=24, color=COL_TEXT)
        hbar_content = VGroup(hbar_title, hbar_value).arrange(DOWN, buff=0.25).move_to(hbar_box)
        hbar_display = VGroup(hbar_box, hbar_content).shift(DOWN * 3.0)

        self.play(AnimationGroup(FadeIn(pos_display, shift=UP), FadeIn(mom_display, shift=UP), FadeIn(hbar_display, shift=UP), lag_ratio=0.4), run_time=2.5)
        self.wait(4)

        self.definitions = VGroup(pos_display, mom_display, hbar_display)
        self.main_equation = main_equation
        self.title_text = title
        # --- End unchanged function ---

    def explain_core_meaning(self):
        """Explain the core trade-off and nature of the principle"""
        # --- This function remains the same as v7 ---
        self.play(FadeOut(self.definitions), run_time=1)
        # Keep title and main equation on screen for context
        # self.play(self.main_equation.animate.center().scale(1.3 / 0.7), run_time=1)
        self.play(self.main_equation.animate.next_to(self.title_text, DOWN, buff=0.5).scale(1.1), run_time=1) # Keep equation below title
        self.wait(1)

        point1_text = Text("The product can NEVER be zero!", font_size=28, color=COL_UNCERTAIN, weight=BOLD).next_to(self.main_equation, DOWN, buff=0.7)
        point1_subtext = Text("(Meaning: Perfect knowledge of BOTH is impossible)", font_size=24, color=GRAY, slant=ITALIC).next_to(point1_text, DOWN, buff=0.2)
        point1_group = VGroup(point1_text, point1_subtext)
        self.play(Write(point1_group), run_time=1.5)
        self.wait(2.5)

        tradeoff_tex = MathTex(r"\text{If }", r"\Delta x \downarrow", r"\text{ (more certain position) }", r"\implies", r"\Delta p \uparrow", r"\text{ (less certain momentum)}", font_size=32)
        tradeoff_tex.set_color_by_tex(r"\Delta x", COL_POSITION)
        tradeoff_tex.set_color_by_tex(r"\Delta p", COL_MOMENTUM)
        tradeoff_tex.next_to(self.main_equation, DOWN, buff=0.8)
        self.play(ReplacementTransform(point1_group, tradeoff_tex), run_time=1.5)
        self.wait(3)

        point3_text = Text("This isn't a measurement flaw...", font_size=28, color=COL_TEXT, weight=BOLD).next_to(self.main_equation, DOWN, buff=0.8)
        point3_subtext = Text("...it's a fundamental property of WAVES applied to matter!", font_size=28, color=COL_QUANTUM, slant=ITALIC).next_to(point3_text, DOWN, buff=0.2)
        point3_group = VGroup(point3_text, point3_subtext)
        self.play(ReplacementTransform(tradeoff_tex, point3_group), run_time=1.5)
        self.wait(4)

        self.final_point_group = point3_group # Store only the last group for fade out
        # Store main title and equation too
        self.main_elements_to_fade = VGroup(self.title_text, self.main_equation, self.final_point_group)
        # --- End unchanged function (except storing elements) ---

    # --- MODIFIED: Adjustments to Oscillation Analogy Layout (Clean Transition) ---
    def show_oscillation_analogy(self):
        """Shows the KE/PE trade-off graph as an analogy (Layout v5 - Clean Transition)."""

        # ** FIX: Fade out ALL previous elements for a clean slate **
        self.play(FadeOut(self.main_elements_to_fade), run_time=1.0)
        self.wait(0.5)

        # Position title at the top
        analogy_title = Text("An Analogy: Simple Harmonic Motion", font_size=30, weight=BOLD, color=COL_TEXT).to_edge(UP, buff=0.5) # Position like a main title
        self.play(Write(analogy_title))

        # Graph setup (using previous smaller sizes)
        axes = Axes(
            x_range=[-1.1, 1.1, 0.5], y_range=[0, 1.1, 0.5],
            x_length=5.0, y_length=3.0,
            axis_config={"color": COL_GRAPH, "stroke_width": 2},
            x_axis_config={"numbers_to_include": [-1, 0, 1], "include_tip": False, "font_size": 16},
            y_axis_config={"numbers_to_include": [0.5, 1], "include_tip": False, "font_size": 16},
            tips=False,
        )
        x_label = axes.get_x_axis_label(MathTex(r"x / x_0", font_size=20))
        y_label = axes.get_y_axis_label(MathTex(r"E / E_{Total}", font_size=20)).shift(LEFT*0.4)
        # Position graph group below title
        graph_group = VGroup(axes, x_label, y_label).next_to(analogy_title, DOWN, buff=0.4) # Slightly larger buff

        # Plot curves
        ke_graph = axes.plot(lambda x: 1 - x**2, x_range=[-1, 1], color=COL_KE, stroke_width=2)
        ke_label = MathTex("KE", color=COL_KE, font_size=22).next_to(axes.c2p(0, 1), LEFT, buff=0.1)
        pe_graph = axes.plot(lambda x: x**2, x_range=[-1, 1], color=COL_PE, stroke_width=2)
        pe_label = MathTex("PE", color=COL_PE, font_size=22).next_to(axes.c2p(0.8, 0.64), UR, buff=0.1)
        total_energy_line = axes.plot(lambda x: 1, x_range=[-1.1, 1.1], color=GRAY, stroke_width=1)
        te_label = MathTex("E_{Total}", color=GRAY, font_size=18).next_to(axes.c2p(1.1, 1), RIGHT, buff=0.1)

        self.play(Create(graph_group), run_time=1.5)
        self.play(Create(pe_graph), Write(pe_label), run_time=1)
        self.play(Create(ke_graph), Write(ke_label), run_time=1)
        self.play(Create(total_energy_line), Write(te_label), run_time=1)
        self.wait(2)

        # Explanation Text (Positioned closer to graph)
        explanation = Text(
            "In SHM, Energy shifts between Kinetic (KE) and Potential (PE).\n"
            "Maximum KE means zero PE, and vice versa.",
            font_size=20, line_spacing=1.3, color=COL_TEXT
        ).next_to(graph_group, DOWN, buff=0.3)

        analogy = Text(
             "Similarly, in Quantum Mechanics, certainty 'shifts'.\n"
             "Certainty in Position 'costs' certainty in Momentum.",
             font_size=22, line_spacing=1.3, color=COL_QUANTUM, weight=BOLD
        ).next_to(explanation, DOWN, buff=0.3)

        self.play(Write(explanation), run_time=2)
        self.wait(1)
        self.play(Write(analogy), run_time=2)
        self.wait(4)

        # Store elements to fade out for the NEXT transition
        self.oscillation_elements = VGroup(
            analogy_title, graph_group,
            ke_graph, pe_graph, total_energy_line,
            ke_label, pe_label, te_label,
            explanation, analogy
        )
        # Nothing needs to be kept this time
        # self.main_elements_to_keep = VGroup(self.title_text, self.main_equation)
    # --- End MODIFIED section ---

    # --- MODIFIED: Adjustments to Universal Principle Layout ---
    def show_universal_principle(self):
        """Shows the universal wave principle analogies (Layout v4 - Clean Transition)."""

        # ** FIX: Fade out oscillation elements completely **
        self.play(FadeOut(self.oscillation_elements), run_time=1.0)
        self.wait(0.5)

        # Position title at top
        universal_title = Text("A Universal Wave Principle", font_size=32, weight=BOLD, color=COL_TEXT).to_edge(UP, buff=0.5) # Position like main title
        self.play(Write(universal_title))

        # --- Create Analogy Boxes (Adjusted Spacing and Y-position) ---
        box_scale = 0.60
        box_y_pos = DOWN * 0.5 # Shifted UP further

        music_box = self.create_analogy_box(
            "🎵 MUSIC", "Time-Frequency", r"\Delta t \cdot \Delta f \geq \frac{1}{4\pi}",
            "Short Note -> Unclear Pitch", COL_CLASSICAL
        ).scale(box_scale).shift(LEFT * 5.8 + box_y_pos)

        signal_box = self.create_analogy_box(
            "📡 SIGNALS", "Bandwidth-Duration", r"\Delta t \cdot \Delta f \geq \frac{1}{4\pi}",
            "Fast Data -> Wide Bandwidth", COL_SIGNAL
        ).scale(box_scale).shift(box_y_pos) # Centered

        quantum_box = self.create_analogy_box(
            "⚛️ QUANTUM", "Position-Momentum", r"\Delta x \cdot \Delta p \geq \frac{\hbar}{2}",
            "Localized -> Uncertain Momentum", COL_QUANTUM
        ).scale(box_scale).shift(RIGHT * 5.8 + box_y_pos)

        self.play(
            AnimationGroup(FadeIn(music_box, shift=UP), FadeIn(signal_box, shift=UP), FadeIn(quantum_box, shift=UP), lag_ratio=0.3),
            run_time=2.0
        )
        self.wait(3.5)

        # --- Unified Message (Repositioned Higher, smaller text) ---
        self.play(
            FadeOut(music_box), FadeOut(signal_box), FadeOut(quantum_box),
            # Keep universal_title for context
            run_time=1.0
        )

        unified_message1 = Text("All arise from the SAME mathematical principle of waves:", font_size=24, color=COL_TEXT, weight=BOLD)
        unified_message1.next_to(universal_title, DOWN, buff=0.5) # Position below title

        unified_message2 = Text(
            "Localizing a wave in one domain (like time or position)\n"
            "requires a spread in the corresponding domain (like frequency or momentum).",
            font_size=22, color=GRAY, slant=ITALIC, line_spacing=1.3
        ).next_to(unified_message1, DOWN, buff=0.3)

        final_comparison = VGroup(
            MathTex(r"\text{Classical Waves: } \Delta t \cdot \Delta f \geq \frac{1}{4\pi}", font_size=28, color=COL_CLASSICAL),
            MathTex(r"\text{Quantum Matter Waves: } \Delta x \cdot \Delta p \geq \frac{\hbar}{2}", font_size=28, color=COL_QUANTUM),
             Text("Same mathematics, different variables!", font_size=24, color=COL_TEXT, slant=ITALIC)
        ).arrange(DOWN, buff=0.4).next_to(unified_message2, DOWN, buff=0.4)


        self.play(Write(unified_message1), run_time=1.5)
        self.play(Write(unified_message2), run_time=2.0)
        self.wait(1)
        self.play(Write(final_comparison), run_time=2.5)
        # Removed the UP shift, position relative to elements above
        self.wait(4)

        # Final Cleanup
        self.play(
             FadeOut(universal_title), # Fade out the section title
             FadeOut(unified_message1),
             FadeOut(unified_message2),
             FadeOut(final_comparison),
             run_time=1.5
        )


    def create_analogy_box(self, title, subtitle, equation, description, color):
        """Helper to create smaller analogy boxes."""
        # --- Using values from v5 ---
        box = RoundedRectangle(width=4.5, height=3.8, corner_radius=0.15, fill_color=color, fill_opacity=0.1, stroke_color=color, stroke_width=3)
        title_text = Text(title, font_size=24, weight=BOLD, color=COL_TEXT)
        subtitle_text = Text(subtitle, font_size=18, color=GRAY)
        equation_tex = MathTex(equation, font_size=24, color=COL_TEXT)
        desc_text = Text(description, font_size=16, color=COL_TEXT)
        content = VGroup(title_text, subtitle_text, equation_tex, desc_text).arrange(DOWN, buff=0.3)
        content.move_to(box)
        return VGroup(box, content)
    # --- End MODIFIED section ---

# Example usage (render this scene directly)
# Command: manim -pql your_script_name.py HeisenbergPrincipleScene
