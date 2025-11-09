from manim import *
import numpy as np

# ---------- Palette ----------
COL_BG     = "#0e1116"
COL_INK    = "#e9edf1"
COL_MUTED  = "#9aa4b2"
COL_HBAR   = "#7aa2ff"   # ħ
COL_PSI    = "#00d6b9"   # Ψ
COL_HAM    = "#ff8f6b"   # Ĥ
COL_PROB   = "#ffd166"   # ρ, j
COL_WARN   = "#f39c12"   # V

config.background_color = COL_BG

# ---------- UI helpers ----------
def title_bar(text: str):
    t = Text(text, weight=BOLD).scale(0.6).set_color(COL_MUTED).to_edge(UP)
    line = Line(t.get_left(), t.get_right()).set_stroke(COL_MUTED, 1)
    line.next_to(t, DOWN, buff=0.12)
    return VGroup(t, line)

def eq_box(mobj, pad=0.25, color=COL_MUTED):
    r = SurroundingRectangle(mobj, buff=pad).set_stroke(color, 2)
    return VGroup(mobj, r)

# ---------- Visual (used only in intro / faint in continuity) ----------
def wave_packet(x, t, k0=2.2, sigma=1.2, vg=1.1):
    omega = 0.4 * k0**2
    env = np.exp(-((x - vg*t)**2)/(2*sigma**2))
    carrier = np.cos(k0*(x - vg*t) - omega*t)
    return env * carrier

def add_wave_band(scene, y_level=-3.0, height=2.8, opacity=0.25, animate=True):
    """Adds a bottom band with a subtle moving wave (for Intro)."""
    t = ValueTracker(0.0)
    ax = Axes(
        x_range=[-6, 6, 2],
        y_range=[-1.4, 1.4, 0.5],
        x_length=11.0, y_length=height,
        tips=False, axis_config=dict(stroke_color=COL_MUTED, include_numbers=False),
    )
    ax.to_edge(DOWN, buff=0.5)
    psi_graph = always_redraw(lambda:
        ax.plot(lambda x: wave_packet(x, t.get_value()), x_range=[-6,6], color=COL_PSI, stroke_width=3)
    )
    band = VGroup(ax, psi_graph).set_opacity(opacity)
    scene.add(band)
    return dict(t=t, band=band)

# =========================================================
#                        SCENES
# =========================================================

class IntroWaveScene(Scene):
    def construct(self):
        tb = title_bar("Matter Waves: Visual Intuition")
        self.play(FadeIn(tb, shift=DOWN), run_time=0.6)

        env = add_wave_band(self, opacity=0.35, animate=True)
        t = env["t"]

        line1 = Tex(r"\textit{A wave of possibilities: } \; \Psi(x,t)").scale(0.9).set_color(COL_INK)
        line1.next_to(tb, DOWN, buff=0.6)
        self.play(Write(line1))
        self.play(t.animate.set_value(5.5), run_time=4.2, rate_func=linear)
        self.wait(0.2)
        self.play(*map(FadeOut, [line1, env["band"], tb]))

class PlaneWaveAndRelations(Scene):
    def construct(self):
        tb = title_bar("Plane Waves & de Broglie Relations")
        self.play(FadeIn(tb, shift=DOWN), run_time=0.6)

        psi = MathTex(r"\Psi_{\mathbf k}(\mathbf r,t) = e^{i(\mathbf k\cdot \mathbf r - \omega t)}").scale(0.9)
        psi.set_color_by_tex(r"\Psi", COL_PSI)

        rel = MathTex(r"E=\hbar\omega,\quad \mathbf p=\hbar\mathbf k").scale(0.9)
        rel.set_color_by_tex(r"\hbar", COL_HBAR)

        VGroup(psi, rel).arrange(DOWN, buff=0.45).move_to(ORIGIN)

        self.play(Write(psi))
        self.play(Write(rel))
        self.wait(0.6)
        self.play(*map(FadeOut, [psi, rel, tb]))

class HamiltonianFromSymmetry(Scene):
    def construct(self):
        tb = title_bar("Free Particle: Symmetry → Laplacian")
        self.play(FadeIn(tb, shift=DOWN), run_time=0.6)

        guess = MathTex(r"i\hbar\,\partial_t\Psi=\hat H\Psi\;,\quad \hat H_{\text{free}}=A\,\nabla^2+B").scale(0.9)
        guess.set_color_by_tex(r"\hbar", COL_HBAR).set_color_by_tex(r"\Psi", COL_PSI).set_color_by_tex(r"\hat H", COL_HAM)
        guess.move_to(ORIGIN + UP*1.2)

        act  = MathTex(r"\nabla^2 e^{i\mathbf k\cdot \mathbf r} = -k^2 e^{i\mathbf k\cdot \mathbf r}").scale(0.9)
        disp = MathTex(r"\hbar\omega=\dfrac{\hbar^2 k^2}{2m}").scale(0.9).set_color_by_tex(r"\hbar", COL_HBAR)
        VGroup(act, disp).arrange(DOWN, buff=0.35).next_to(guess, DOWN, buff=0.6)

        self.play(Write(guess))
        self.play(Write(act))
        self.play(Write(disp))

        solve = MathTex(r"A=-\dfrac{\hbar^2}{2m},\; B=0").scale(0.9).set_color(COL_HBAR)
        fin   = MathTex(r"\boxed{\hat H_{\text{free}}=-\dfrac{\hbar^2}{2m}\nabla^2}").scale(1.0).set_color(COL_HAM)
        VGroup(solve, fin).arrange(DOWN, buff=0.35).move_to(ORIGIN + DOWN*0.3)

        self.play(Write(solve))
        self.play(Write(fin))
        self.wait(0.5)
        self.play(*map(FadeOut, [guess, act, disp, solve, fin, tb]))

