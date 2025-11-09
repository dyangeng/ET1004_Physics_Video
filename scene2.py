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
    ValueTracker,
    always_redraw,
    DoubleArrow,
    RoundedRectangle,
    Arrow,
    Line,
    Rectangle,
    config,
    linear,
    rate_functions,
    UP, DOWN, LEFT, RIGHT, UR, UL, DR, DL, PI, BOLD, 
    BLUE_D, GREEN_E, RED_E, BLACK, DARK_GRAY, WHITE, YELLOW,
    PURPLE, BLUE, GREEN, ORANGE, RED,
)
import numpy as np
from scipy.signal import gausspulse
from scipy.fft import fft, fftfreq


# =================================
# 1. Color Palette and Configuration
# =================================

# Colors from specification
COL_CLICK_WAVE = "#FF4400"  # Red/orange for time spike
COL_CERTAIN = "#00AA00"     # Green for certainty
COL_UNCERTAIN = "#DD0000"   # Red for uncertainty
COL_BACKGROUND = "#0A0A1A"  # Dark oscilloscope background
COL_GRID = "#00FF00"        # Phosphor green gridlines
COL_TEXT = "#FFFFFF"        # White text
COL_AXIS = "#00FF00"        # Green axes

# Manim configuration
config.background_color = COL_BACKGROUND
config.frame_rate = 60
config.pixel_height = 1080
config.pixel_width = 1920
config.media_dir = "C:/tmp/manim_output"  # Use ASCII-only path to avoid ffmpeg issues with Chinese characters


# =================================
# 2. Main Scene: Sharp Click Segment
# =================================

