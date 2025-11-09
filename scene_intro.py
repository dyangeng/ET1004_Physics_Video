from manim import *

class ComplexSoundScene(Scene):
    def construct(self):
        # 1. Set up Axes and a ValueTracker for time
        axes = Axes(
            x_range=[0, 8, 1],
            y_range=[-2, 2, 1],
            x_length=10,
            axis_config={"include_tip": False, "color": GREY}
        ).to_edge(DOWN, buff=1.5)

        # This 'time' tracker will drive the wave's movement
        time = ValueTracker(0)

        # 2. Define the component waves
        # We use always_redraw to make the graphs update
        # whenever 'time' changes.
        
        # Wave 1: Base frequency
        wave1_graph = always_redraw(
            lambda: axes.plot(
                lambda x: 1.0 * np.sin(PI * (x - time.get_value())),
                x_range=[0, 8],
                color=BLUE
            ).shift(UP * 2.8) # Position this wave high up
        )

        # Wave 2: Higher frequency, different amplitude
        wave2_graph = always_redraw(
            lambda: axes.plot(
                lambda x: 0.7 * np.sin(2 * PI * (x - time.get_value()) + 0.5),
                x_range=[0, 8],
                color=GREEN
            ).shift(UP * 0.8) # Position this wave in the middle
        )

        # 3. Define the Sum (Complex) Wave
        # This function is the literal sum of the two functions above
        sum_graph = always_redraw(
            lambda: axes.plot(
                lambda x: (1.0 * np.sin(PI * (x - time.get_value()))) + \
                          (0.7 * np.sin(2 * PI * (x - time.get_value()) + 0.5)),
                x_range=[0, 8],
                color=YELLOW,
                stroke_width=6 # Make it stand out
            ).shift(DOWN * 2.2) # Position this wave at the bottom
        )

        # 4. Add labels and symbols to explain what's happening
        label1 = Tex("Wave A").next_to(wave1_graph, LEFT)
        label2 = Tex("Wave B").next_to(wave2_graph, LEFT)
        label_sum = Tex("Complex Sound (A + B)").next_to(sum_graph, LEFT)
        
        plus_sign = MathTex("+").scale(1.5).move_to(wave2_graph.get_center() + UP * 1)
        line = Line(axes.get_left(), axes.get_right(), color=WHITE).shift(DOWN * 0.7)

        # 5. Add everything to the scene
        self.add(
            wave1_graph, wave2_graph, sum_graph,
            label1, label2, label_sum,
            plus_sign, line
        )

        # 6. The 3-second animation
        # We animate the 'time' ValueTracker.
        # Changing its value from 0 to 2 will make the waves
        # travel 2 units to the right (one full cycle for Wave A).
        self.play(
            time.animate.set_value(2),
            run_time=3,
            rate_func=linear # Ensures a steady travel speed
        )
        
        # A brief pause to see the final state
        self.wait(0.2)