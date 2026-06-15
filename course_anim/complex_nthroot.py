from manim import *
import numpy as np

config.background_color = WHITE


class NthRootsDiagram(VGroup):

    def __init__(
        self,
        plane,
        r,
        theta,
        n,
        **kwargs,
    ):
        super().__init__(**kwargs)

        self.plane = plane
        self.r = r
        self.theta = theta
        self.n = n

        self.root_radius = r ** (1 / n)

        self.build()

    # ==================================================
    # Helpers
    # ==================================================

    def get_roots(self):

        roots = []

        for k in range(self.n):

            alpha = (
                self.theta + 2 * PI * k
            ) / self.n

            x = self.root_radius * np.cos(alpha)
            y = self.root_radius * np.sin(alpha)

            roots.append(
                {
                    "k": k,
                    "alpha": alpha,
                    "x": x,
                    "y": y,
                }
            )

        return roots

    def get_label_direction(self, y):

        if y > 0.1:
            return UP

        if y < -0.1:
            return DOWN

        return RIGHT

    # ==================================================
    # Build diagram
    # ==================================================

    def build(self):

        scale = self.plane.x_length / 8

        # ----------------------------------------------
        # Root circle
        # ----------------------------------------------

        root_circle = Circle(
            radius=self.root_radius * scale,
            color=BLUE,
            stroke_width=3,
        )

        root_circle.move_to(
            self.plane.c2p(0, 0)
        )

        # ----------------------------------------------
        # Containers
        # ----------------------------------------------

        dots = VGroup()
        root_labels = VGroup()
        radii = VGroup()
        alpha_arcs = VGroup()
        alpha_labels = VGroup()

        polygon_points = []

        roots = self.get_roots()

        for root in roots:

            k = root["k"]
            alpha = root["alpha"]
            x = root["x"]
            y = root["y"]

            point = self.plane.c2p(x, y)

            polygon_points.append(point)

            # ------------------------------------------
            # Root point
            # ------------------------------------------

            dot = Dot(
                point,
                color=RED,
                radius=0.10,
            )

            dots.add(dot)

            # ------------------------------------------
            # Root label
            # ------------------------------------------

            direction = self.get_label_direction(y)

            label = (
                MathTex(
                    rf"w_{{{k}}}",
                    color=BLACK,
                )
                .scale(0.55)
                .next_to(
                    dot,
                    direction,
                    buff=0.08,
                )
            )

            root_labels.add(label)

            # ------------------------------------------
            # Radius
            # ------------------------------------------

            radii.add(
                DashedLine(
                    self.plane.c2p(0, 0),
                    point,
                    color=GREEN,
                    stroke_width=3,
                )
            )

            # ------------------------------------------
            # Alpha arc
            # ------------------------------------------

            arc_radius = (
                0.35 + 0.22 * k
            )

            alpha_arc = Arc(
                radius=arc_radius,
                start_angle=0,
                angle=alpha,
                arc_center=self.plane.c2p(0, 0),
                color=ORANGE,
                stroke_width=3,
            )

            alpha_arcs.add(alpha_arc)

            # ------------------------------------------
            # Alpha label
            # ------------------------------------------

            mid_angle = alpha / 2

            lx = (
                arc_radius + 0.15
            ) * np.cos(mid_angle)

            ly = (
                arc_radius + 0.15
            ) * np.sin(mid_angle)

            alpha_label = (
                MathTex(
                    rf"\alpha_{{{k}}}",
                    color=BLACK,
                )
                .scale(0.45)
                .move_to(
                    self.plane.c2p(
                        lx,
                        ly,
                    )
                )
            )

            alpha_labels.add(
                alpha_label
            )

        # ----------------------------------------------
        # Polygon
        # ----------------------------------------------

        polygon = Polygon(
            *polygon_points,
            color=PURPLE,
            stroke_width=3,
        )

        # ----------------------------------------------
        # Title
        # ----------------------------------------------

        title = (
            MathTex(
                rf"\sqrt[{self.n}]{{z}}",
                color=BLACK,
            )
            .scale(0.55)
            .move_to(
                self.plane.c2p(
                    -3,
                    3.5,
                )
            )
        )

        # ----------------------------------------------
        # Formula
        # ----------------------------------------------

        formula = (
            MathTex(
                r"\alpha_k=\frac{\theta+2k\pi}{n}",
                color=BLACK,
            )
            .scale(0.4)
            .move_to(
                self.plane.c2p(
                    -2,
                    -3.5,
                )
            )
        )

        # ----------------------------------------------
        # Add everything
        # ----------------------------------------------

        self.root_circle = root_circle
        self.radii = radii
        self.dots = dots
        self.root_labels = root_labels
        self.polygon = polygon
        self.alpha_arcs = alpha_arcs
        self.alpha_labels = alpha_labels
        self.title = title
        self.formula = formula

        self.add(
            root_circle,
            radii,
            polygon,
            alpha_arcs,
            dots,
            root_labels,
            alpha_labels,
            title,
            formula,
        )


class NthRoots(Scene):

    def create_plane(self):

        plane = ComplexPlane(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            x_length=7,
            y_length=7,
            axis_config={
                "color": GREY,
                "stroke_width": 2,
            },
            background_line_style={
                "stroke_color": GREY,
                "stroke_width": 2,
                "stroke_opacity": 0.4,
            },
        )

        plane.add_coordinates()

        for lbl in plane.coordinate_labels:
            lbl.set_color(BLACK)
            lbl.scale(0.5)

        return plane

    def create_axis_labels(
        self,
        plane,
    ):

        re_label = (
            MathTex(
                r"\mathrm{Re}",
                color=BLACK,
            )
            .scale(0.45)
            .move_to(
                plane.c2p(
                    3.2,
                    -0.35,
                )
            )
        )

        im_label = (
            MathTex(
                r"\mathrm{Im}",
                color=BLACK,
            )
            .scale(0.45)
            .move_to(
                plane.c2p(
                    -0.35,
                    3.2,
                )
            )
        )

        return VGroup(
            re_label,
            im_label,
        )

    def construct(self):

        # ==========================================
        # PARAMETERS
        # ==========================================

        r = 20
        theta = PI / 3
        n = 4

        # ==========================================
        # PLANE
        # ==========================================

        plane = self.create_plane()

        axis_labels = (
            self.create_axis_labels(
                plane
            )
        )

        self.add(
            plane,
            axis_labels,
        )

        # ==========================================
        # DIAGRAM
        # ==========================================

        diagram = NthRootsDiagram(
            plane=plane,
            r=r,
            theta=theta,
            n=n,
        )

        # ==========================================
        # ANIMATION
        # ==========================================

        self.play(
            Write(diagram.title)
        )

        self.play(
            Create(
                diagram.root_circle
            )
        )

        self.play(
            Create(
                diagram.radii
            )
        )

        self.play(
            Create(
                diagram.dots
            )
        )

        self.play(
            Write(
                diagram.root_labels
            )
        )

        self.play(
            Create(
                diagram.polygon
            )
        )

        self.play(
            Create(
                diagram.alpha_arcs
            )
        )

        self.play(
            Write(
                diagram.alpha_labels
            )
        )

        self.play(
            Write(
                diagram.formula
            )
        )

        self.wait(3)