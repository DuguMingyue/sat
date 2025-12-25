import subprocess
import argparse
import sys
import os
import pymeshlab
import shutil
import trimesh

ms = pymeshlab.MeshSet()

# python .\sat_batch.py ..\models\11790.ply 0.02 0.05 1.0

parser = argparse.ArgumentParser(description="None")
parser.add_argument("input_mesh", type=str, help="input watertight model for SAT")
parser.add_argument("delta_min", type=float, help="min range delta of SAT")
parser.add_argument("delta_max", type=float, help="max range delta of SAT")
parser.add_argument("scale", type=float, help="scale of SAT")

def create_folder(file_path):
    # Extract file name without extension
    file_name = os.path.splitext(os.path.basename(file_path))[0]
    file_extension = os.path.splitext(os.path.basename(file_path))[1]
    file_name = file_name.split('_')[0]
    # Create folder with file name
    folder_path = "./BATCH/" + file_name
    os.makedirs(folder_path, exist_ok=True)
    return file_name, folder_path, file_extension

def convert_to_off(file_path, name):
    mesh = trimesh.load(file_path, process=False)
    r_path = "./" + name + ".off"
    print(r_path)
    mesh.export(r_path, file_type='off')
    return r_path

if __name__ == "__main__":
    argc = len(sys.argv)
    args = parser.parse_args()
    folder = args.input_mesh
    files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
    files = [f for f in files if "_sf.obj" in f]

    for i in range(len(files)):
        input_mesh = os.path.join(folder, files[i])
        file_name, output_path, file_ext = create_folder(input_mesh)
        off_path = input_mesh
        if file_ext.lower() != ".off":
            off_path = convert_to_off(input_mesh, file_name)

        # delta = args.delta_min
        # while delta <= args.delta_max:
        #     process = subprocess.Popen(['scale-axis.bat', file_name, str(delta), str(args.scale)])
        #     process.wait()
        #     f = file_name + "-" + str(delta)
        #     shutil.move(f, os.path.join(output_path, f))
        #     delta += 0.01
        #     shutil.move(off_path, os.path.join(output_path, file_name + ".off"))