class TDSERevealScene(Scene):
    def construct(self):
        tb = title_bar("Time‑Dependent Schrödinger Equation")
        self.play(FadeIn(tb, shift=DOWN), run_time=0.6)

        left = MathTex(r"i\hbar\,\frac{\partial}{\partial t}\Psi(\mathbf r,t)").scale(0.95)
        right = MathTex(r"=\;\left[-\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf r,t)\right]\Psi(\mathbf r,t)").scale(0.95)

        for e in (left, right):
            e.set_color_by_tex(r"\hbar", COL_HBAR)
            e.set_color_by_tex(r"\Psi", COL_PSI)
            e.set_color_by_tex(r"V", COL_WARN)
            e.set_color_by_tex(r"\nabla^2", COL_MUTED)

        full = VGroup(left, right).arrange(RIGHT, buff=0.15).move_to(ORIGIN)
        box  = eq_box(full, pad=0.3, color=COL_HAM)

        self.play(Write(left))
        self.play(Write(right))
        self.play(Create(box[1]), run_time=0.7)
        self.wait(0.6)
        self.play(*map(FadeOut, [box, tb]))

class ContinuityEquationScene(Scene):
    def construct(self):
        tb = title_bar("Continuity: Probability Conservation")
        self.play(FadeIn(tb, shift=DOWN), run_time=0.6)

        # Equations centered
        eq1 = MathTex(
            r"i\hbar\,\partial_t\Psi=\left(-\frac{\hbar^2}{2m}\nabla^2+V\right)\Psi,\quad"
            r"-i\hbar\,\partial_t\Psi^*=\left(-\frac{\hbar^2}{2m}\nabla^2+V\right)\Psi^*"
        ).scale(0.85)
        eq1.set_color_by_tex(r"\hbar", COL_HBAR).set_color_by_tex(r"\Psi", COL_PSI)

        step = MathTex(
            r"i\hbar\,\partial_t|\Psi|^2 = -\frac{\hbar^2}{2m}\Big(\Psi^*\nabla^2\Psi - \Psi\nabla^2\Psi^*\Big)"
        ).scale(0.9)

        vecid = MathTex(
            r"\Psi^*\nabla^2\Psi - \Psi\nabla^2\Psi^* = \nabla\cdot\!\big(\Psi^*\nabla\Psi - \Psi\nabla\Psi^*\big)"
        ).scale(0.85)

        cont = MathTex(
            r"\boxed{\partial_t\rho + \nabla\cdot \mathbf j = 0},\quad "
            r"\rho=|\Psi|^2,\quad "
            r"\mathbf j=\frac{\hbar}{2mi}\big(\Psi^*\nabla\Psi - \Psi\nabla\Psi^*\big)"
        ).scale(0.95)
        cont.set_color_by_tex(r"\rho", COL_PROB).set_color_by_tex(r"\mathbf j", COL_PROB).set_color_by_tex(r"\hbar", COL_HBAR)

        column = VGroup(eq1, step, vecid, cont).arrange(DOWN, buff=0.4).move_to(ORIGIN + DOWN*0.2)

        # (Optional) add a faint, frozen bottom band after reveal
        self.play(Write(eq1))
        self.play(Write(step))
        self.play(Write(vecid))
        self.play(Write(cont))
        self.wait(0.6)

        # Add faint band only AFTER math is visible, freeze motion (t not animated)
        env = add_wave_band(self, opacity=0.20)
        env["band"].set_y(-3.0)
        self.wait(0.6)

        self.play(*map(FadeOut, [column, env["band"], tb]))

