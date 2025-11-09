from manim import *

class DeconstructAnimation(Scene):
    def construct(self):
        # --- Setup ---
        # 1. Create axes
        axes = Axes(
            x_range=[0, 4, 1],
            y_range=[-2, 2, 1],
            x_length=10,
            y_length=5,
            axis_config={"include_tip": False, "color": GRAY},
        )
        
        # 2. Define the "building block" sine waves (harmonics)
        #    f_complex will be the sum of these.
        def f1(x): 
            return 1.0 * np.sin(PI * x)  # Fundamental (Blue)
        
        def f2(x): 
            return 0.5 * np.sin(2 * PI * x)  # 2nd Harmonic (Red)
        
        def f3(x): 
            return 0.25 * np.sin(4 * PI * x) # 4th Harmonic (Green)
        
        # 3. Define the "complex wave" as the sum of the simple ones
        def f_complex(x): 
            return f1(x) + f2(x) + f3(x)

        # 4. Create the Manim Graph objects
        complex_wave = axes.plot(
            f_complex, color=WHITE, stroke_width=4
        )
        wave_1 = axes.plot(f1, color=BLUE, stroke_width=2)
        wave_2 = axes.plot(f2, color=RED, stroke_width=2)
        wave_3 = axes.plot(f3, color=GREEN, stroke_width=2)
        
        # 5. Create labels
        complex_label = axes.get_graph_label(
            complex_wave, "Complex Waveform (Piano)", x_val=3, direction=UP
        )
        pure_tone_label = axes.get_graph_label(
            wave_1, "Building Block (Pure Tone)", x_val=3, direction=UP
        )

        # --- Animation Timeline ---

        # Start (0:00)
        # Show the complex wave instantly
        self.add(axes, complex_wave, complex_label)
        self.wait(1)  # Hold for 1 second

        # Deconstruct (0:01)
        # As VO says "...simplest possible building block..."
        # Fade complex wave and show the 3 components
        self.play(
            complex_wave.animate.set_opacity(0.3),
            FadeOut(complex_label),
            Create(wave_1),
            Create(wave_2),
            Create(wave_3),
            run_time=1  # Animation takes 1 second
        )

        # Isolate (0:02)
        # Fade out everything except the single blue wave
        self.play(
            FadeOut(complex_wave),
            FadeOut(wave_2),
            FadeOut(wave_3),
            Write(pure_tone_label),
            run_time=1  # Animation takes 1 second
        )

        # Transition (0:03)
        # Hold the final frame (the isolated blue sine wave)
        # This is where your "Part 1" animation would begin
        self.wait(2)