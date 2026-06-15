from manim import *
from matplotlib.pyplot import axes
import numpy as np


class NormalFormOfLine(Scene):
    def construct(self):
        # White background
        self.camera.background_color = WHITE

        # Parameters
        theta = PI / 4  # 45 degrees
        p = 3

        # Coordinate axes
        axes = Axes(
            x_range=[-6, 6, 1],
            y_range=[-6, 6, 1],
            x_length=6.5,
            y_length=6.5,
            axis_config={
                "color": BLACK,
                "include_numbers": True,
                "font_size": 15,
            },
        )

        axis_labels = axes.get_axis_labels(
            Tex("x", color=BLACK),
            Tex("y", color=BLACK),
        )

        self.add(axes, axis_labels)

        # ------------------------------------------------------------------
        # Normal vector direction
        # ------------------------------------------------------------------
        n = np.array([np.cos(theta), np.sin(theta), 0])

        # Foot of perpendicular from origin to line
        foot = p * n

        # Direction vector of the line (perpendicular to normal)
        d = np.array([-np.sin(theta), np.cos(theta), 0])

        # Endpoints for drawing a long line
        line_start = foot - 8 * d
        line_end = foot + 8 * d

        # Convert to scene coordinates
        start_pt = axes.c2p(line_start[0], line_start[1])
        end_pt = axes.c2p(line_end[0], line_end[1])

        # Blue line: x cos(theta) + y sin(theta) = p
        line = Line(
            start_pt,
            end_pt,
            color=BLUE,
            stroke_width=6,
        )

        self.play(Create(line))

        # ------------------------------------------------------------------
        # Normal vector from origin to line
        # ------------------------------------------------------------------
        origin = axes.c2p(0, 0)
        foot_point = axes.c2p(foot[0], foot[1])

        normal_arrow = Arrow(
            origin,
            foot_point,
            buff=0,
            color=YELLOW,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.12,
        )

        self.play(GrowArrow(normal_arrow))

        # ------------------------------------------------------------------
        # Mark foot of perpendicular
        # ------------------------------------------------------------------
        foot_dot = Dot(foot_point, color=RED, radius=0.08)

        self.play(FadeIn(foot_dot))

        coord_label = MathTex(
            rf"\left(x,\,y\right)",
            color=BLACK
        ).scale(0.5)

        coord_label.next_to(foot_dot, UR, buff=0.1)

        self.play(
            FadeIn(foot_dot),
            Write(coord_label)
        )

        # ------------------------------------------------------------------
        # Label distance p
        # ------------------------------------------------------------------
        p_label = MathTex("p", color=BLACK).scale(0.7)

        p_label.move_to(
            (origin + foot_point) / 2 + 0.3 * UP
        )

        self.play(Write(p_label))

        # ------------------------------------------------------------------
        # Right-angle marker at foot
        # ------------------------------------------------------------------
        unit_d = d / np.linalg.norm(d)
        unit_n = n / np.linalg.norm(n)

        size = 0.35

        A = foot + size * unit_d
        B = foot + size * unit_d + size * unit_n
        C = foot + size * unit_n

        corner = axes.c2p(*foot[:2])
        p1 = axes.c2p(A[0], A[1])
        p2 = axes.c2p(B[0], B[1])
        p3 = axes.c2p(C[0], C[1])

        epsilon = 0.01
        side1 = Line(corner, p1, color=BLUE, stroke_width=4)
        side2 = Line(
            p1,
            p2 + epsilon * (p2 - p1) / np.linalg.norm(p2 - p1),
            color=BLACK,
            stroke_width=4,
        )

        side3 = Line(
            p2 - epsilon * (p3 - p2) / np.linalg.norm(p3 - p2),
            p3,
            color=BLACK,
            stroke_width=4,
        )

        right_angle = VGroup(side1, side2, side3)

        right_angle.rotate(
            angle=PI,                      # 180°
            about_point=axes.c2p(*foot[:2])
        )

        self.play(Create(right_angle))

        # ------------------------------------------------------------------
        # Angle theta between +x-axis and normal
        # ------------------------------------------------------------------
        angle_arc = Angle(
            Line(origin, axes.c2p(1, 0)),
            Line(origin, foot_point),
            radius=0.9,
            color=GREEN,
        )

        theta_label = MathTex(r"\theta", color=BLACK).scale(0.7)
        theta_label.move_to(
            origin + 1 * RIGHT + 0.45 * UP
        )

        self.play(Create(angle_arc), Write(theta_label))

        # ------------------------------------------------------------------
        # Equation at top
        # ------------------------------------------------------------------
        equation = MathTex(
            r"x\cos\theta + y\sin\theta = p",
            color=BLACK
        ).scale(0.5).move_to(axes.c2p(-5, -1.5))

        equation.to_edge(UP)

        self.play(Write(equation))

        self.wait(3)