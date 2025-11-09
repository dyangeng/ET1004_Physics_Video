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
# Color Palette and Configuration
# =================================
COL_BACKGROUND = BLACK
COL_GRAPH = WHITE
COL_DATA = ORANGE
COL_TEXT = WHITE
COL_POSITION = BLUE_D
COL_MOMENTUM = RED_E
COL_CONSTANT = GREEN_E
COL_CERTAIN = GREEN
COL_UNCERTAIN = RED
COL_QUANTUM = PURPLE
COL_KE = BLUE_E
COL_PE = RED_E
COL_CLASSICAL = BLUE_D
COL_SIGNAL = ORANGE

# Manim configuration
config.background_color = COL_BACKGROUND
config.frame_rate = 60
config.pixel_height = 1080
config.pixel_width = 1920

# =================================
# Main Scene: Heisenberg Uncertainty Principle
# =================================

class HeisenbergPrincipleScene(Scene):
    """
    Enhanced scene with squeeze animation and h-bar transformation.
    Includes critical fix for momentum description.
    """

    def construct(self):
        """Main animation sequence"""
        self.state_the_principle()
        self.show_squeeze_animation()
        self.show_hbar_transformation()
        self.explain_core_meaning()
        self.show_oscillation_analogy()
        self.show_universal_principle()

    def state_the_principle(self):
        """Reveal the equation and define the terms with FIXED momentum description"""
        title = Text(
            "This is the Heisenberg Uncertainty Principle", 
            font_size=42, 
            weight=BOLD, 
            color=COL_TEXT
        ).to_edge(UP, buff=0.7)
        self.play(Write(title), run_time=1.5)

        main_equation = MathTex(
            r"\Delta x", r"\cdot", r"\Delta p", r"\geq", r"\frac{\hbar}{2}", 
            font_size=84, 
            color=COL_DATA
        ).next_to(title, DOWN, buff=0.7)
        main_equation.set_color_by_tex(r"\Delta x", COL_POSITION)
        main_equation.set_color_by_tex(r"\Delta p", COL_MOMENTUM)
        main_equation.set_color_by_tex(r"\hbar", COL_CONSTANT)

        self.play(Write(main_equation), run_time=2)
        self.wait(1)
        self.play(
            main_equation.animate.scale(0.7).to_edge(UP, buff=1.0), 
            run_time=1
        )
        self.wait(0.5)

        # Position box
        pos_box = Rectangle(
            width=5.5, height=2.8, 
            color=COL_POSITION, 
            fill_opacity=0.1, 
            fill_color=COL_POSITION
        ).round_corners(0.2)
        pos_title = MathTex(
            r"\Delta x =", r"\text{ Uncertainty in }", r"\text{POSITION}", 
            font_size=28
        ).set_color_by_tex("POSITION", COL_POSITION)
        pos_desc = Text(
            '"Where is it?"', 
            font_size=20, 
            color=GRAY, 
            slant=ITALIC
        )
        pos_units = Text("Units: meters (m)", font_size=20, color=COL_TEXT)
        pos_content = VGroup(pos_title, pos_desc, pos_units).arrange(DOWN, buff=0.25).move_to(pos_box)
        pos_display = VGroup(pos_box, pos_content).shift(LEFT * 4.5 + DOWN * 0.5)

        # Momentum box - CRITICAL FIX HERE
        mom_box = Rectangle(
            width=5.5, height=2.8, 
            color=COL_MOMENTUM, 
            fill_opacity=0.1, 
            fill_color=COL_MOMENTUM
        ).round_corners(0.2)
        mom_title = MathTex(
            r"\Delta p =", r"\text{ Uncertainty in }", r"\text{MOMENTUM}", 
            font_size=28
        ).set_color_by_tex("MOMENTUM", COL_MOMENTUM)
        mom_desc = Text(
            '"How fast is it?"',  # FIXED: Changed from "How fast & where?"
            font_size=20, 
            color=GRAY, 
            slant=ITALIC
        )
        mom_units = Text("Units: kg·m/s", font_size=20, color=COL_TEXT)
        mom_content = VGroup(mom_title, mom_desc, mom_units).arrange(DOWN, buff=0.25).move_to(mom_box)
        mom_display = VGroup(mom_box, mom_content).shift(RIGHT * 4.5 + DOWN * 0.5)

        # h-bar box
        hbar_box = Rectangle(
            width=7, height=2.2, 
            color=COL_CONSTANT, 
            fill_opacity=0.1, 
            fill_color=COL_CONSTANT
        ).round_corners(0.2)
        hbar_title = MathTex(
            r"\hbar = \text{Reduced Planck's Constant}", 
            font_size=28, 
            color=COL_CONSTANT
        )
        hbar_value = MathTex(
            r"\hbar = \frac{h}{2\pi} \approx 1.055 \times 10^{-34} \text{ J·s}", 
            font_size=24, 
            color=COL_TEXT
        )
        hbar_content = VGroup(hbar_title, hbar_value).arrange(DOWN, buff=0.25).move_to(hbar_box)
        hbar_display = VGroup(hbar_box, hbar_content).shift(DOWN * 3.0)

        self.play(
            AnimationGroup(
                FadeIn(pos_display, shift=UP), 
                FadeIn(mom_display, shift=UP), 
                FadeIn(hbar_display, shift=UP), 
                lag_ratio=0.4
            ), 
            run_time=2.5
        )
        self.wait(4)

        self.definitions = VGroup(pos_display, mom_display, hbar_display)
        self.main_equation = main_equation
        self.title_text = title

    def show_squeeze_animation(self):
        """NEW: Visualize the inverse relationship with the 'squeeze' animation"""
        self.play(FadeOut(self.definitions), run_time=1)
        self.wait(0.5)

        # Title for this section
        squeeze_title = Text(
            "The Trade-off Visualized", 
            font_size=32, 
            weight=BOLD, 
            color=COL_TEXT
        ).next_to(self.main_equation, DOWN, buff=0.5)
        self.play(Write(squeeze_title), run_time=1)
        self.wait(0.5)

        # Particle representation
        particle = Dot(color=YELLOW, radius=0.08).shift(UP * 0.5)
        
        # Value tracker for animation
        width_tracker = ValueTracker(4.0)
        
        # Position uncertainty box (always redrawn based on tracker)
        position_box = always_redraw(lambda: Rectangle(
            width=width_tracker.get_value(),
            height=0.8,
            color=COL_POSITION,
            fill_opacity=0.2,
            fill_color=COL_POSITION
        ).move_to(particle.get_center()))
        
        position_label = MathTex(r"\Delta x", color=COL_POSITION, font_size=32).next_to(particle, UP, buff=0.5)
        
        # Momentum uncertainty box (inverse relationship)
        momentum_box = always_redraw(lambda: Rectangle(
            width=min(8.0, 16.0 / width_tracker.get_value()),  # Inverse relationship
            height=0.8,
            color=COL_MOMENTUM,
            fill_opacity=0.2,
            fill_color=COL_MOMENTUM
        ).shift(DOWN * 1.5))
        
        momentum_label = MathTex(r"\Delta p", color=COL_MOMENTUM, font_size=32).next_to(momentum_box, DOWN, buff=0.3)
        
        # Create all elements
        self.play(
            FadeIn(particle),
            Create(position_box),
            Write(position_label),
            run_time=1.5
        )
        self.wait(0.5)
        
        self.play(
            Create(momentum_box),
            Write(momentum_label),
            run_time=1.5
        )
        self.wait(1)
        
        # Annotation
        annotation = Text(
            "As position uncertainty decreases...\nmomentum uncertainty increases!",
            font_size=22,
            color=GRAY,
            slant=ITALIC,
            line_spacing=1.2
        ).to_edge(DOWN, buff=0.5)
        self.play(Write(annotation), run_time=1.5)
        self.wait(0.5)
        
        # Squeeze animation - shrink position, grow momentum
        self.play(
            width_tracker.animate.set_value(1.0),
            run_time=3,
            rate_func=linear
        )
        self.wait(2)
        
        # Expand back
        self.play(
            width_tracker.animate.set_value(4.0),
            run_time=2,
            rate_func=linear
        )
        self.wait(2)
        
        # Cleanup
        self.play(
            FadeOut(particle),
            FadeOut(position_box),
            FadeOut(position_label),
            FadeOut(momentum_box),
            FadeOut(momentum_label),
            FadeOut(squeeze_title),
            FadeOut(annotation),
            run_time=1
        )

    def show_hbar_transformation(self):
        """NEW: Animate the equivalence between h-bar/2 and h/4π forms"""
        transform_title = Text(
            "Two Forms, Same Principle",
            font_size=32,
            weight=BOLD,
            color=COL_TEXT
        ).next_to(self.main_equation, DOWN, buff=0.5)
        self.play(Write(transform_title), run_time=1)
        self.wait(0.5)

        # Show both forms side by side
        form1 = MathTex(
            r"\Delta x \cdot \Delta p \geq \frac{\hbar}{2}",
            font_size=48,
            color=COL_DATA
        ).shift(UP * 0.5)
        form1.set_color_by_tex(r"\hbar", COL_CONSTANT)

        self.play(Write(form1), run_time=1.5)
        self.wait(1)

        # Show the substitution
        explanation = Text(
            "Let's substitute the definition of ℏ",
            font_size=24,
            color=GRAY,
            slant=ITALIC
        ).next_to(form1, DOWN, buff=0.5)
        self.play(Write(explanation), run_time=1)
        self.wait(1)

        # Show substitution step
        form2 = MathTex(
            r"\Delta x \cdot \Delta p \geq \frac{h/(2\pi)}{2}",
            font_size=48,
            color=COL_DATA
        ).move_to(form1)
        self.play(ReplacementTransform(form1, form2), run_time=1.5)
        self.wait(1)

        # Simplify
        simplify_text = Text(
            "Simplifying...",
            font_size=24,
            color=GRAY,
            slant=ITALIC
        ).move_to(explanation)
        self.play(ReplacementTransform(explanation, simplify_text), run_time=0.8)
        self.wait(0.5)

        # Final form
        form3 = MathTex(
            r"\Delta x \cdot \Delta p \geq \frac{h}{4\pi}",
            font_size=48,
            color=COL_DATA
        ).move_to(form2)
        self.play(ReplacementTransform(form2, form3), run_time=1.5)
        self.wait(1)

        # Show equivalence
        conclusion = Text(
            "Both forms are mathematically equivalent!",
            font_size=26,
            color=COL_CERTAIN,
            weight=BOLD
        ).move_to(simplify_text)
        self.play(ReplacementTransform(simplify_text, conclusion), run_time=1)
        self.wait(2)

        # Cleanup
        self.play(
            FadeOut(form3),
            FadeOut(transform_title),
            FadeOut(conclusion),
            run_time=1
        )

    def explain_core_meaning(self):
        """Explain the core trade-off and nature of the principle"""
        self.play(
            self.main_equation.animate.next_to(self.title_text, DOWN, buff=0.5).scale(1.1), 
            run_time=1
        )
        self.wait(1)

        point1_text = Text(
            "The product can NEVER be zero!", 
            font_size=28, 
            color=COL_UNCERTAIN, 
            weight=BOLD
        ).next_to(self.main_equation, DOWN, buff=0.7)
        point1_subtext = Text(
            "(Meaning: Perfect knowledge of BOTH is impossible)", 
            font_size=24, 
            color=GRAY, 
            slant=ITALIC
        ).next_to(point1_text, DOWN, buff=0.2)
        point1_group = VGroup(point1_text, point1_subtext)
        self.play(Write(point1_group), run_time=1.5)
        self.wait(2.5)

        tradeoff_tex = MathTex(
            r"\text{If }", r"\Delta x \downarrow", 
            r"\text{ (more certain position) }", r"\implies", 
            r"\Delta p \uparrow", r"\text{ (less certain momentum)}", 
            font_size=32
        )
        tradeoff_tex.set_color_by_tex(r"\Delta x", COL_POSITION)
        tradeoff_tex.set_color_by_tex(r"\Delta p", COL_MOMENTUM)
        tradeoff_tex.next_to(self.main_equation, DOWN, buff=0.8)
        self.play(ReplacementTransform(point1_group, tradeoff_tex), run_time=1.5)
        self.wait(3)

        point3_text = Text(
            "This isn't a measurement flaw...", 
            font_size=28, 
            color=COL_TEXT, 
            weight=BOLD
        ).next_to(self.main_equation, DOWN, buff=0.8)
        point3_subtext = Text(
            "...it's a fundamental property of WAVES applied to matter!", 
            font_size=28, 
            color=COL_QUANTUM, 
            slant=ITALIC
        ).next_to(point3_text, DOWN, buff=0.2)
        point3_group = VGroup(point3_text, point3_subtext)
        self.play(ReplacementTransform(tradeoff_tex, point3_group), run_time=1.5)
        self.wait(4)

        self.final_point_group = point3_group
        self.main_elements_to_fade = VGroup(self.title_text, self.main_equation, self.final_point_group)

    def show_oscillation_analogy(self):
        """Shows the KE/PE trade-off graph as an analogy"""
        self.play(FadeOut(self.main_elements_to_fade), run_time=1.0)
        self.wait(0.5)

        analogy_title = Text(
            "An Analogy: Simple Harmonic Motion", 
            font_size=30, 
            weight=BOLD, 
            color=COL_TEXT
        ).to_edge(UP, buff=0.5)
        self.play(Write(analogy_title))

        # Graph setup
        axes = Axes(
            x_range=[-1.1, 1.1, 0.5], 
            y_range=[0, 1.1, 0.5],
            x_length=5.0, 
            y_length=3.0,
            axis_config={"color": COL_GRAPH, "stroke_width": 2},
            x_axis_config={"numbers_to_include": [-1, 0, 1], "include_tip": False, "font_size": 16},
            y_axis_config={"numbers_to_include": [0.5, 1], "include_tip": False, "font_size": 16},
            tips=False,
        )
        x_label = axes.get_x_axis_label(MathTex(r"x / x_0", font_size=20))
        y_label = axes.get_y_axis_label(MathTex(r"E / E_{Total}", font_size=20)).shift(LEFT * 0.4)
        graph_group = VGroup(axes, x_label, y_label).next_to(analogy_title, DOWN, buff=0.4)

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

        # Explanation Text
        explanation = Text(
            "In SHM, Energy shifts between Kinetic (KE) and Potential (PE).\n"
            "Maximum KE means zero PE, and vice versa.",
            font_size=20, 
            line_spacing=1.3, 
            color=COL_TEXT
        ).next_to(graph_group, DOWN, buff=0.3)

        analogy = Text(
            "Similarly, in Quantum Mechanics, certainty 'shifts'.\n"
            "Certainty in Position 'costs' certainty in Momentum.",
            font_size=22, 
            line_spacing=1.3, 
            color=COL_QUANTUM, 
            weight=BOLD
        ).next_to(explanation, DOWN, buff=0.3)

        self.play(Write(explanation), run_time=2)
        self.wait(1)
        self.play(Write(analogy), run_time=2)
        self.wait(4)

        self.oscillation_elements = VGroup(
            analogy_title, graph_group,
            ke_graph, pe_graph, total_energy_line,
            ke_label, pe_label, te_label,
            explanation, analogy
        )

    def show_universal_principle(self):
        """Shows the universal wave principle analogies"""
        self.play(FadeOut(self.oscillation_elements), run_time=1.0)
        self.wait(0.5)

        universal_title = Text(
            "A Universal Wave Principle", 
            font_size=32, 
            weight=BOLD, 
            color=COL_TEXT
        ).to_edge(UP, buff=0.5)
        self.play(Write(universal_title))

        # Create Analogy Boxes
        box_scale = 0.60
        box_y_pos = DOWN * 0.5

        music_box = self.create_analogy_box(
            "🎵 MUSIC", "Time-Frequency", r"\Delta t \cdot \Delta f \geq \frac{1}{4\pi}",
            "Short Note → Unclear Pitch", COL_CLASSICAL
        ).scale(box_scale).shift(LEFT * 4 + box_y_pos)

        signal_box = self.create_analogy_box(
            "📡 SIGNALS", "Bandwidth-Duration", r"\Delta t \cdot \Delta f \geq \frac{1}{4\pi}",
            "Fast Data → Wide Bandwidth", COL_SIGNAL
        ).scale(box_scale).shift(box_y_pos)

        quantum_box = self.create_analogy_box(
            "⚛️ QUANTUM", "Position-Momentum", r"\Delta x \cdot \Delta p \geq \frac{\hbar}{2}",
            "Localized → Uncertain Momentum", COL_QUANTUM
        ).scale(box_scale).shift(RIGHT * 4 + box_y_pos)

        self.play(
            AnimationGroup(
                FadeIn(music_box, shift=UP), 
                FadeIn(signal_box, shift=UP), 
                FadeIn(quantum_box, shift=UP), 
                lag_ratio=0.3
            ),
            run_time=2.0
        )
        self.wait(3.5)

        # Unified Message
        self.play(
            FadeOut(music_box), 
            FadeOut(signal_box), 
            FadeOut(quantum_box),
            run_time=1.0
        )

        unified_message1 = Text(
            "All arise from the SAME mathematical principle of waves:", 
            font_size=24, 
            color=COL_TEXT, 
            weight=BOLD
        )
        unified_message1.next_to(universal_title, DOWN, buff=0.5)

        unified_message2 = Text(
            "Localizing a wave in one domain (like time or position)\n"
            "requires a spread in the corresponding domain (like frequency or momentum).",
            font_size=22, 
            color=GRAY, 
            slant=ITALIC, 
            line_spacing=1.3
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
        self.wait(4)

        # Final Cleanup
        self.play(
            FadeOut(universal_title),
            FadeOut(unified_message1),
            FadeOut(unified_message2),
            FadeOut(final_comparison),
            run_time=1.5
        )

    def create_analogy_box(self, title, subtitle, equation, description, color):
        """Helper to create analogy boxes"""
        box = RoundedRectangle(
            width=4.5, height=3.8, 
            corner_radius=0.15, 
            fill_color=color, 
            fill_opacity=0.1, 
            stroke_color=color, 
            stroke_width=3
        )
        title_text = Text(title, font_size=24, weight=BOLD, color=COL_TEXT)
        subtitle_text = Text(subtitle, font_size=18, color=GRAY)
        equation_tex = MathTex(equation, font_size=24, color=COL_TEXT)
        desc_text = Text(description, font_size=16, color=COL_TEXT)
        content = VGroup(title_text, subtitle_text, equation_tex, desc_text).arrange(DOWN, buff=0.3)
        content.move_to(box)
        return VGroup(box, content)
