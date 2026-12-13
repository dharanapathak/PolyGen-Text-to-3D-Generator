""""Streamlit interface for the PolyGen procedural 3D asset prototype.""""

import json
import re

import plotly.graph_objects as go
import streamlit as st

from src.prompt_processor import process_prompt
from src.primitive_generator import build_asset


st.set_page_config(
    page_title="PolyGen | Text-to-3D Asset Pipeline",
    page_icon="🧊",
    layout="wide",
)

st.title("🧊 PolyGen — Text-to-3D Asset Pipeline")
st.caption("Generative AI learning prototype • Group 8 • Infotact Solutions")
st.info(
    "PolyGen currently uses rule-based prompt processing and procedural 3D geometry. "
    "It is not yet connected to a trained AI text-to-3D model."
)

with st.sidebar:
    st.header("Supported objects")
    st.markdown(
        "- Cube / box / block\n"
        "- Sphere / ball / globe\n"
        "- Cylinder / tube\n"
        "- Cone\n"
        "- Simple multi-part robot"
    )
    st.caption(
        "The prototype can recognize common colour and material words. "
        "Material is currently descriptive metadata; it does not create physical textures."
    )

prompt = st.text_area(
    "Describe a 3D object",
    placeholder="Examples: a red cube, a metallic blue sphere, or a green robot",
    height=110,
)

generate_clicked = st.button(
    "Generate prototype asset",
    type="primary",
    disabled=not prompt.strip(),
)

if generate_clicked:
    try:
        parsed = process_prompt(prompt)

        if not parsed["supported"]:
            st.warning(
                "I could not identify a supported object. Try cube, sphere, "
                "cylinder, cone, or robot."
            )
            st.caption(f"Processed description: {parsed['description']}")
        else:
            meshes = build_asset(parsed)

            st.subheader("Prompt analysis")
            col1, col2, col3 = st.columns(3)
            col1.metric("Detected shape", parsed["shape"].title())
            col2.metric("Detected colour", parsed["color"].title())
            col3.metric("Detected material", parsed["material"].title())
            if parsed["color"] == "not specified":
                st.caption("No colour keyword was found; a default blue display colour is used.")
            if parsed["material"] != "not specified":
                st.caption("Material is recognized as prompt metadata; physical material rendering is not implemented.")
            st.write(f"**Processed description:** {parsed['description']}")

            with st.expander("View structured object specification"):
                st.json(parsed)

            figure = go.Figure()
            for mesh in meshes:
                mesh_color = "#263238" if mesh["name"].endswith("eye") else parsed["display_color"]
                figure.add_trace(
                    go.Mesh3d(
                        x=mesh["x"],
                        y=mesh["y"],
                        z=mesh["z"],
                        i=mesh["i"],
                        j=mesh["j"],
                        k=mesh["k"],
                        color=mesh_color,
                        opacity=1.0,
                        name=mesh["name"],
                        flatshading=True,
                        showscale=False,
                    )
                )

            figure.update_layout(
                scene={
                    "aspectmode": "data",
                    "xaxis_title": "X",
                    "yaxis_title": "Y",
                    "zaxis_title": "Z",
                },
                height=560,
                margin={"l": 0, "r": 0, "t": 25, "b": 0},
                showlegend=False,
            )
            st.plotly_chart(figure, use_container_width=True)

            # Each mesh OBJ fragment uses global face indices. The fragments
            # can therefore be concatenated into one multi-object OBJ file.
            obj_text = (
                "# PolyGen procedural prototype OBJ\n"
                + "\n".join(mesh["obj"] for mesh in meshes)
                + "\n"
            )
            safe_shape = re.sub(r"[^a-z0-9_-]+", "_", parsed["shape"].lower()).strip("_")
            st.download_button(
                "Download 3D asset (.obj)",
                data=obj_text,
                file_name=f"polygen_{safe_shape or 'asset'}.obj",
                mime="text/plain",
            )
            st.download_button(
                "Download prompt specification (.json)",
                data=json.dumps(parsed, indent=2),
                file_name=f"polygen_{safe_shape or 'asset'}_spec.json",
                mime="application/json",
            )
            st.success(
                f"Procedural geometry generated from {len(meshes)} mesh part(s). "
                "This is rule-based geometry, not an AI-generated 3D model."
            )

    except (TypeError, ValueError) as error:
        st.error(str(error))
    except Exception as error:  # Surface unexpected errors while keeping the app usable.
        st.exception(error)
