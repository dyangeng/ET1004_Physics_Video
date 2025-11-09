from manim import *

COL_TEXT = WHITE
COL_HIGHLIGHT = YELLOW

class ScaleComparisonIntro(Scene):
    def construct(self):
        text = Text(
            "The answer comes down to scale.\nLet's compare that baseball to an electron.",
            font_size=36,
            color=COL_TEXT,
            line_spacing=1.2,
            t2c={"baseball": COL_HIGHLIGHT, "electron": COL_HIGHLIGHT}
        ).to_edge(UP)

        self.play(Write(text), run_time=3)
        self.wait(0.5)
