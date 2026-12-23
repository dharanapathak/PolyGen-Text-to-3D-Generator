"""Unit tests for PolyGen prompt processing and procedural mesh generation."""

import unittest

from src.prompt_processor import process_prompt
from src.primitive_generator import build_asset


class PromptProcessorTests(unittest.TestCase):
    def test_cube_and_aliases(self):
        self.assertEqual(process_prompt("Create a cube")["shape"], "cube")
        self.assertEqual(process_prompt("Create a box")["shape"], "cube")
        self.assertEqual(process_prompt("Create a block")["shape"], "cube")

    def test_all_supported_shapes(self):
        cases  = {
            "make a sphere": "sphere",
            "make a cylinder": "cylinder",
            "make a cone": "cone",
            "make a robot": "robot",
        }
        for prompt, expected in cases.items():
            with self.subTest(prompt=prompt):
                self.assertEqual(process_prompt(prompt)["shape"], expected)

    def test_colour_and_material_detection(self):
        result = process_prompt("Create a red wooden cube")
        self.assertEqual(result["color"], "red")
        self.assertEqual(result["material"], "wood")
        self.assertEqual(result["display_color"], "#e53935")

    def test_default_colour(self):
        result = process_prompt("Create a cube")
        self.assertEqual(result["color"], "not specified")
        self.assertTrue(result["display_color"].startswith("#"))

    def test_whitespace_is_normalized(self):
        result = process_prompt("  Create   a   cube  ")
        self.assertEqual(result["description"], "Create a cube")
        self.assertEqual(result["shape"], "cube")

    def test_case_insensitive_shape_detection(self):
        self.assertEqual(process_prompt("CREATE A SPHERE")["shape"], "sphere")

    def test_robot_has_priority_over_primitive_in_description(self):
        self.assertEqual(process_prompt("robot with a cube head")["shape"], "robot")

    def test_unsupported_prompt(self):
        result = process_prompt("Create a dragon")
        self.assertFalse(result["supported"])
        self.assertEqual(result["shape"], "unsupported")

    def test_empty_and_invalid_prompts(self):
        with self.assertRaises(ValueError):
            process_prompt("   ")
        with self.assertRaises(TypeError):
            process_prompt(123)


class PrimitiveGeneratorTests(unittest.TestCase):
    def test_each_primitive_builds_plotly_mesh_and_obj(self):
        prompts = ("Create a cube", "Create a sphere", "Create a cylinder", "Create a cone")
        for prompt in prompts:
            with self.subTest(prompt=prompt):
                meshes = build_asset(process_prompt(prompt))
                self.assertEqual(len(meshes), 1)
                mesh = meshes[0]
                self.assertGreater(len(mesh["x"]), 0)
                self.assertGreater(len(mesh["i"]), 0)
                self.assertEqual(len(mesh["i"]), len(mesh["j"]))
                self.assertEqual(len(mesh["i"]), len(mesh["k"]))
                self.assertIn("v ", mesh["obj"])
                self.assertIn("f ", mesh["obj"])

    def test_robot_is_multi_part(self):
        meshes = build_asset(process_prompt("Create a blue robot"))
        self.assertGreaterEqual(len(meshes), 8)
        self.assertTrue(any(mesh["name"] == "robot_head" for mesh in meshes))

    def test_obj_face_indices_are_valid_for_combined_robot(self):
        meshes = build_asset(process_prompt("Create a robot"))
        total_vertices = sum(mesh["vertex_count"] for mesh in meshes)
        all_face_indices = []
        for mesh in meshes:
            for line in mesh["obj"].splitlines():
                if line.startswith("f "):
                    all_face_indices.extend(int(value) for value in line.split()[1:])
        self.assertTrue(all_face_indices)
        self.assertGreaterEqual(min(all_face_indices), 1)
        self.assertLessEqual(max(all_face_indices), total_vertices)

    def test_unsupported_asset_is_rejected(self):
        with self.assertRaises(ValueError):
            build_asset(process_prompt("Create a dragon"))

    def test_invalid_specification_type_is_rejected(self):
        with self.assertRaises(TypeError):
            build_asset("cube")


if __name__ == "__main__":
    unittest.main()
