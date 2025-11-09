from manim import *

class BallTrajectoryScene(Scene):
    def construct(self):
        # 1. Title
        title = Text("Modeling a Basketball Pass (Projectile Motion)", font_size=36).to_edge(UP)
        self.play(Write(title), run_time=0.4)

        # 2. Setup Axes
        # We set up axes to represent the space
        axes = Axes(
            x_range=[-6, 6, 1],
            y_range=[-1, 5, 1],
            x_length=8,
            y_length=4,
            axis_config={"include_tip": False}
        ).shift(DOWN * 0.5)
        
        x_label = axes.get_x_axis_label("Horizontal Distance (m)")
        y_label = axes.get_y_axis_label("Vertical Height (m)")

        self.play(Create(axes), Write(x_label), Write(y_label), run_time=0.3)

        # 3. Define the Trajectory
        # Based on the video, we estimate:
        # Start: (-5, 2)  (Thrower at x=-5m, 2m height)
        # End:   (5, 1.5) (Catcher at x=5m, 1.5m height)
        # This parabolic function fits those points:
        def parabola(x):
             return -0.025 * x**2 - 0.05 * x + 2.375

        # Create the Manim graph of the path
        trajectory = axes.plot(
            parabola,
            x_range=[-5, 5],
            color=ORANGE
        )

        # Show the equation on screen
        equation_label = MathTex(
            r"y(x) = -0.025x^2 - 0.05x + 2.375", 
            font_size=36
        ).next_to(title, DOWN, buff=0.5)
        self.play(Write(equation_label), run_time=0.3)

        # 4. Define Start/End points and "Players"
        start_pos = axes.c2p(-5, 2)
        end_pos = axes.c2p(5, 1.5)

        # Simple stick-figure players
        person1 = self.create_stick_figure(BLUE).move_to(axes.c2p(-5, 0.75))
        person2 = self.create_stick_figure(RED).move_to(axes.c2p(5, 0.5))

        start_label = MathTex(r"Start", font_size=24).next_to(start_pos, UL, buff=0.1)
        end_label = MathTex(r"End", font_size=24).next_to(end_pos, UR, buff=0.1)
        
        self.play(FadeIn(person1), FadeIn(person2), run_time=0.2)
        self.play(Write(start_label), Write(end_label), run_time=0.2)

        # 5. Animate the ball
        # Create the "ball"
        ball = Circle(
            radius=0.15, 
            color=ORANGE, 
            fill_opacity=1
        ).move_to(start_pos)

        # TracedPath will draw the path as the ball moves
        traced_path = TracedPath(ball.get_center, stroke_color=ORANGE, stroke_width=5)

        self.add(traced_path)
        self.add(ball.move_to(start_pos)) # Ensure ball is on top

        self.wait(0.2)

        # Animate the ball moving along the path
        self.play(
            MoveAlongPath(ball, trajectory),
            run_time=1.4,
            rate_func=linear # Constant horizontal speed
        )

        self.wait(0.2)

    def create_stick_figure(self, color):
        """Helper function to create a simple stick figure"""
        head = Circle(radius=0.25, color=color, fill_opacity=1)
        body = Line(UP, DOWN, color=color, stroke_width=6).scale(0.75).next_to(head, DOWN, buff=0)
        legs = VGroup(
            Line(body.get_end(), body.get_end() + DL * 0.5, color=color, stroke_width=6),
            Line(body.get_end(), body.get_end() + DR * 0.5, color=color, stroke_width=6)
        )
        figure = VGroup(head, body, legs)
        return figure