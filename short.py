from manim import *
import numpy as np

# Color Configuration
COL_ELECTRON = BLUE_D
COL_BASKETBALL = ORANGE
COL_TEXT = WHITE
COL_BACKGROUND = BLACK

config.background_color = COL_BACKGROUND

class WavelengthScaleComparison(Scene):
    """
    Compares the de Broglie wavelength of an electron vs a basketball.
    Shows why quantum effects are observable for electrons but not basketballs.
    """
    
    def construct(self):
        # Title
        title = Text(
            "Scale Comparison: Why Quantum Effects Matter",
            font_size=36,
            weight=BOLD
        ).to_edge(UP, buff=0.4)
        self.play(Write(title), run_time=1.5)
        self.wait(0.5)
        
        # Question setup
        question = Text(
            "Why don't we see quantum effects with everyday objects?",
            font_size=26,
            color=GRAY,
            slant=ITALIC
        ).next_to(title, DOWN, buff=0.3)
        self.play(Write(question), run_time=1.5)
        self.wait(1)
        
        # Setup comparison - Electron vs Basketball
        self.show_electron_wavelength()
        self.wait(1)
        self.show_basketball_wavelength()
        self.wait(2)
        self.show_scale_revelation()
        self.wait(2)
        
    def show_electron_wavelength(self):
        """Show electron wavelength calculation and visualization"""
        
        # Electron section title
        electron_title = Text(
            "⚛️ ELECTRON",
            font_size=32,
            weight=BOLD,
            color=COL_ELECTRON
        ).shift(UP * 2.5 + LEFT * 4)
        
        # Electron specifications
        electron_specs = VGroup(
            Text("Mass: 9.11 × 10⁻³¹ kg", font_size=20),
            Text("Typical speed: ~10⁶ m/s", font_size=20),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(electron_title, DOWN, buff=0.3)
        
        self.play(
            Write(electron_title),
            Write(electron_specs),
            run_time=1.5
        )
        self.wait(0.5)
        
        # De Broglie wavelength formula
        wavelength_formula = MathTex(
            r"\lambda = \frac{h}{mv}",
            font_size=32
        ).next_to(electron_specs, DOWN, buff=0.4)
        
        self.play(Write(wavelength_formula), run_time=1)
        self.wait(0.5)
        
        # Calculation result
        electron_wavelength = MathTex(
            r"\lambda_e \approx 10^{-10} \text{ m}",
            font_size=36,
            color=COL_ELECTRON
        ).next_to(wavelength_formula, DOWN, buff=0.4)
        
        self.play(Write(electron_wavelength), run_time=1.5)
        self.wait(0.5)
        
        # Visual representation - Atom size scale
        atom_label = Text("≈ Size of an atom!", font_size=22, color=YELLOW, weight=BOLD).next_to(electron_wavelength, DOWN, buff=0.3)
        
        # Atom visualization (nucleus + electron cloud)
        atom_nucleus = Dot(radius=0.05, color=RED).shift(DOWN * 0.3 + LEFT * 4)
        atom_cloud = Circle(radius=0.5, color=COL_ELECTRON, stroke_width=2).move_to(atom_nucleus)
        atom_group = VGroup(atom_nucleus, atom_cloud)
        
        # Size indicator
        size_arrow = DoubleArrow(
            start=atom_cloud.get_left(),
            end=atom_cloud.get_right(),
            color=YELLOW,
            buff=0.1,
            stroke_width=2,
            tip_length=0.15
        ).shift(DOWN * 0.8)
        
        size_label = MathTex(r"10^{-10} \text{ m}", font_size=20, color=YELLOW).next_to(size_arrow, DOWN, buff=0.1)
        
        self.play(
            Write(atom_label),
            FadeIn(atom_group),
            Create(size_arrow),
            Write(size_label),
            run_time=1.5
        )
        self.wait(1)
        
        # Store for later
        self.electron_group = VGroup(
            electron_title, electron_specs, wavelength_formula,
            electron_wavelength, atom_label, atom_group, size_arrow, size_label
        )
        
    def show_basketball_wavelength(self):
        """Show basketball wavelength calculation and why it's negligible"""
        
        # Basketball section title
        basketball_title = Text(
            "🏀 BASKETBALL",
            font_size=32,
            weight=BOLD,
            color=COL_BASKETBALL
        ).shift(UP * 2.5 + RIGHT * 4)
        
        # Basketball specifications
        basketball_specs = VGroup(
            Text("Mass: 0.65 kg", font_size=20),
            Text("Speed: 10 m/s", font_size=20),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(basketball_title, DOWN, buff=0.3)
        
        self.play(
            Write(basketball_title),
            Write(basketball_specs),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Same formula
        wavelength_formula_ball = MathTex(
            r"\lambda = \frac{h}{mv}",
            font_size=32
        ).next_to(basketball_specs, DOWN, buff=0.4)
        
        self.play(Write(wavelength_formula_ball), run_time=1)
        self.wait(0.5)
        
        # Calculation result - absurdly small
        basketball_wavelength = MathTex(
            r"\lambda_b \approx 10^{-34} \text{ m}",
            font_size=36,
            color=COL_BASKETBALL
        ).next_to(wavelength_formula_ball, DOWN, buff=0.4)
        
        self.play(Write(basketball_wavelength), run_time=1.5)
        self.wait(0.5)
        
        # Completely negligible label
        negligible_label = Text(
            "Completely negligible!",
            font_size=22,
            color=RED,
            weight=BOLD,
            slant=ITALIC
        ).next_to(basketball_wavelength, DOWN, buff=0.3)
        
        # Basketball visual
        basketball = Circle(radius=0.4, color=COL_BASKETBALL, fill_opacity=0.3, stroke_width=3).shift(DOWN * 0.3 + RIGHT * 4)
        basketball_lines = VGroup(
            Arc(radius=0.4, angle=PI, color=COL_BASKETBALL, stroke_width=2).rotate(PI/2).move_to(basketball),
            Arc(radius=0.4, angle=PI, color=COL_BASKETBALL, stroke_width=2).rotate(-PI/2).move_to(basketball)
        )
        basketball_full = VGroup(basketball, basketball_lines)
        
        self.play(
            Write(negligible_label),
            FadeIn(basketball_full),
            run_time=1.5
        )
        self.wait(1)
        
        # Store for later
        self.basketball_group = VGroup(
            basketball_title, basketball_specs, wavelength_formula_ball,
            basketball_wavelength, negligible_label, basketball_full
        )
        
    def show_scale_revelation(self):
        """Show the dramatic scale difference"""
        
        # Fade out previous content except the wavelengths
        self.play(
            FadeOut(self.electron_group[:-4]),  # Keep wavelength and visual
            FadeOut(self.basketball_group[:-2]),  # Keep wavelength and visual
            run_time=1
        )
        
        # Create scale comparison
        comparison_title = Text(
            "The Scale Difference",
            font_size=32,
            weight=BOLD
        ).to_edge(UP, buff=0.5)
        
        self.play(
            Transform(self.mobjects[0], comparison_title),  # Transform existing title
            run_time=1
        )
        
        # Show the ratio
        ratio_text = Text(
            "The electron's wavelength is about",
            font_size=24,
            color=GRAY
        ).shift(UP * 1.5)
        
        ratio_number = MathTex(
            r"10^{24} \text{ times}",
            font_size=48,
            color=YELLOW,
            weight=BOLD
        ).next_to(ratio_text, DOWN, buff=0.3)
        
        ratio_conclusion = Text(
            "larger than the basketball's wavelength!",
            font_size=24,
            color=GRAY
        ).next_to(ratio_number, DOWN, buff=0.3)
        
        self.play(
            Write(ratio_text),
            Write(ratio_number),
            Write(ratio_conclusion),
            run_time=2
        )
        self.wait(2)
        
        # Create visual scale representation
        electron_bar = Rectangle(
            width=6,
            height=0.4,
            fill_color=COL_ELECTRON,
            fill_opacity=0.7,
            stroke_width=0
        ).shift(DOWN * 0.5)
        
        electron_bar_label = Text(
            "Electron wavelength: 10⁻¹⁰ m",
            font_size=18,
            color=COL_ELECTRON
        ).next_to(electron_bar, LEFT, buff=0.2)
        
        basketball_bar = Rectangle(
            width=0.00001,  # Infinitesimally small for visual effect
            height=0.4,
            fill_color=COL_BASKETBALL,
            fill_opacity=0.7,
            stroke_width=2,
            stroke_color=COL_BASKETBALL
        ).next_to(electron_bar, DOWN, buff=0.5, aligned_edge=LEFT)
        
        basketball_bar_label = Text(
            "Basketball wavelength: 10⁻³⁴ m",
            font_size=18,
            color=COL_BASKETBALL
        ).next_to(basketball_bar, LEFT, buff=0.2)
        
        # Arrow pointing to invisible basketball bar
        arrow_to_tiny = Arrow(
            start=basketball_bar.get_right() + RIGHT * 0.5 + UP * 0.3,
            end=basketball_bar.get_right() + RIGHT * 0.1,
            color=RED,
            stroke_width=2
        )
        
        invisible_note = Text(
            "Too small to see!",
            font_size=16,
            color=RED,
            slant=ITALIC
        ).next_to(arrow_to_tiny, RIGHT, buff=0.1)
        
        self.play(
            FadeIn(electron_bar),
            Write(electron_bar_label),
            run_time=1
        )
        self.wait(0.5)
        
        self.play(
            Create(basketball_bar),
            Write(basketball_bar_label),
            Create(arrow_to_tiny),
            Write(invisible_note),
            run_time=1.5
        )
        self.wait(2)
        
        # Final conclusion
        conclusion_box = Rectangle(
            width=11,
            height=2,
            color=YELLOW,
            stroke_width=3,
            fill_opacity=0.1,
            fill_color=YELLOW
        ).shift(DOWN * 2.5)
        
        conclusion_text = VGroup(
            Text(
                "Quantum effects are hidden from us at the large scale",
                font_size=22,
                weight=BOLD
            ),
            Text(
                "simply because the wavelengths are too small to observe!",
                font_size=22,
                slant=ITALIC
            )
        ).arrange(DOWN, buff=0.15).move_to(conclusion_box)
        
        self.play(
            Create(conclusion_box),
            Write(conclusion_text),
            run_time=2
        )
        self.wait(3)
        
        # Fade everything
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)


# Alternative: More dramatic side-by-side visualization
class WavelengthScaleDramatic(Scene):
    """
    A more dramatic visualization showing the scale impossibility
    """
    
    def construct(self):
        # Setup
        title = Text(
            "Why Can't We See Quantum Effects?",
            font_size=40,
            weight=BOLD
        ).to_edge(UP, buff=0.4)
        
        subtitle = Text(
            "It's all about the wavelength!",
            font_size=26,
            color=GRAY,
            slant=ITALIC
        ).next_to(title, DOWN, buff=0.2)
        
        self.play(Write(title), Write(subtitle), run_time=2)
        self.wait(1)
        
        # Side by side setup
        divider = Line(
            start=UP * 3,
            end=DOWN * 3,
            color=GRAY,
            stroke_width=2
        )
        self.play(Create(divider), run_time=0.8)
        
        # ELECTRON SIDE
        electron_icon = Text("⚛️", font_size=60).shift(UP * 1.5 + LEFT * 3.5)
        electron_label = Text("Electron", font_size=28, color=COL_ELECTRON, weight=BOLD).next_to(electron_icon, DOWN, buff=0.3)
        
        electron_wavelength = MathTex(
            r"\lambda \approx 0.1 \text{ nm}",
            font_size=32,
            color=COL_ELECTRON
        ).next_to(electron_label, DOWN, buff=0.4)
        
        electron_size_ref = Text(
            "≈ Size of atom",
            font_size=22,
            color=YELLOW
        ).next_to(electron_wavelength, DOWN, buff=0.2)
        
        observable = Text(
            "✓ Observable!",
            font_size=26,
            color=GREEN,
            weight=BOLD
        ).next_to(electron_size_ref, DOWN, buff=0.4)
        
        self.play(
            FadeIn(electron_icon),
            Write(electron_label),
            run_time=1
        )
        self.play(Write(electron_wavelength), run_time=1)
        self.play(Write(electron_size_ref), run_time=1)
        self.play(Write(observable), run_time=1)
        self.wait(1)
        
        # BASKETBALL SIDE
        basketball_icon = Text("🏀", font_size=60).shift(UP * 1.5 + RIGHT * 3.5)
        basketball_label = Text("Basketball", font_size=28, color=COL_BASKETBALL, weight=BOLD).next_to(basketball_icon, DOWN, buff=0.3)
        
        basketball_wavelength = MathTex(
            r"\lambda \approx 10^{-34} \text{ m}",
            font_size=32,
            color=COL_BASKETBALL
        ).next_to(basketball_label, DOWN, buff=0.4)
        
        basketball_size_ref = Text(
            "Unimaginably small",
            font_size=22,
            color=RED
        ).next_to(basketball_wavelength, DOWN, buff=0.2)
        
        not_observable = Text(
            "✗ Not observable",
            font_size=26,
            color=RED,
            weight=BOLD
        ).next_to(basketball_size_ref, DOWN, buff=0.4)
        
        self.play(
            FadeIn(basketball_icon),
            Write(basketball_label),
            run_time=1
        )
        self.play(Write(basketball_wavelength), run_time=1)
        self.play(Write(basketball_size_ref), run_time=1)
        self.play(Write(not_observable), run_time=1)
        self.wait(2)
        
        # Final dramatic comparison
        comparison_box = Rectangle(
            width=12,
            height=1.5,
            color=YELLOW,
            stroke_width=4,
            fill_opacity=0.15,
            fill_color=YELLOW
        ).to_edge(DOWN, buff=0.5)
        
        comparison_text = Text(
            "The basketball's wavelength is 10²⁴ times smaller!\n"
            "That's why we never see basketballs behaving like waves.",
            font_size=22,
            line_spacing=1.3
        ).move_to(comparison_box)
        
        self.play(
            Create(comparison_box),
            Write(comparison_text),
            run_time=2.5
        )
        self.wait(3)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)
