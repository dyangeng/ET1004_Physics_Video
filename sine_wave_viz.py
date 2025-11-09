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
    FadeOut,
    config,
    linear,
    UP, DOWN, LEFT, RIGHT, UR, PI, BOLD, ORIGIN,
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

# Manim configuration for resolution and frame rate
config.background_color = COL_BACKGROUND
config.frame_rate = 60
config.pixel_height = 1080
config.pixel_width = 1920
config.media_dir = "C:/tmp/manim_output"  # Use ASCII-only path to avoid ffmpeg issues with Chinese characters


class TimeFrequencyTradeoff(Scene):
    """
    A complete scene visualizing the time-frequency trade-off.
    It starts with a pure tone (certain frequency, uncertain time) and
    transitions to a sharp click (certain time, uncertain frequency).
    VERSION 2: Corrected text overlaps.
    """
    # Pure Tone parameters
    TONE_AMPLITUDE = 1.0
    TONE_FREQUENCY = 440
    TONE_PERIOD = 1 / TONE_FREQUENCY

    # Click parameters
    CLICK_DURATION = 0.005
    CLICK_CENTER_FREQ = 1500
    CLICK_SAMPLE_RATE = 44100
    CLICK_TIME_WINDOW = 0.1
    CLICK_FREQ_MAX = 5000

    def construct(self):
        # ==================================================================
        # SEGMENT 1: THE PURE TONE (CERTAIN FREQUENCY, UNCERTAIN TIME)
        # ==================================================================
        self.show_pure_tone()

        # ==================================================================
        # SEGMENT 2: THE SHARP CLICK (CERTAIN TIME, UNCERTAIN FREQUENCY)
        # ==================================================================
        self.show_sharp_click()

        # ==================================================================
        # SEGMENT 3: THE CONCLUSION
        # ==================================================================
        self.show_conclusion()

    def show_pure_tone(self):
        """Part 1 of the animation: Pure Sine Wave"""
        # --- Setup ---
        title = Text("Part 1: A Pure Tone", font_size=36, weight=BOLD, color=COL_TEXT)
        title.to_edge(UP, buff=0.5)

        x_axis_len = config.frame_width * 0.7
        y_axis_len = config.frame_height * 0.5
        time_end = 0.02  # Show 0 to 0.02 seconds
        axes = Axes(
            x_range=[0, time_end, 0.005],
            y_range=[-1.2, 1.2, 1],
            x_length=x_axis_len,
            y_length=y_axis_len,
            axis_config={"color": COL_GRAPH, "stroke_width": 2},
            x_axis_config={"numbers_to_include": np.arange(0, time_end + 0.001, 0.005)},
            y_axis_config={"numbers_to_include": [-1, 0, 1]},
            tips=False,
        )
        # Ensure axis numbers have sufficient space
        axes.x_axis.add_numbers(font_size=20, color=COL_TEXT, num_decimal_places=3, excluding=[0])
        axes.y_axis.add_numbers(font_size=20, color=COL_TEXT, excluding=[0])
        labels = axes.get_axis_labels(
            x_label=Text("Time (s)", font_size=24, color=COL_TEXT),
            y_label=Text("Amplitude", font_size=24, color=COL_TEXT),
        )
        grid = VGroup(axes, labels).center()

        # --- Animation ---
        self.play(Write(title), Create(grid), run_time=1.5)

        # Wave scrolls into view
        sine_wave_func = lambda t: self.TONE_AMPLITUDE * np.sin(2 * PI * self.TONE_FREQUENCY * t)
        t_offset = ValueTracker(0)
        scrolling_wave = always_redraw(
            lambda: axes.plot(
                lambda x: sine_wave_func(x + t_offset.get_value()),
                x_range=[0, time_end],
                color=COL_DATA,
                stroke_width=3.5,
            )
        )
        self.add(scrolling_wave)
        self.play(t_offset.animate.set_value(3 * self.TONE_PERIOD), run_time=3, rate_func=linear)

        # Frequency is certain
        freq_text_1 = Text("FREQUENCY: PRECISE", color=COL_CERTAIN, font_size=32, weight=BOLD)
        freq_text_2 = Text("f = 440 Hz", color=COL_TEXT, font_size=28)
        freq_group = VGroup(freq_text_1, freq_text_2).arrange(DOWN, buff=0.25)
        freq_group.to_corner(UR, buff=0.5)
        self.play(Write(freq_group), run_time=1.5)
        self.wait(2)

        # Position is uncertain (Corrected layout from previous version)
        ext_arrow = DoubleArrow(
            axes.get_x_axis().get_left(),
            axes.get_x_axis().get_right(),
            buff=0, color=COL_UNCERTAIN, tip_length=0.2, stroke_width=6
        )
        ext_arrow.next_to(axes.get_x_axis(), DOWN, buff=0.2) # Below axis

        pos_text_1 = Text("POSITION: UNCERTAIN", color=COL_UNCERTAIN, font_size=32, weight=BOLD)
        pos_text_2 = Text("The wave is everywhere at once", color=COL_TEXT, font_size=28)
        pos_group = VGroup(pos_text_1, pos_text_2).arrange(DOWN, buff=0.25)
        pos_group.next_to(ext_arrow, DOWN, buff=0.2) # Below arrow

        self.play(Create(ext_arrow), Write(pos_group), run_time=1.5)
        # --- INCREASED HOLD TIME ---
        self.wait(4) # Increased hold from 2s to 4s

        # Cleanup for next segment
        self.play(
            FadeOut(title),
            FadeOut(grid),
            FadeOut(scrolling_wave),
            FadeOut(freq_group),
            FadeOut(pos_group),
            FadeOut(ext_arrow),
            run_time=1.5
        )

    def show_sharp_click(self):
        """Part 2 of the animation: Sharp Click"""
        # --- Setup ---
        title = Text("Part 2: A Sharp Click", font_size=36, weight=BOLD, color=COL_TEXT)
        title.to_edge(UP, buff=0.5)

        t, click_wave, spectrum_freqs, spectrum_power = self.generate_click_data()
        time_axes, freq_axes = self.create_dual_axes()
        dual_axes = VGroup(time_axes, freq_axes)

        self.play(Write(title), Create(dual_axes), run_time=1.5)

        # --- Animation ---
        # Create the click wave
        wave_graph = self.create_glowing_wave(time_axes, t, click_wave, COL_DATA)
        self.play(Create(wave_graph), run_time=1)
        self.wait(1)

        # --- MODIFIED: Position is certain text positioning ---
        delta_t_label = MathTex(r"\Delta t \approx 5 \text{ ms}", color=COL_TEXT, font_size=36)
        # Positioned to the RIGHT of the spike, avoiding axis labels
        delta_t_label.next_to(time_axes.c2p(0.01, 0.5), RIGHT, buff=0.5)

        pos_text = Text("POSITION: VERY PRECISE", color=COL_CERTAIN, font_size=32, weight=BOLD)
        pos_text.next_to(delta_t_label, DOWN, buff=0.2, aligned_edge=LEFT)

        self.play(Write(delta_t_label), run_time=1)
        self.play(Write(pos_text), run_time=1)
        self.wait(2)
        # --- End MODIFIED section ---

        # Create the frequency spectrum
        spectrum_graph = freq_axes.plot_line_graph(
            x_values=spectrum_freqs,
            y_values=spectrum_power,
            line_color=COL_DATA,
            stroke_width=3,
            add_vertex_dots=False
        )
        self.play(Create(spectrum_graph), run_time=2, rate_func=linear)
        self.wait(1)

        # --- MODIFIED: Frequency is uncertain text positioning ---
        delta_f_label = MathTex(r"\Delta f \approx 4000 \text{ Hz}", color=COL_TEXT, font_size=36)
        # Positioned clearly ABOVE the curve peak
        delta_f_label.move_to(freq_axes.c2p(2000, 0.7)).shift(UP*0.5)

        freq_text = Text("FREQUENCY: VERY UNCERTAIN", color=COL_UNCERTAIN, font_size=32, weight=BOLD)
        # Positioned cleanly BELOW the curve, left-aligned with delta_f_label
        freq_text.next_to(freq_axes.c2p(2000, 0), DOWN, buff=0.5)
        freq_text.align_to(delta_f_label, LEFT)

        self.play(Write(delta_f_label), run_time=1)
        self.play(Write(freq_text), run_time=1)
        # --- INCREASED HOLD TIME ---
        self.wait(4) # Increased hold from 2s to 4s
        # --- End MODIFIED section ---

        # Cleanup for next segment
        self.play(
            FadeOut(title),
            FadeOut(dual_axes),
            FadeOut(wave_graph),
            FadeOut(spectrum_graph),
            FadeOut(delta_t_label),
            FadeOut(pos_text),
            FadeOut(delta_f_label),
            FadeOut(freq_text),
            run_time=1.5
        )

    def show_conclusion(self):
        """Part 3 of the animation: The Trade-off"""
        title = Text("The Fundamental Trade-Off", font_size=48, weight=BOLD, color=COL_TEXT)
        title.to_edge(UP, buff=1.0)

        # Left side: Pure Tone Summary
        tone_summary_text = Text(
            "Precise Frequency\n=\nUncertain Time",
            font_size=36, line_spacing=1.5, color=COL_TEXT
        )
        tone_box = Rectangle(width=6, height=4, color=COL_GRAPH).round_corners(0.2)
        tone_summary = VGroup(tone_box, tone_summary_text).shift(LEFT * 4.5) # Shifted slightly left

        # Right side: Sharp Click Summary
        click_summary_text = Text(
            "Precise Time\n=\nUncertain Frequency",
            font_size=36, line_spacing=1.5, color=COL_TEXT
        )
        click_box = Rectangle(width=6, height=4, color=COL_GRAPH).round_corners(0.2)
        click_summary = VGroup(click_box, click_summary_text).shift(RIGHT * 4.5) # Shifted slightly right

        # --- MODIFIED: Center formula positioning ---
        formula = MathTex(
            r"\Delta t \cdot \Delta f \geq \frac{1}{4\pi}",
            font_size=60, color=COL_DATA
        ).move_to(ORIGIN) # Explicitly center

        rule_text = Text(
            "This is the mathematical rule for all waves.",
            font_size=28, color=COL_TEXT
        )
        # Position rule text cleanly below the formula
        rule_text.next_to(formula, DOWN, buff=0.5)
        # --- End MODIFIED section ---

        self.play(Write(title), run_time=1)
        self.play(
            FadeIn(tone_summary, shift=RIGHT),
            FadeIn(click_summary, shift=LEFT),
            run_time=1.5
        )
        self.play(Write(formula), run_time=1.5)
        self.play(Write(rule_text), run_time=1)
        self.wait(5)


    # ===================================
    # Helper Methods (No changes needed below)
    # ===================================

    def generate_click_data(self):
        """Generate click waveform and its frequency spectrum"""
        t = np.linspace(-self.CLICK_TIME_WINDOW / 2, self.CLICK_TIME_WINDOW / 2,
                        int(self.CLICK_SAMPLE_RATE * self.CLICK_TIME_WINDOW))
        click_wave, _ = gausspulse(t, fc=self.CLICK_CENTER_FREQ, bw=0.5, retenv=True)
        N = len(click_wave)
        yf = fft(click_wave)
        xf = fftfreq(N, 1 / self.CLICK_SAMPLE_RATE)[:N // 2]
        spectrum = 2.0 / N * np.abs(yf[:N // 2])
        spectrum = spectrum / np.max(spectrum)
        freq_mask = xf <= self.CLICK_FREQ_MAX
        spectrum_freqs = xf[freq_mask]
        spectrum_power = spectrum[freq_mask]
        return t, click_wave, spectrum_freqs, spectrum_power

    def create_dual_axes(self):
        """Create stacked time and frequency axes"""
        time_axes = Axes(
            x_range=[-0.05, 0.05, 0.01], y_range=[-1.2, 1.2, 0.5],
            x_length=10, y_length=3,
            axis_config={"color": COL_GRAPH, "stroke_width": 2, "include_numbers": True, "font_size": 20},
            tips=False
        ).shift(UP * 2)
        time_axes.x_axis.add_numbers(font_size=20, color=COL_TEXT, num_decimal_places=2, excluding=[0])
        time_axes.y_axis.add_numbers(font_size=20, color=COL_TEXT, excluding=[0])
        time_labels = time_axes.get_axis_labels(x_label=Text("Time (s)", font_size=24, color=COL_TEXT), y_label=Text("Amplitude", font_size=24, color=COL_TEXT))
        time_axes.add(time_labels)

        freq_axes = Axes(
            x_range=[0, self.CLICK_FREQ_MAX, 1000], y_range=[0, 1.2, 0.5],
            x_length=10, y_length=3,
            axis_config={"color": COL_GRAPH, "stroke_width": 2, "include_numbers": True, "font_size": 20},
            tips=False
        ).shift(DOWN * 2)
        freq_axes.x_axis.add_numbers(font_size=20, color=COL_TEXT, excluding=[0])
        freq_axes.y_axis.add_numbers(font_size=20, color=COL_TEXT, excluding=[0])
        freq_labels = freq_axes.get_axis_labels(x_label=Text("Frequency (Hz)", font_size=24, color=COL_TEXT), y_label=Text("Power", font_size=24, color=COL_TEXT))
        freq_axes.add(freq_labels)

        return time_axes, freq_axes

    def create_glowing_wave(self, axes, t_data, wave_data, color):
        """Create waveform"""
        wave = axes.plot_line_graph(
            x_values=t_data, y_values=wave_data,
            line_color=color, stroke_width=4, add_vertex_dots=False
        )
        return wave