# PolyGen – Text-to-3D Asset Pipeline

## Project Overview

PolyGen is a Python-based prototype that explores a text-driven workflow for creating simple 3D assets.

The application accepts natural-language descriptions, identifies supported shapes and selected properties, generates procedural 3D geometry, displays an interactive preview, and allows users to download generated assets.

The project demonstrates how prompt processing and procedural geometry generation can be combined in a simple applications.

**Note:** The current prototype uses rule-based prompt processing and procedural geometry. It is not yet integrated with the trained AI text-to-3D model.

## Project Objectives

- Explore text-based 3D asset creation.
- Process natural-language object descriptions.
- Identify supported primitive shapes.
- Detect basic colour and material keywords.
- Generate procedural 3D meshes.
- Display interactive 3D previews.
- Provide OBJ and JSON download options.
- Develop a modular Python applications.

## Key Features

- Text prompt input through Streamlit.
- Prompt processing and keyword recognition.
- Cube, sphere, cylinder, cone and simple robot recognition. 
- Basic colour and material detection.
- Procedural 3D geometry generation.
- Interactive 3D visualization using Plotly.
- OBJ file download.
- JSON specification download.
- Unit testing for application modules.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Application interface |
| Plotly | 3D visualization |
| unittest | Unit testing |
| Git | Version control |
| GitHub | Code hosting |

## Project Workflow

1. User enters a text description.
2. The prompt-processing module analyzes the input.
3. Object shape and properties are identified.
4. A structured object specification is prepared.
5. The procedural generator creates 3D geometry.
6. Plotly displays the generated object.
7. The user can download the geometry as an OBJ file or its specification as JSON.

## System Architecture

```text
       User
        |
        v
   Text Prompt Input
        |
        v
   Prompt Processing
        |
        v
  Object Specification
        |
        v
 Procedural 3D Generation
        |
        v
 Interactive 3D Preview
        |
        v
     Asset Export
      /       \
     v         v
    OBJ       JSON
```

## Project Structure

```text
PolyGen-Text-to-3D-Asset-Pipeline/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── run_windows.bat
├── run_tests_windows.bat
│
├── src/
│   ├── __init__.py
│   ├── generator.py
│   ├── prompt_processor.py
│   └── primitive_generator.py
│
├── tests/
│   ├── test_generator.py
│   └── test_pipeline.py
│
└── docs/
    ├── architecture.md
    ├── project_documentation.md
    ├── testing_strategy.md
    ├── week1_progress.md
    ├── week2_progress.md
    ├── week3_progress.md
    └── week4_progress.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/PolyGen-Text-to-3D-Asset-Pipeline.git
```

### 2. Navigate to the Project Folder

```bash
cd PolyGen-Text-to-3D-Asset-Pipeline
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Execute the following command from the project root directory:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to use the application.

## Example Prompts

- Create a red cube.
- Generate a blue sphere.
- Create
