import os
import json
import subprocess
import shutil

def update_blender_twin(state: dict, output_dir: str = None) -> str:
    """
    Invokes Blender CLI to regenerate the 3D patient twin GLB model.
    Falls back gracefully if Blender is not installed or available on PATH.
    """
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if output_dir is None:
        output_dir = os.path.join(base_dir, 'backend', 'static')
    
    os.makedirs(output_dir, exist_ok=True)
    output_glb = os.path.join(output_dir, 'patient_twin.glb')
    temp_json = os.path.join(base_dir, 'backend', 'static', 'twin_input.json')

    with open(temp_json, 'w') as f:
        json.dump(state, f, indent=2)

    script_path = os.path.join(base_dir, 'blender', 'build_twin.py')

    blender_bin = shutil.which("blender")
    if not blender_bin:
        print("[Blender Service] Notice: 'blender' CLI binary not found on system PATH. 3D GLB export skipped; frontend WebGL 3D canvas fallback active.")
        return output_glb

    try:
        subprocess.run([
            blender_bin, "--background", "--python", script_path,
            "--", temp_json, output_glb
        ], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        print(f"[Blender Service] Successfully updated 3D GLB model: {output_glb}")
    except Exception as e:
        print(f"[Blender Service] Warning: Blender execution failed ({e}). WebGL fallback enabled.")

    return output_glb
