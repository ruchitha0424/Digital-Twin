import sys
import json
import os

try:
    import bpy
except ImportError:
    bpy = None

def clear_scene():
    if not bpy: return
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)

def create_heart(risk_category):
    if not bpy: return None
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(0, 0, 1.4))
    heart = bpy.context.active_object
    heart.name = "Heart"
    
    mat = bpy.data.materials.new(name="HeartMaterial")
    color_map = {
        "Low Risk": (0.1, 0.8, 0.2, 1.0),
        "Moderate Risk": (0.95, 0.65, 0.1, 1.0),
        "At Risk": (0.9, 0.15, 0.15, 1.0),
    }
    mat.diffuse_color = color_map.get(risk_category, (0.5, 0.5, 0.5, 1.0))
    heart.data.materials.append(mat)
    return heart

def create_info_panel(text_lines):
    if not bpy: return None
    bpy.ops.object.text_add(location=(1.2, 0, 1.4))
    text_obj = bpy.context.active_object
    text_obj.name = "InfoPanel"
    text_obj.data.body = "\n".join(text_lines)
    text_obj.data.size = 0.12
    return text_obj

def main():
    if not bpy:
        print("Blender module (bpy) not available outside Blender CLI environment.")
        return

    # Parse CLI args passed after '--'
    args = sys.argv
    if "--" in args:
        cli_args = args[args.index("--") + 1:]
    else:
        cli_args = []

    input_json_path = cli_args[0] if len(cli_args) > 0 else "twin_input.json"
    output_glb_path = cli_args[1] if len(cli_args) > 1 else "patient_twin.glb"

    state = {}
    if os.path.exists(input_json_path):
        with open(input_json_path, "r") as f:
            state = json.load(f)

    clear_scene()
    
    risk_category = state.get('risk_category', 'Moderate Risk')
    create_heart(risk_category)

    eng = state.get('engineered_features', {})
    lines = [
        "CARDIOVASCULAR DIGITAL TWIN",
        f"Risk Category: {risk_category}",
        f"Risk Percentage: {state.get('risk_percentage', 0)}%",
        f"BMI: {eng.get('bmi', 'N/A')}",
        f"Pulse Pressure: {eng.get('pulse_pressure', 'N/A')} mmHg",
        f"MAP: {eng.get('map', 'N/A')} mmHg",
        "Model: Tuned Random Forest"
    ]
    
    ctx = state.get('context', {})
    if ctx.get('recent_surgery'):
        days = ctx.get('days_since_procedure')
        lines.append(f"Recent Procedure: {days} days ago" if days is not None else "Recent Procedure: Yes")
    if ctx.get('on_treatment'):
        lines.append("Currently On Treatment")

    create_info_panel(lines)

    bpy.ops.export_scene.gltf(filepath=output_glb_path, export_format='GLB')
    print(f"Successfully exported Blender 3D Digital Twin to {output_glb_path}")

if __name__ == '__main__':
    main()
