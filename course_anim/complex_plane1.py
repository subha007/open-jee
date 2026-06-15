from manim import *
import numpy as np

config.background_color = WHITE


class ComplexPlaneExample(Scene):

    def create_complex_point(
        self,
        plane,
        z,
        point_color=RED,
        vector_color=BLUE,
        arc_color=GREEN,
        arc_radius=0.8,
        text_scale=1.3,
    ):
        x = np.real(z)
        y = np.imag(z)

        origin = plane.c2p(0, 0)
        point_pos = plane.c2p(x, y)

        # Origin
        origin_dot = Dot(
            origin,
            color=BLACK,
            radius=0.08,
        )

        origin_label = (
            MathTex("O", color=BLACK)
            .scale(text_scale)
            .next_to(origin_dot, DOWN + LEFT, buff=0.10)
        )

        # Point P
        point = Dot(
            point_pos,
            color=point_color,
            radius=0.12,
        )

        point_label = (
            MathTex(
                rf"P({x:g},{y:g})",
                color=BLACK,
            )
            .scale(text_scale)
            .next_to(point, UP + RIGHT, buff=0.15)
        )

        # Vector OP
        vector = Arrow(
            start=origin,
            end=point_pos,
            buff=0,
            color=vector_color,
            stroke_width=8,
            max_tip_length_to_length_ratio=0.15,
        )

        # |z|
        midpoint = (origin + point_pos) / 2

        modulus_label = (
            MathTex(
                r"|z|",
                color=BLACK,
            )
            .scale(text_scale)
            .next_to(midpoint, UP, buff=0.12)
        )

        # Argument
        theta = np.arctan2(y, x)

        arc = Arc(
            radius=arc_radius,
            start_angle=0,
            angle=theta,
            arc_center=origin,
            color=arc_color,
            stroke_width=6,
        )

        # θ label
        theta_mid = theta / 2

        theta_position = origin + np.array(
            [
                (arc_radius + 0.25) * np.cos(theta_mid),
                (arc_radius + 0.25) * np.sin(theta_mid),
                0,
            ]
        )

        theta_label = (
            MathTex(
                r"\theta",
                color=BLACK,
            )
            .scale(text_scale)
            .move_to(theta_position)
        )

        return VGroup(
            origin_dot,
            origin_label,
            point,
            point_label,
            vector,
            modulus_label,
            arc,
            theta_label,
        )

    def construct(self):

        # Professional-sized plane with margins
        plane = ComplexPlane(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            x_length=8,
            y_length=6,
            axis_config={
                "color": BLACK,
                "stroke_width": 5,
            },
            background_line_style={
                "stroke_color": GREY,
                "stroke_width": 2,
                "stroke_opacity": 0.4,
            },
        )

        plane.add_coordinates()

        # Coordinate labels
        if hasattr(plane, "coordinate_labels"):
            for label in plane.coordinate_labels:
                label.set_color(BLACK)
                label.scale(1.15)

        # Real axis label
        real_label = (
            MathTex(
                r"\mathrm{Re}",
                color=BLACK,
            )
            .scale(1.4)
            .move_to(
                plane.c2p(3.7, -0.35)
            )
        )

        # Imaginary axis label
        imag_label = (
            MathTex(
                r"\mathrm{Im}",
                color=BLACK,
            )
            .scale(1.4)
            .move_to(
                plane.c2p(-0.45, 2.7)
            )
        )

        self.add(
            plane,
            real_label,
            imag_label,
        )

        # Example complex number
        z = 3 + 2j

        complex_point = self.create_complex_point(
            plane=plane,
            z=z,
            point_color=RED,
            vector_color=BLUE,
            arc_color=GREEN,
            arc_radius=0.7,
            text_scale=1.3,
        )

        self.play(
            Create(complex_point),
            run_time=2,
        )

        self.wait(2)