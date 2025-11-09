from manim import (
    Scene,
    MathTex,
    Text,
    VGroup,
    Circle,
    Dot,
    Arrow,
    DashedLine,
    Line,
    Create,
    FadeIn,
    FadeOut,
    Write,
    MoveAlongPath,
    # Removed SpiralIn - Use ParametricFunction directly
    ParametricFunction,
    Group,
    config,
    UP, DOWN, LEFT, RIGHT, IN, OUT, PI, TAU,
    BOLD, ITALIC,
    BLUE_D, BLUE_E, RED_E, RED, GREEN_E, GREEN, YELLOW, ORANGE,
    PURPLE, BLACK, WHITE, DARK_GRAY, GRAY, LIGHT_GRAY,
    rate_functions, linear # Added necessary imports
)
import numpy as np

# =================================
# Color Palette and Configuration (MATCHING OTHERS)
# =================================
COL_BACKGROUND = BLACK
COL_GRAPH = WHITE
COL_DATA = ORANGE
COL_TEXT = WHITE
COL_POSITION = BLUE_D
COL_MOMENTUM = RED_E
COL_CONSTANT = GREEN_E
COL_QUANTUM = PURPLE
COL_ATOM_NUCLEUS = RED
COL_ATOM_ELECTRON = BLUE_E
COL_CLASSICAL_PATH = GRAY

# Manim configuration
config.background_color = COL_BACKGROUND
config.frame_rate = 60
config.pixel_height = 1080
config.pixel_width = 1920
# config.media_dir = "C:/manim_output"


# =================================
# Main Scene: Conclusion and Application
# =================================