class SharpClickSegment(Scene):
    """
    Visualizes the time-frequency uncertainty of a sharp click/impulse,
    demonstrating precise temporal localization with broad frequency spread.
    Segment duration: 0:40 - 1:00 (20 seconds)
    """
    
    # Click parameters from specification
    CLICK_DURATION = 0.005  # 5 ms pulse width (sigma)
    CENTER_FREQ = 1500      # 1500 Hz carrier frequency
    SAMPLE_RATE = 44100     # Audio sample rate
    TIME_WINDOW = 0.1       # ±50 ms display window
    FREQ_MAX = 5000         # Maximum frequency to display
    
    def construct(self):
        """Main animation sequence"""
        
        # =======================================
        # PHASE 1: The Click Event (0:40 - 0:45)
        # =======================================
        
        # Generate click waveform and spectrum
        t, click_wave, spectrum_freqs, spectrum_power = self.generate_click_data()
        
        # Create dual-graph layout
        time_axes, freq_axes = self.create_dual_axes()
        
        # Initial title
        title = Text(
            "A Single Sharp Click", 
            font_size=42, 
            weight=BOLD, 
            color=COL_CLICK_WAVE
        ).to_edge(UP, buff=0.3)
        
        # 0:40-0:41: Axes appear with labels
        self.play(
            Write(title),
            Create(time_axes),
            Create(freq_axes),
            run_time=1
        )
        
        # Create timeline cursor (playhead)
        cursor_line = always_redraw(
            lambda: Line(
                time_axes.c2p(-0.05, -1.2),
                time_axes.c2p(-0.05, 1.2),
                color=RED,
                stroke_width=3
            )
        )
        cursor_tracker = ValueTracker(-0.05)
        cursor_line = always_redraw(
            lambda: Line(
                time_axes.c2p(cursor_tracker.get_value(), -1.2),
                time_axes.c2p(cursor_tracker.get_value(), 1.2),
                color=RED,
                stroke_width=3
            )
        )
        
        self.add(cursor_line)
        
        # 0:41-0:42: CLICK EVENT - cursor sweeps, spike appears
        # Create the waveform plot
        wave_points = [time_axes.c2p(t[i], click_wave[i]) for i in range(len(t))]
        wave_graph = self.create_glowing_wave(time_axes, t, click_wave, COL_CLICK_WAVE)
        
        # Animate cursor sweep and spike appearance
        self.play(
            cursor_tracker.animate.set_value(0.05),
            Create(wave_graph),
            run_time=1,
            rate_func=linear
        )
        
        # Flash effect at click moment
        flash = Rectangle(
            width=config.frame_width,
            height=config.frame_height,
            fill_color=WHITE,
            fill_opacity=0.5,
            stroke_width=0
        )
        self.add(flash)
        self.play(FadeOut(flash, run_time=0.1))
        
        # 0:42-0:45: Highlight the spike with narrow box
        spike_box = Rectangle(
            width=0.5,
            height=time_axes.get_y_axis().get_length(),
            stroke_color=BLUE,
            stroke_width=4,
            fill_opacity=0
        ).move_to(time_axes.c2p(0, 0))
        
        delta_t_label = MathTex(
            r"\Delta t \approx 5 \text{ ms}",
            color=BLUE,
            font_size=36
        ).next_to(spike_box, DOWN, buff=0.3)
        
        self.play(
            FadeOut(cursor_line),
            Create(spike_box),
            Write(delta_t_label),
            run_time=1
        )
        self.wait(2)
        
        # =======================================
        # PHASE 2: Position Certainty (0:45-0:50)
        # =======================================
        
        self.play(FadeOut(title), run_time=0.3)
        
        # 0:45-0:47: Temporal precision highlight
        certainty_box = RoundedRectangle(
            width=5.5,
            height=3,
            corner_radius=0.2,
            fill_color=GREEN_E,
            fill_opacity=0.95,
            stroke_color=COL_CERTAIN,
            stroke_width=4
        ).to_edge(RIGHT, buff=0.5).shift(UP*2)
        
        check_mark = Text("✓", color=COL_CERTAIN, font_size=60, weight=BOLD)
        cert_title = Text(
            "POSITION IN TIME: CERTAIN",
            color=BLACK,
            font_size=28,
            weight=BOLD
        )
        cert_detail1 = Text("Click occurred at:", color=BLACK, font_size=24)
        cert_detail2 = MathTex("t = 0.000 \\\\text{ seconds}", color=BLACK, font_size=28)
        cert_detail3 = Text("Duration: Δt ≈ 5 ms", color=BLACK, font_size=24)
        cert_detail4 = Text("(Very precise!)", color=DARK_GRAY, font_size=22, slant="ITALIC")
        
        cert_content = VGroup(
            check_mark, cert_title, cert_detail1, 
            cert_detail2, cert_detail3, cert_detail4
        ).arrange(DOWN, buff=0.25).move_to(certainty_box)
        
        certainty_display = VGroup(certainty_box, cert_content)
        
        # Large arrow pointing to spike
        arrow = Arrow(
            certainty_box.get_left(),
            spike_box.get_top(),
            color=COL_CERTAIN,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.15
        )
        arrow_text = Text("The event is HERE", color=COL_CERTAIN, font_size=28)
        arrow_text.next_to(arrow, UP, buff=0.1)
        
        self.play(
            FadeIn(certainty_display, scale=0.8),
            Create(arrow),
            Write(arrow_text),
            run_time=1.5
        )
        self.wait(0.5)
        
        # 0:47-0:50: Zoom effect on spike structure
        zoom_formula = MathTex(
            r"\text{Click}(t) = A \cdot e^{-t^2/(2\sigma^2)} \cdot \cos\left(2\pi f_0 t\right)",
            font_size=32,
            color=COL_TEXT
        ).to_edge(DOWN, buff=0.5)
        
        envelope_label = Text("Gaussian envelope", font_size=20, color=YELLOW)
        envelope_label.next_to(time_axes.c2p(0.015, 0.5), RIGHT)
        carrier_label = Text("Carrier wave", font_size=20, color=YELLOW)
        carrier_label.next_to(time_axes.c2p(0.01, 0), DOWN, buff=0.5)
        
        self.play(Write(zoom_formula), run_time=1)
        self.play(
            FadeIn(envelope_label),
            FadeIn(carrier_label),
            run_time=1
        )
        self.wait(1)
        
        # Clean up for next phase
        self.play(
            FadeOut(certainty_display),
            FadeOut(arrow),
            FadeOut(arrow_text),
            FadeOut(zoom_formula),
            FadeOut(envelope_label),
            FadeOut(carrier_label),
            FadeOut(spike_box),
            FadeOut(delta_t_label),
            run_time=0.75
        )
        
        # =======================================
        # PHASE 3: Frequency Uncertainty (0:50-0:56)
        # =======================================
        
        # 0:50-0:52: Spectrum build-up
        spectrum_title = Text(
            "What frequencies are in this click?",
            font_size=36,
            color=COL_TEXT
        ).to_edge(UP, buff=0.3)
        
        self.play(Write(spectrum_title), run_time=1)
        
        # Highlight frequency axis
        freq_highlight = Rectangle(
            width=freq_axes.get_x_axis().get_length() + 0.5,
            height=freq_axes.get_y_axis().get_length() + 0.5,
            stroke_color=YELLOW,
            stroke_width=4,
            fill_opacity=0
        ).move_to(freq_axes)
        
        self.play(Create(freq_highlight), run_time=0.5)
        self.play(FadeOut(freq_highlight), run_time=0.5)
        
        # Build spectrum with rainbow gradient
        spectrum_graph = self.create_rainbow_spectrum(
            freq_axes, spectrum_freqs, spectrum_power
        )
        
        self.play(Create(spectrum_graph), run_time=2, rate_func=linear)
        
        # 0:52-0:54: Broad spectrum emphasis
        self.play(FadeOut(spectrum_title), run_time=0.3)
        
        # Wide arrow spanning broad spectrum
        spectrum_arrow = DoubleArrow(
            freq_axes.c2p(200, 0.5),
            freq_axes.c2p(4000, 0.5),
            color=COL_UNCERTAIN,
            stroke_width=6,
            tip_length=0.2
        )
        delta_f_label = MathTex(
            r"\Delta f \approx 4000 \text{ Hz}",
            color=COL_UNCERTAIN,
            font_size=40
        ).next_to(spectrum_arrow, UP, buff=0.2)
        
        many_freq_text = Text(
            "MANY frequencies present",
            color=COL_UNCERTAIN,
            font_size=32,
            weight=BOLD
        ).next_to(spectrum_arrow, DOWN, buff=0.3)
        
        self.play(
            Create(spectrum_arrow),
            Write(delta_f_label),
            Write(many_freq_text),
            run_time=2
        )
        
        # 0:54-0:56: Uncertainty declaration
        uncertainty_box = RoundedRectangle(
            width=5,
            height=3.5,
            corner_radius=0.2,
            fill_color=RED_E,
            fill_opacity=0.95,
            stroke_color=COL_UNCERTAIN,
            stroke_width=4
        ).to_edge(RIGHT, buff=0.5).shift(DOWN*1)
        
        cross_mark = Text("✗", color=COL_UNCERTAIN, font_size=60, weight=BOLD)
        uncert_title = Text(
            "FREQUENCY: UNCERTAIN",
            color=BLACK,
            font_size=28,
            weight=BOLD
        )
        uncert_detail1 = Text("Spectrum spread:", color=BLACK, font_size=24)
        uncert_detail2 = Text("Δf ≈ 4000 Hz", color=BLACK, font_size=28, weight=BOLD)
        uncert_detail3 = Text("It's a broad mix of frequencies.", color=BLACK, font_size=24, slant="ITALIC")
        uncert_detail4 = Text("(Not a single, clear pitch)", color=DARK_GRAY, font_size=20)
        
        uncert_content = VGroup(
            cross_mark, uncert_title, uncert_detail1,
            uncert_detail2, uncert_detail3, uncert_detail4
        ).arrange(DOWN, buff=0.25).move_to(uncertainty_box)
        
        uncertainty_display = VGroup(uncertainty_box, uncert_content)
        
        self.play(
            FadeIn(uncertainty_display, scale=0.8),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Clean up for final phase
        self.play(
            FadeOut(spectrum_arrow),
            FadeOut(delta_f_label),
            FadeOut(many_freq_text),
            FadeOut(uncertainty_display),
            run_time=0.75
        )
        
        # =======================================
        # PHASE 4: Trade-Off Comparison (0:56-1:00)
        # =======================================
        
        # Fade out current graphs
        self.play(
            FadeOut(time_axes),
            FadeOut(freq_axes),
            FadeOut(wave_graph),
            FadeOut(spectrum_graph),
            run_time=0.75
        )
        
        # 0:56-0:58: Side-by-side comparison
        # Left: Pure tone reminder (simplified)
        left_box = Rectangle(
            width=config.frame_width/3 - 0.5,
            height=config.frame_height * 0.8,
            stroke_color=BLUE,
            stroke_width=3,
            fill_opacity=0
        ).to_edge(LEFT, buff=0.3)
        
        left_title = Text("Pure Tone", font_size=32, weight=BOLD, color=BLUE)
        left_title.next_to(left_box, UP, buff=0.2)
        
        left_desc = Text(
            "Extended in Time\\n↕\\nSingle Frequency",
            font_size=24,
            color=COL_TEXT
        ).move_to(left_box)
        
        # Right: Click
        right_box = Rectangle(
            width=config.frame_width/3 - 0.5,
            height=config.frame_height * 0.8,
            stroke_color=COL_CLICK_WAVE,
            stroke_width=3,
            fill_opacity=0
        ).to_edge(RIGHT, buff=0.3)
        
        right_title = Text("Sharp Click", font_size=32, weight=BOLD, color=COL_CLICK_WAVE)
        right_title.next_to(right_box, UP, buff=0.2)
        
        right_desc = Text(
            "Localized in Time\\n↕\\nMany Frequencies",
            font_size=24,
            color=COL_TEXT
        ).move_to(right_box)
        
        # Center: The Trade-off
        center_title = Text(
            "THE TRADE-OFF",
            font_size=48,
            weight=BOLD,
            color=YELLOW
        )
        center_formula = MathTex(
            r"\Delta t \cdot \Delta f \geq \text{constant}",
            font_size=44,
            color=COL_TEXT
        )
        center_group = VGroup(center_title, center_formula).arrange(DOWN, buff=0.5)
        
        self.play(
            FadeIn(left_box),
            FadeIn(left_title),
            FadeIn(left_desc),
            FadeIn(right_box),
            FadeIn(right_title),
            FadeIn(right_desc),
            FadeIn(center_group),
            run_time=2
        )
        
        # 0:58-1:00: Final statement
        self.play(
            FadeOut(left_box),
            FadeOut(left_title),
            FadeOut(left_desc),
            FadeOut(right_box),
            FadeOut(right_title),
            FadeOut(right_desc),
            run_time=0.5
        )
        
        # Animated text sequence
        precise_time = Text("Precise TIME", font_size=40, color=COL_CERTAIN, weight=BOLD)
        precise_time.shift(UP*2 + LEFT*3)
        
        uncertain_freq = Text("Uncertain FREQUENCY", font_size=40, color=COL_UNCERTAIN, weight=BOLD)
        uncertain_freq.shift(UP*2 + RIGHT*3)
        
        arrow1 = Arrow(precise_time.get_right(), uncertain_freq.get_left(), 
                       color=WHITE, stroke_width=4)
        
        self.play(Write(precise_time), run_time=0.5)
        self.play(Create(arrow1), run_time=0.3)
        self.play(Write(uncertain_freq), run_time=0.5)
        
        # Reverse relationship
        precise_freq = Text("Precise FREQUENCY", font_size=40, color=COL_CERTAIN, weight=BOLD)
        precise_freq.shift(DOWN*1 + LEFT*3)
        
        uncertain_time = Text("Uncertain TIME", font_size=40, color=COL_UNCERTAIN, weight=BOLD)
        uncertain_time.shift(DOWN*1 + RIGHT*3)
        
        arrow2 = Arrow(precise_freq.get_right(), uncertain_time.get_left(),
                       color=WHITE, stroke_width=4)
        
        self.play(Write(precise_freq), run_time=0.5)
        self.play(Create(arrow2), run_time=0.3)
        self.play(Write(uncertain_time), run_time=0.5)
        
        # Final banner
        final_banner = Rectangle(
            width=config.frame_width * 0.9,
            height=2,
            fill_color=BLUE_D,
            fill_opacity=0.95,
            stroke_color=WHITE,
            stroke_width=3
        ).to_edge(DOWN, buff=0.5)
        
        banner_text1 = Text(
            "Classical Wave Uncertainty Relation:",
            font_size=28,
            color=WHITE
        )
        banner_formula = MathTex(
            r"\Delta t \cdot \Delta f \geq \frac{1}{4\pi}",
            font_size=36,
            color=YELLOW
        )
        banner_text2 = Text(
            "This is FUNDAMENTAL to all waves!",
            font_size=26,
            color=WHITE,
            weight=BOLD
        )
        
        banner_content = VGroup(
            banner_text1, banner_formula, banner_text2
        ).arrange(DOWN, buff=0.2).move_to(final_banner)
        
        final_display = VGroup(final_banner, banner_content)
        
        self.play(
            center_group.animate.shift(UP*1.5),
            FadeIn(final_display, shift=UP),
            run_time=1
        )
        self.wait(1)
    
    # ===================================
    # Helper Methods
    # ===================================
    
    def generate_click_data(self):
        """Generate click waveform and its frequency spectrum"""
        # Time array
        t = np.linspace(-self.TIME_WINDOW/2, self.TIME_WINDOW/2, 
                       int(self.SAMPLE_RATE * self.TIME_WINDOW))
        
        # Generate Gaussian-modulated pulse
        sigma = self.CLICK_DURATION / 2  # Convert to standard deviation
        click_wave, envelope = gausspulse(
            t, 
            fc=self.CENTER_FREQ, 
            bw=0.5,  # Fractional bandwidth
            retenv=True
        )
        
        # Compute FFT for frequency spectrum
        N = len(click_wave)
        yf = fft(click_wave)
        xf = fftfreq(N, 1/self.SAMPLE_RATE)[:N//2]
        spectrum = 2.0/N * np.abs(yf[:N//2])
        
        # Normalize
        spectrum = spectrum / np.max(spectrum)
        
        # Filter to display range
        freq_mask = xf <= self.FREQ_MAX
        spectrum_freqs = xf[freq_mask]
        spectrum_power = spectrum[freq_mask]
        
        return t, click_wave, spectrum_freqs, spectrum_power
    
    def create_dual_axes(self):
        """Create stacked time and frequency axes"""
        # Top: Time-domain
        time_axes = Axes(
            x_range=[-0.05, 0.05, 0.01],
            y_range=[-1.2, 1.2, 0.5],
            x_length=10,
            y_length=3,
            axis_config={
                "color": COL_AXIS,
                "stroke_width": 2,
                "include_numbers": True,
                "font_size": 20,
            },
            tips=False
        ).shift(UP*2)
        
        time_labels = time_axes.get_axis_labels(
            x_label=Text("Time (seconds)", font_size=24, color=COL_TEXT),
            y_label=Text("Amplitude", font_size=24, color=COL_TEXT)
        )
        time_axes.add(time_labels)
        
        # Bottom: Frequency-domain
        freq_axes = Axes(
            x_range=[0, self.FREQ_MAX, 500],
            y_range=[0, 1.2, 0.25],
            x_length=10,
            y_length=3,
            axis_config={
                "color": COL_AXIS,
                "stroke_width": 2,
                "include_numbers": True,
                "font_size": 20,
            },
            tips=False
        ).shift(DOWN*2)
        
        freq_labels = freq_axes.get_axis_labels(
            x_label=Text("Frequency (Hz)", font_size=24, color=COL_TEXT),
            y_label=Text("Spectral Power", font_size=24, color=COL_TEXT)
        )
        freq_axes.add(freq_labels)
        
        return time_axes, freq_axes
    
    def create_glowing_wave(self, axes, t_data, wave_data, color):
        """Create waveform with glow effect"""
        # Main wave
        wave = axes.plot_line_graph(
            x_values=t_data,
            y_values=wave_data,
            line_color=color,
            stroke_width=4,
            add_vertex_dots=False
        )
        return wave
    
    def create_rainbow_spectrum(self, axes, freq_data, power_data):
        """Create spectrum with rainbow gradient"""
        # Define rainbow colors
        colors = [PURPLE, BLUE, '#00FFFF', GREEN, YELLOW, ORANGE, RED]
        
        # Create spectrum as filled area with gradient
        # For simplicity, use multiple segments with different colors
        n_segments = len(colors) - 1
        freq_step = len(freq_data) // n_segments
        
        spectrum_parts = VGroup()
        
        for i in range(n_segments):
            start_idx = i * freq_step
            end_idx = (i + 1) * freq_step if i < n_segments - 1 else len(freq_data)
            
            if start_idx >= len(freq_data):
                break
                
            segment_freqs = freq_data[start_idx:end_idx]
            segment_power = power_data[start_idx:end_idx]
            
            # Create filled polygon for this segment
            points = [axes.c2p(segment_freqs[j], 0) for j in range(len(segment_freqs))]
            points += [axes.c2p(segment_freqs[j], segment_power[j]) 
                      for j in range(len(segment_freqs))]
            points.append(axes.c2p(segment_freqs[0], 0))
            
            segment = axes.plot_line_graph(
                x_values=segment_freqs,
                y_values=segment_power,
                line_color=colors[i],
                stroke_width=3,
                add_vertex_dots=False
            )
            
            spectrum_parts.add(segment)
        
        return spectrum_parts


# Entry point for rendering
if __name__ == "__main__":
    # To render: manim -pql script.py SharpClickSegment
    # or: manim -pqh script.py SharpClickSegment (for high quality)
    pass
