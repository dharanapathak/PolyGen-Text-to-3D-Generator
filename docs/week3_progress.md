# Week 3 – Integration, Development and Testing

## Objective

Connect prompt interpretation to procedural 3D generation and provide a visual and export workflow for supported primitive objects.

## Implementation Included

- Integrated the Streamlit interface with `process_prompt()` and `build_asset()`.
- Added keyword-based shape, colour, and material recognition.
- Added procedural mesh builders for cube, sphere, cylinder, and cone.
- Added a simple multi-part robot assembled from primitive meshes.
- Connected generated mesh arrays to Plotly for 3D preview.
- Added OBJ and JSON specification download options.
- Added unit tests for prompt handling, geometry output, robot composition, and OBJ indexing.

## Scope Note

The implementation is rule-based and procedural. It does not claim to generate complex objects through a trained AI model.

## Validation

Run the automated suite from the project root with:

```bash
python -m unittest discover -s tests -v
```

Only record the test run as successful when the command completes with all tests passing in the target environment.