class ConclusionScene(Scene):
    """
    Final scene covering the application to atomic stability,
    the overall conclusion linking back to the course,
    and the final credits screen.
    VERSION 2: Layout adjustments for clarity and fit.
    """

    def construct(self):
        # Section 1: Application - Atomic Stability
        self.show_atomic_stability()

        # Section 2: Overall Conclusion
        self.show_final_conclusion()

        # Section 3: Credits Screen
        self.show_credits()

    def show_atomic_stability(self):
        """Explains why atoms are stable due to the uncertainty principle."""

        title = Text("Why Does This Matter?", font_size=36, weight=BOLD, color=COL_TEXT).to_edge(UP, buff=0.5) # Reduced font size slightly
        subtitle = Text("Application: Atomic Stability", font_size=28, color=GRAY).next_to(title, DOWN, buff=0.2) # Reduced font size
        title_group = VGroup(title, subtitle)
        self.play(Write(title_group))
        self.wait(2)
        self.play(FadeOut(title_group))  # Fade out titles after 2 seconds

        # --- Simple Atom Model ---
        nucleus = Dot(radius=0.10, color=COL_ATOM_NUCLEUS) # Slightly smaller
        electron_orbit_radius = 1.6 # Reduced radius
        electron_orbit = Circle(radius=electron_orbit_radius, color=COL_ATOM_ELECTRON, stroke_width=2)
        electron = Dot(point=electron_orbit.point_from_proportion(0), radius=0.05, color=COL_ATOM_ELECTRON) # Smaller

        atom = VGroup(nucleus, electron_orbit, electron).center().shift(UP*1.2) # Shifted up more to make room

        # --- Classical Collapse (Hypothetical) ---
        classical_problem_text = Text(
            "Classically, electron (–) should spiral\ninto the nucleus (+), collapsing atoms!", # Shortened text
            font_size=22, line_spacing=1.3, color=COL_CLASSICAL_PATH # Smaller font
        ).next_to(atom, UP, buff=0.3).shift(LEFT*3.5) # Reduced buff to move text closer to atom

        # Define the spiral path using ParametricFunction
        decay_rate = 0.5 # Slightly faster decay
        spiral_t_max = 1.8 # Shorter duration
        spiral_path = ParametricFunction(
            lambda t: atom.get_center() + np.array([
                electron_orbit_radius * np.exp(-decay_rate * t) * np.cos(4*TAU * t), # More turns
                electron_orbit_radius * np.exp(-decay_rate * t) * np.sin(4*TAU * t),
                0
            ]),
            t_range = [0, spiral_t_max],
            stroke_width=1.5, # Thinner line
            color=COL_CLASSICAL_PATH
        )

        self.play(FadeIn(atom), Write(classical_problem_text), run_time=1.5)
        self.play(MoveAlongPath(electron, spiral_path, rate_func=rate_functions.ease_in_quad), run_time=3.5) # Adjusted timing & rate func
        self.wait(1)

        # --- Quantum Fix ---
        electron.move_to(electron_orbit.point_from_proportion(0)) # Reset position
        self.play(FadeOut(classical_problem_text), FadeOut(spiral_path), run_time=0.5)

        quantum_fix_text_1 = Text("BUT: Uncertainty Principle!", # Shortened
                                  font_size=24, weight=BOLD, color=COL_QUANTUM)\
                                  .next_to(atom, UP, buff=0.6).align_to(title, LEFT) # Adjusted position

        # Position Uncertainty gets small
        dx_label = MathTex(r"\Delta x \downarrow", font_size=32, color=COL_POSITION) # Smaller font
        # Position label closer to nucleus
        dx_label.move_to(nucleus.get_center() + RIGHT*0.6 + UP*0.2)
        # Arrow points more clearly inwards
        dx_arrow = Arrow(atom.get_center() + LEFT*1.0, nucleus.get_center() + RIGHT*0.1, buff=0.15, color=COL_POSITION, stroke_width=3)

        # Momentum Uncertainty gets huge
        dp_label = MathTex(r"\Delta p \uparrow \uparrow", font_size=36, color=COL_MOMENTUM) # Smaller font
        dp_label.next_to(electron_orbit, RIGHT, buff=0.4) # Closer

        # Arrows showing momentum uncertainty (emanating slightly further out)
        momentum_arrows = VGroup()
        center_uncertainty = atom.get_center()
        for i in range(8): # Reduced arrows for less clutter
            angle = i * TAU / 8
            start_point = center_uncertainty + 0.2 * np.array([np.cos(angle), np.sin(angle), 0]) # Start slightly out
            arrow = Arrow(start_point, start_point + 1.0 * np.array([np.cos(angle), np.sin(angle), 0]), # Shorter arrows
                          buff=0, color=COL_MOMENTUM, stroke_width=2.5, max_tip_length_to_length_ratio=0.35)
            momentum_arrows.add(arrow)

        explanation_text = Text(
            "If Δx is small (near nucleus),", # Shortened
            font_size=22, color=COL_TEXT # Smaller font
        ).next_to(atom, DOWN, buff=0.4) # Adjusted position - reduced buff

        explanation_text_2 = Text(
             "then Δp becomes huge!", # Separate line
             font_size=22, color=COL_MOMENTUM # Color emphasis
         ).next_to(explanation_text, DOWN, buff=0.15) # Reduced buff

        result_text = Text(
            "Large Δp → High Energy → Electron resists collapse!\n" # More concise
            "Wave nature ensures stability.",
             font_size=22, line_spacing=1.2, color=GREEN_E, weight=BOLD # Smaller font and line spacing
        ).next_to(explanation_text_2, DOWN, buff=0.25) # Position below second explanation line

        # Animate Quantum Fix steps
        self.play(Write(quantum_fix_text_1), run_time=1.0)
        self.play(Create(dx_arrow), Write(dx_label), run_time=1.0)
        self.wait(0.5)
        self.play(Write(explanation_text), run_time=1.0)
        self.wait(0.2)
        self.play(Write(explanation_text_2), run_time=1.0)
        self.wait(0.5)
        # Show momentum arrows appearing suddenly
        self.play(Create(momentum_arrows), Write(dp_label), run_time=1.2)
        self.wait(1)
        # Show stable orbit
        self.play(Create(electron_orbit), run_time=0.5) # Bring back orbit if faded
        self.play(MoveAlongPath(electron, electron_orbit, rate_func=linear), run_time=3)
        self.play(Write(result_text), run_time=2.0)
        self.wait(3) # Hold stability explanation

        # Cleanup
        self.play(
            FadeOut(title_group), FadeOut(atom), FadeOut(quantum_fix_text_1),
            FadeOut(dx_label), FadeOut(dx_arrow), FadeOut(dp_label), FadeOut(momentum_arrows),
            FadeOut(explanation_text), FadeOut(explanation_text_2), FadeOut(result_text),
            FadeOut(electron_orbit), # Ensure orbit is faded
            run_time=1.5
        )


    def show_final_conclusion(self):
        """The overall concluding message linking back to the course."""

        # Position group higher to avoid bottom cutoff
        conc_group_center = UP * 0.5 # Shift everything up

        conc1 = Text("So, the Uncertainty Principle isn't just a strange rule...",
                     font_size=30, color=COL_TEXT, slant=ITALIC) # Smaller font
        conc2 = Text("...it's a direct extension of the WAVE MOTION\n"
                     "concepts from our ENG1004 course.",
                     font_size=34, color=COL_DATA, weight=BOLD, line_spacing=1.3) # Smaller font
        conc3 = Text("Proving that at its core,\n"
                     "everything in the universe behaves like a wave.",
                     font_size=30, color=COL_QUANTUM, line_spacing=1.3) # Smaller font

        conclusion_group = VGroup(conc1, conc2, conc3).arrange(DOWN, buff=0.6).move_to(conc_group_center) # Adjusted buff

        self.play(Write(conc1), run_time=2)
        self.wait(0.5)
        self.play(Write(conc2), run_time=3)
        self.wait(0.5)
        self.play(Write(conc3), run_time=3)
        self.wait(4)

        # Cleanup
        self.play(FadeOut(conclusion_group), run_time=1.0)


    def show_credits(self):
        """Displays the final credits screen."""

        title = Text("ENG1004 Video Project", font_size=36, weight=BOLD, color=COL_TEXT).to_edge(UP, buff=0.5) # Adjusted buff
        topic = Text("Topic: The Heisenberg Uncertainty Principle", font_size=28, color=GRAY).next_to(title, DOWN, buff=0.25) # Adjusted buff

        members_title = Text("Group Members & Contributions:", font_size=26, weight=BOLD, color=COL_TEXT).next_to(topic, DOWN, buff=0.7) # Adjusted buff and size

        # --- IMPORTANT: EDIT THIS SECTION ---
        contributions = VGroup( 
            Text("D.Y.E - Research, Animation, Actor", font_size=24, color=COL_TEXT), 
            Text("F.Z.Y - Editing, Script, Actor", font_size=24, color=COL_TEXT), 
            Text("N.T.Y.H - Research, Voice Over", font_size=24, color=COL_TEXT), 
            Text("R.H.N.O - Editing, Research, Actor", font_size=24, color=COL_TEXT), 
            Text("S.J - Subtitle, Script, Actor", font_size=24, color=COL_TEXT),
            Text("Y.H.T - Research, Script, Logistics", font_size=24, color=COL_TEXT), # Add more lines if needed, up to 6 ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(members_title, DOWN, buff=0.5)
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).next_to(members_title, DOWN, buff=0.4) # Adjusted buffs and size
        thanks = Text("Thank you for watching!", font_size=26, color=COL_DATA, slant=ITALIC).to_edge(DOWN, buff=0.5) # Adjusted buff and size

        self.play(Write(title), Write(topic))
        self.wait(0.5)
        self.play(Write(members_title))
        self.play(Write(contributions), run_time=3)
        self.wait(1)
        self.play(Write(thanks))
        self.wait(5)


# Example usage: manim -pql ConclusionScene_v2.py ConclusionScene

