from manim import *
import numpy as np


class ParametricLine(Scene):
    def construct(self):
        self.camera.background_color = WHITE

        # ============================================================
        # Parameters
        # ============================================================
        # Fixed point on line
        x0 = 1
        y0 = 2

        # Direction vector
        a = 3
        b = 2

        # Point P = P0 + t*a
        t_point = 1.2
        # ============================================================
        # Axes
        # ============================================================
        axes = Axes(
            x_range=[-5, 8, 1],
            y_range=[-4, 6, 1],
            x_length=10,
            y_length=7,
            axis_config={
                "color": BLACK,
                "include_numbers": True,
                "font_size": 24,
            },
        )

        x_label = MathTex("x", color=BLACK)
        y_label = MathTex("y", color=BLACK)

        x_label.next_to(axes.x_axis.get_end(), RIGHT)
        y_label.next_to(axes.y_axis.get_end(), UP)

        self.add(axes, x_label, y_label)

        # ============================================================
        # Fixed point P₀(x₀,y₀)
        # ============================================================
        P0 = np.array([x0, y0])

        P0_dot = Dot(
            axes.c2p(x0, y0),
            color=GREEN,
            radius=0.08
        )

        P0_label = MathTex(
            r"P_0(x_0,y_0)",
            color=GREEN
        ).scale(0.5)

        P0_label.next_to(
            P0_dot,
            UL,
            buff=0.15
        )

        # ============================================================
        # Direction vector
        # ============================================================
        direction = np.array([a, b])

        # ============================================================
        # Parametric Line
        # r = r₀ + t a
        # ============================================================
        t_min = -2
        t_max = 2

        start = P0 + t_min * direction
        end = P0 + t_max * direction

        line = Line(
            axes.c2p(*start),
            axes.c2p(*end),
            color=BLUE,
            stroke_width=6,
        )

        self.play(Create(line))

        self.play(
            FadeIn(P0_dot),
            Write(P0_label)
        )

        # ============================================================
        # Origin
        # ============================================================
        origin_dot = Dot(
            axes.c2p(0, 0),
            color=BLACK
        )

        origin_label = MathTex(
            "O(0,0)",
            color=BLACK
        ).scale(0.45)

        origin_label.move_to(
            axes.c2p(-0.8, -0.5)
        )

        self.play(
            FadeIn(origin_dot),
            Write(origin_label)
        )

        # ============================================================
        # r₀ vector
        # ============================================================
        r0_arrow = Arrow(
            axes.c2p(0, 0),
            axes.c2p(x0, y0),
            buff=0,
            color=ORANGE,
            stroke_width=5
        )

        self.play(GrowArrow(r0_arrow))

        mid_r0 = (
            r0_arrow.get_start()
            + r0_arrow.get_end()
        ) / 2

        v_r0 = (
            r0_arrow.get_end()
            - r0_arrow.get_start()
        )
        v_r0 = v_r0 / np.linalg.norm(v_r0)

        perp_r0 = np.array(
            [-v_r0[1], v_r0[0], 0]
        )

        r0_label = MathTex(
            r"\vec r_0",
            color=ORANGE
        ).scale(0.5)

        r0_label.move_to(mid_r0 + 0.2 * perp_r0)

        self.play(Write(r0_label))

        # ============================================================
        # Direction vector a
        # ============================================================
        direction_arrow = Arrow(
            axes.c2p(x0, y0),
            axes.c2p(x0 + a, y0 + b),
            buff=0,
            color=PURPLE,
            stroke_width=6,
        )

        self.play(GrowArrow(direction_arrow))

        mid_a = (
            direction_arrow.get_start()
            + direction_arrow.get_end()
        ) / 2

        v_a = (
            direction_arrow.get_end()
            - direction_arrow.get_start()
        )
        v_a = v_a / np.linalg.norm(v_a)

        perp_a = np.array(
            [-v_a[1], v_a[0], 0]
        )

        direction_label = MathTex(
            r"\vec a=\langle a,b\rangle",
            color=PURPLE
        ).scale(0.5)

        direction_label.move_to(
            mid_a + 0.6 * perp_a
        )

        self.play(Write(direction_label))

        # ============================================================
        # Point P(x,y)
        # ============================================================
        x = x0 + a * t_point
        y = y0 + b * t_point

        P = Dot(
            axes.c2p(x, y),
            color=RED,
            radius=0.08
        )

        P_label = MathTex(
            "P(x,y)",
            color=RED
        ).scale(0.5)

        P_label.next_to(
            P,
            UR,
            buff=0.15
        )

        self.play(
            FadeIn(P),
            Write(P_label)
        )

        # ============================================================
        # Position vector r
        # ============================================================
        r_arrow = Arrow(
            axes.c2p(0, 0),
            axes.c2p(x, y),
            buff=0,
            color=BLUE,
            stroke_width=5,
        )

        self.play(GrowArrow(r_arrow))

        mid_r = (
            r_arrow.get_start()
            + r_arrow.get_end()
        ) / 2

        v_r = (
            r_arrow.get_end()
            - r_arrow.get_start()
        )
        v_r = v_r / np.linalg.norm(v_r)

        perp_r = np.array(
            [-v_r[1], v_r[0], 0]
        )

        r_label = MathTex(
            r"\vec r",
            color=BLUE
        ).scale(0.5)

        r_label.move_to(v_r)

        self.play(Write(r_label))

        # ============================================================
        # Projection lines
        # ============================================================
        x_proj = DashedLine(
            axes.c2p(x, 0),
            axes.c2p(x, y),
            color=GRAY
        )

        y_proj = DashedLine(
            axes.c2p(0, y),
            axes.c2p(x, y),
            color=GRAY
        )

        self.play(
            Create(x_proj),
            Create(y_proj)
        )

        # ============================================================
        # x-coordinate label
        # ============================================================
        x_coord_label = MathTex(
            "x",
            color=BLACK
        ).scale(0.8)

        x_coord_label.next_to(
            axes.c2p(x, 0),
            DOWN
        )

        # ============================================================
        # y-coordinate label
        # ============================================================
        y_coord_label = MathTex(
            "y",
            color=BLACK
        ).scale(0.8)

        y_coord_label.next_to(
            axes.c2p(0, y),
            LEFT
        )

        self.play(
            Write(x_coord_label),
            Write(y_coord_label)
        )

        equation = MathTex(
            r"\vec r=\vec r_0+t\vec a",
            color=BLACK
        ).scale(0.4).move_to(axes.c2p(-3, 5.5))

        self.play(
            Write(equation)
        )

        self.wait(3)