class SeparationVariablesScene(Scene):
    def construct(self):
        tb = title_bar("Separation of Variables → TISE")
        self.play(FadeIn(tb, shift=DOWN), run_time=0.6)

        ansatz = MathTex(r"\Psi(\mathbf r,t)=\psi(\mathbf r)\,T(t)").scale(1.0)
        ansatz.set_color_by_tex(r"\Psi", COL_PSI).set_color_by_tex(r"\psi", COL_PSI).set_color_by_tex(r"T", COL_PSI)

        sub = MathTex(
            r"i\hbar\,\frac{\dot T}{T}=\frac{1}{\psi}\left[-\frac{\hbar^2}{2m}\nabla^2+V(\mathbf r)\right]\psi = E"
        ).scale(0.95).set_color_by_tex(r"\hbar", COL_HBAR)

        tise = MathTex(
            r"\boxed{\hat H\psi(\mathbf r)=E\,\psi(\mathbf r)},\quad \hat H=-\frac{\hbar^2}{2m}\nabla^2+V(\mathbf r)"
        ).scale(1.0).set_color_by_tex(r"\hat H", COL_HAM)

        time = MathTex(r"T(t)=e^{-iEt/\hbar}").scale(1.0).set_color_by_tex(r"\hbar", COL_HBAR)

        column = VGroup(ansatz, sub, tise, time).arrange(DOWN, buff=0.45).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(m) for m in column], lag_ratio=0.2))
        self.wait(0.6)
        self.play(*map(FadeOut, [column, tb]))

class ActionDerivationScene(Scene):
    def construct(self):
        tb = title_bar("Least Action → TDSE")
        self.play(FadeIn(tb, shift=DOWN), run_time=0.6)

        L = MathTex(
            r"\mathcal L = \frac{i\hbar}{2}\,(\Psi^*\dot\Psi - \dot\Psi^*\Psi)"
            r" - \frac{\hbar^2}{2m}\,|\nabla\Psi|^2 - V\,|\Psi|^2"
        ).scale(0.95)
        L.set_color_by_tex(r"\hbar", COL_HBAR).set_color_by_tex(r"\Psi", COL_PSI).set_color_by_tex(r"V", COL_WARN)

        EL = MathTex(
            r"\frac{\partial \mathcal L}{\partial \Psi^*} - \partial_t\!\left(\frac{\partial \mathcal L}{\partial \dot\Psi^*}\right)"
            r" - \nabla\cdot\!\left(\frac{\partial \mathcal L}{\partial (\nabla\Psi^*)}\right)=0"
        ).scale(0.85)

        TDSE = MathTex(
            r"i\hbar\,\dot\Psi = \left[-\frac{\hbar^2}{2m}\nabla^2 + V\right]\Psi"
        ).scale(1.0).set_color_by_tex(r"\hbar", COL_HBAR).set_color_by_tex(r"\Psi", COL_PSI)

        column = VGroup(L, EL, TDSE).arrange(DOWN, buff=0.45).move_to(ORIGIN)
        self.play(Write(L))
        self.play(Write(EL))
        self.play(Write(TDSE))
        self.wait(0.6)
        self.play(*map(FadeOut, [column, tb]))

class EhrenfestScene(Scene):
    def construct(self):
        tb = title_bar("Ehrenfest: Classical Limit in Averages")
        self.play(FadeIn(tb, shift=DOWN), run_time=0.6)

        comm1 = MathTex(
            r"\frac{d}{dt}\langle \hat{\mathbf r}\rangle=\frac{i}{\hbar}\langle[\hat H,\hat{\mathbf r}]\rangle=\frac{1}{m}\langle \hat{\mathbf p}\rangle"
        ).scale(0.9)
        comm2 = MathTex(
            r"\frac{d}{dt}\langle \hat{\mathbf p}\rangle=\frac{i}{\hbar}\langle[\hat H,\hat{\mathbf p}]\rangle=-\langle \nabla V\rangle"
        ).scale(0.9)
        newton = MathTex(
            r"\boxed{\frac{d^2}{dt^2}\langle \hat{\mathbf r}\rangle=-\frac{1}{m}\langle \nabla V\rangle}"
        ).scale(1.0)

        column = VGroup(comm1, comm2, newton).arrange(DOWN, buff=0.45).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(m) for m in column], lag_ratio=0.25))
        self.wait(0.5)
        self.play(*map(FadeOut, [column, tb]))

class ClosingCard(Scene):
    def construct(self):
        title = Text("Schrödinger’s Equation", weight=BOLD).scale(0.95).set_color(COL_INK)
        sub   = Text("Symmetry → Dynamics → Conservation", weight=MEDIUM).scale(0.55).set_color(COL_MUTED)
        card  = VGroup(title, sub).arrange(DOWN, buff=0.25).move_to(ORIGIN)
        self.play(FadeIn(card, shift=UP), run_time=0.8)
        self.wait(0.7)
        self.play(FadeOut(card))

# ---------- Optional stitched export ----------
class MasterCut(Scene):
    """
    Render this for a clean, ~10-min flow (titles on, equations centered).
    """
    def construct(self):
        for SceneClass in [
            IntroWaveScene,
            PlaneWaveAndRelations,
            HamiltonianFromSymmetry,
            TDSERevealScene,
            ContinuityEquationScene,
            SeparationVariablesScene,
            ActionDerivationScene,
            EhrenfestScene,
            ClosingCard,
        ]:
            s = SceneClass()
            s.render()
            self.add(*s.mobjects)
            self.wait(0.1)
            self.play(FadeOut(*s.mobjects))
