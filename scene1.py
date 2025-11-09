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
    ValueTracker,
    always_redraw,
    DoubleArrow,
    Line,
    Rectangle,
    SurroundingRectangle,  # Used for Part 3
    FadeOut,
    config,
    linear,
    UP, DOWN, LEFT, RIGHT, UR, UL, DR, DL, ORIGIN, PI, BOLD,
    WHITE, BLACK, ORANGE, GREEN, RED,
)
import numpy as np
from scipy.signal import gausspulse
from scipy.fft import fft, fftfreq

# 1. Color Palette and Configuration
# ===================================
COL_BACKGROUND = BLACK
COL_GRAPH = WHITE
COL_DATA = ORANGE
COL_TEXT = WHITE
COL_CERTAIN = GREEN
COL_UNCERTAIN = RED

config.background_color = COL_BACKGROUND
config.frame_rate = 60
config.pixel_height = 1080
config.pixel_width = 1920
config.media_dir = "C:/tmp/manim_output"  # Use ASCII-only path


class TimeFrequencyTradeoffFresh(Scene):
    """
    Rebuilt implementation of the Time-Frequency Trade-off scene.
    Focuses on robust, relational layouts and explicit labeling for a cleaner aesthetic.
    """
    # Parameters
    TONE_FREQUENCY = 440
    CLICK_DURATION = 0.005
    CLICK_CENTER_FREQ = 1500
    CLICK_SAMPLE_RATE = 44100
    CLICK_TIME_WINDOW = 0.1
    CLICK_FREQ_MAX = 5000

    def construct(self):
        # ==================================================================
        # SEGMENT 1: PURE TONE (REBUILT)
        # ==================================================================
        self.show_pure_tone()

        # ==================================================================
        # SEGMENT 2: SHARP CLICK (REBUILT)
        # ==================================================================
        self.show_sharp_click()

        # ==================================================================
        # SEGMENT 3: CONCLUSION (REBUILT)
        # ==================================================================
        self.show_conclusion()

    def show_pure_tone(self):
        """Part 1: Pure Sine Wave visualization (Rebuilt Layout)"""
        
        # --- 1. Title ---
        title = Text("Part 1: A Pure Tone", font_size=36, weight=BOLD, color=COL_TEXT).to_edge(UP, buff=1.0)
        self.play(Write(title))

        # --- 2. Axes and Graph ---
        time_end = 0.02
        axes = Axes(
            x_range=[0, time_end, 0.005],
            y_range=[-1.2, 1.2, 1],
            x_length=10,
            y_length=4,
            axis_config={"color": COL_GRAPH, "stroke_width": 2},
            x_axis_config={"decimal_number_config": {"num_decimal_places": 3}, "include_tip": False},
            y_axis_config={"include_tip": False},
            tips=False,
        ).add_coordinates()
        
        # --- MODIFIED: Explicit Labels ---
        x_label = Text("Time (s)", font_size=24).next_to(axes.x_axis, DOWN, buff=0.4)
        y_label = Text("Amplitude", font_size=24).next_to(axes.y_axis, LEFT, buff=0.4).rotate(PI/2)
        
        grid = VGroup(axes, x_label, y_label).next_to(title, DOWN, buff=0.5)

        sine_wave_func = lambda t: np.sin(2 * PI * self.TONE_FREQUENCY * t)
        sine_graph = axes.plot(sine_wave_func, x_range=[0, time_end], color=COL_DATA, stroke_width=3)

        self.play(Create(grid), run_time=1.5)
        self.play(Create(sine_graph), run_time=2)
        self.wait(1)

        # --- 3. Annotations (MODIFIED: New Layout) ---
        # Frequency Annotation (Left)
        freq_text_1 = Text("FREQUENCY: PRECISE", color=COL_CERTAIN, font_size=30, weight=BOLD)
        freq_text_2 = Text(f"f = {self.TONE_FREQUENCY} Hz", color=COL_TEXT, font_size=26)
        freq_group = VGroup(freq_text_1, freq_text_2).arrange(DOWN, buff=0.2, aligned_edge=LEFT)

        # Position Annotation (Right)
        pos_text_1 = Text("POSITION: UNCERTAIN", color=COL_UNCERTAIN, font_size=30, weight=BOLD)
        pos_text_2 = Text("The wave exists across all time", color=COL_TEXT, font_size=26)
        pos_group = VGroup(pos_text_1, pos_text_2).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        
        # Arrange annotations side-by-side below the graph
        annotation_group = VGroup(freq_group, pos_group).arrange(RIGHT, buff=2.0)
        annotation_group.next_to(grid, DOWN, buff=0.75)

        self.play(Write(freq_group), run_time=1.5)
        self.wait(2)
        self.play(Write(pos_group), run_time=1.5)
        self.wait(4)

        # --- 4. Cleanup ---
        self.play(
            FadeOut(title), FadeOut(grid), FadeOut(sine_graph),
            FadeOut(annotation_group),
            run_time=1.5
        )

    def show_sharp_click(self):
        """Part 2: Sharp Click visualization (Rebuilt Layout)"""
        
        # --- 1. Title ---
        title = Text("Part 2: A Sharp Click", font_size=36, weight=BOLD, color=COL_TEXT).to_edge(UP, buff=1.0)
        self.play(Write(title))

        # --- 2. Data Generation ---
        t, click_wave, spectrum_freqs, spectrum_power = self.generate_click_data()

        # --- 3. Axes Setup (MODIFIED: Explicit Labels) ---
        
        # === Time Axes (Left) ===
        time_axes = Axes(
            x_range=[-0.05, 0.05, 0.01], y_range=[-1.2, 1.2, 0.5],
            x_length=5.5, y_length=3.5,
            axis_config={"color": COL_GRAPH, "stroke_width": 2, "include_numbers": True, "font_size": 16},
            x_axis_config={"decimal_number_config": {"num_decimal_places": 2}},
            tips=False
        ).add_coordinates()
        
        time_x_label = Text("Time (s)", font_size=20).next_to(time_axes.x_axis, DOWN, buff=0.4)
        time_y_label = Text("Amplitude", font_size=20).next_to(time_axes.y_axis, LEFT, buff=0.5).rotate(PI/2)
        # Group for layout
        time_plot_group = VGroup(time_y_label, time_axes, time_x_label)

        # === Freq Axes (Right) ===
        freq_axes = Axes(
            x_range=[0, self.CLICK_FREQ_MAX, 1000], y_range=[0, 1.2, 0.5],
            x_length=5.5, y_length=3.5,
            axis_config={"color": COL_GRAPH, "stroke_width": 2, "include_numbers": False, "font_size": 16},
            tips=False
        )
        
        # Manual kHz labels
        manual_freq_labels = VGroup()
        for freq_val in range(0, int(self.CLICK_FREQ_MAX) + 1, 1000):
            label = Text(f"{freq_val // 1000}k", font_size=16, color=COL_TEXT)
            label.next_to(freq_axes.c2p(freq_val, 0), DOWN, buff=0.2)
            manual_freq_labels.add(label)
        
        freq_x_label = Text("Frequency (Hz)", font_size=20).next_to(manual_freq_labels, DOWN, buff=0.3)
        freq_y_label = Text("Power", font_size=20).next_to(freq_axes.y_axis, LEFT, buff=0.5).rotate(PI/2)
        # Group for layout
        freq_plot_group = VGroup(freq_y_label, freq_axes, manual_freq_labels, freq_x_label)
        
        # --- 4. Main Layout (MODIFIED: Relational) ---
        # Arrange plots
        plots_group = VGroup(time_plot_group, freq_plot_group).arrange(RIGHT, buff=1.0)
        plots_group.next_to(title, DOWN, buff=0.5)
        
        self.play(Create(time_axes), Create(freq_axes), Create(time_x_label), Create(time_y_label),
                  Create(manual_freq_labels), Create(freq_x_label), Create(freq_y_label), run_time=1.5)

        # --- 5. Annotations (MODIFIED: Relational Layout) ---
        # Position Annotation
        pos_text_1 = Text("POSITION: VERY PRECISE", color=COL_CERTAIN, font_size=26, weight=BOLD)
        pos_text_2 = MathTex(r"\Delta t \approx 5 \text{ ms}", color=COL_TEXT, font_size=24)
        pos_group = VGroup(pos_text_1, pos_text_2).arrange(DOWN, buff=0.2)
        pos_group.next_to(time_plot_group, DOWN, buff=0.7)

        # Frequency Annotation
        freq_text_1 = Text("FREQUENCY: VERY UNCERTAIN", color=COL_UNCERTAIN, font_size=26, weight=BOLD)
        freq_text_2 = MathTex(r"\Delta f \approx 4000 \text{ Hz}", color=COL_TEXT, font_size=24)
        freq_group = VGroup(freq_text_1, freq_text_2).arrange(DOWN, buff=0.2)
        freq_group.next_to(freq_plot_group, DOWN, buff=0.7)

        # --- 6. Animations ---
        click_graph = time_axes.plot(lambda time: np.interp(time, t, click_wave), x_range=[min(t), max(t)], color=COL_DATA, stroke_width=3)
        self.play(Create(click_graph), run_time=1)
        self.wait(1)
        
        self.play(Write(pos_group), run_time=1.5)
        self.wait(2)

        spectrum_graph = freq_axes.plot_line_graph(
            x_values=spectrum_freqs, y_values=spectrum_power,
            line_color=COL_DATA, stroke_width=3, add_vertex_dots=False
        )
        self.play(Create(spectrum_graph), run_time=2)
        self.wait(1)

        self.play(Write(freq_group), run_time=1.5)
        self.wait(4)

        # --- 7. Cleanup ---
        self.play(
            FadeOut(title), FadeOut(plots_group), FadeOut(click_graph),
            FadeOut(spectrum_graph), FadeOut(pos_group), FadeOut(freq_group),
            run_time=1.5
        )

    def show_conclusion(self):
        """Part 3: The concluding trade-off summary (Rebuilt Layout)"""
        
        # --- 1. Title ---
        title = Text("The Fundamental Trade-Off", font_size=48, weight=BOLD, color=COL_TEXT)
        title.to_edge(UP, buff=1.0)
        self.play(Write(title))

        # --- 2. Main Content (MODIFIED: New Relational Layout) ---
        
        # Central Formula
        formula = MathTex(r"\Delta t \cdot \Delta f \geq \frac{1}{4\pi}", font_size=60, color=COL_DATA)

        # Left Text Block (Tone)
        tone_text_1 = Text("Precise Frequency", font_size=32, color=COL_TEXT)
        tone_equals = MathTex("=", font_size=32, color=COL_TEXT)
        tone_text_2 = Text("Uncertain Time", font_size=32, color=COL_TEXT)
        # --- MODIFIED: Proper alignment ---
        tone_content = VGroup(tone_text_1, tone_equals, tone_text_2).arrange(
            DOWN, buff=0.4, aligned_edge=LEFT
        )

        # Right Text Block (Click)
        click_text_1 = Text("Precise Time", font_size=32, color=COL_TEXT)
        click_equals = MathTex("=", font_size=32, color=COL_TEXT)
        click_text_2 = Text("Uncertain Frequency", font_size=32, color=COL_TEXT)
        # --- MODIFIED: Proper alignment ---
        click_content = VGroup(click_text_1, click_equals, click_text_2).arrange(
            DOWN, buff=0.4, aligned_edge=LEFT
        )

        # --- 3. Arrange Main Group (MODIFIED) ---
        # Arrange all three content blocks horizontally, centered vertically
        main_group = VGroup(tone_content, formula, click_content).arrange(
            RIGHT, buff=1.0, aligned_edge=UP
        )
        main_group.next_to(title, DOWN, buff=1.0)

        # Create SurroundingRectangles AFTER arranging
        tone_box = SurroundingRectangle(
            tone_content, buff=0.5, color=COL_GRAPH, corner_radius=0.2
        )
        click_box = SurroundingRectangle(
            click_content, buff=0.5, color=COL_GRAPH, corner_radius=0.2
        )
        box_group = VGroup(tone_box, click_box)

        # Explanation Text (Positioned at the bottom)
        explanation = Text("This is the mathematical rule for all waves.", font_size=28, color=COL_TEXT)
        explanation.next_to(main_group, DOWN, buff=1.0)

        # --- 4. Animations ---
        self.play(
            FadeIn(tone_content, shift=RIGHT),
            FadeIn(click_content, shift=LEFT),
            Create(box_group),
            run_time=1.5
        )
        self.play(Write(formula), run_time=1.5)
        self.play(Write(explanation), run_time=1)
        self.wait(5)

        # --- 5. Cleanup ---
        self.play(
            FadeOut(title),
            FadeOut(main_group),
            FadeOut(box_group),
            FadeOut(explanation),
            run_time=1.5
        )

    # ===================================
    # Helper Methods (Unchanged)
    # ===================================

    def generate_click_data(self):
        """Generates click waveform and its frequency spectrum"""
        t = np.linspace(-self.CLICK_TIME_WINDOW / 2, self.CLICK_TIME_WINDOW / 2,
                        int(self.CLICK_SAMPLE_RATE * self.CLICK_TIME_WINDOW), endpoint=False)
        # Using Gaussian pulse
        center_time = 0
        # FWHM approx 5ms
        std_dev = self.CLICK_DURATION / (2 * np.sqrt(2 * np.log(2))) 
        envelope = np.exp(-((t - center_time)**2) / (2 * std_dev**2))
        carrier = np.cos(2 * PI * self.CLICK_CENTER_FREQ * t)
        click_wave = envelope * carrier

        N = len(click_wave)
        yf = fft(click_wave)
        xf = fftfreq(N, 1 / self.CLICK_SAMPLE_RATE)[:N // 2]
        spectrum = 2.0 / N * np.abs(yf[:N // 2])
        if np.max(spectrum) > 1e-9:
             spectrum = spectrum / np.max(spectrum) # Normalize
        else:
             spectrum = np.zeros_like(spectrum)

        freq_mask = xf <= self.CLICK_FREQ_MAX
        spectrum_freqs = xf[freq_mask]
        spectrum_power = spectrum[freq_mask]

        return t, click_wave, spectrum_freqs, spectrum_power