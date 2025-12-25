import numpy as np
import trimesh
import os
import sys


def read_moff(file_path):
    print(f"reading {file_path}")
    with open(file_path, 'r') as file:
        num_spheres = int(file.readline().split()[1])
        spheres = [list(map(float, file.readline().split())) for _ in range(num_spheres)]
        print(f"#spheres: {len(spheres)}")

    return np.array(spheres)


def read_off(file_path):
    print(f"reading {file_path}")
    mesh = trimesh.load(file_path, file_type='off', process=False)
    
    if not mesh.is_watertight:
        print("Warning: Mesh is not watertight")
    
    v = mesh.vertices
    f = mesh.faces
    e = mesh.edges_unique

    print(f"#edges: {len(e)}")
    print(f"#faces: {len(f)}")

    return v, e, f


def write_ma_file(ma_file_path, spheres, edges, faces):
    print(f"saving to {ma_file_path}")
    with open(ma_file_path, 'w') as file:
        file.write(f"{len(spheres)} {len(edges)} {len(faces)}\n")
        for sphere in spheres:
            x, y, z, r = sphere
            file.write(f"v {x} {y} {z} {r}\n")
        for edge in edges:
            file.write(f"e {edge[0]} {edge[1]}\n")
        for face in faces:
            file.write(f"f {face[0]} {face[1]} {face[2]}\n")


def replace_extension(file_path, new_extension):
    base_name, _ = os.path.splitext(file_path)
    return f"{base_name}.{new_extension}"


def main(moff_file_path):
    if not os.path.exists(moff_file_path):
        print(f"Error: File '{moff_file_path}' does not exist.")
        return

    off_file_path = replace_extension(moff_file_path, "off")
    if not os.path.exists(off_file_path):
        print(f"Error: File '{off_file_path}' does not exist.")
        return

    ma_file_path = replace_extension(moff_file_path, "ma")
    spheres = read_moff(moff_file_path)
    vertices, edges, faces = read_off(off_file_path)
    write_ma_file(ma_file_path, spheres, edges, faces)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python sat2ma.py input_moff_folder")
        sys.exit(1)
    folder = sys.argv[1]
    print(folder)
    r = []
    for root, dirs, files in os.walk(folder):
        for name in files:
            if name.endswith(".moff"):
                r.append(os.path.join(root, name))
    for moff_file in r:
        print(moff_file)
        main(moff_file)
