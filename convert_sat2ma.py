import numpy as np
import igl
import os
import sys
import argparse


def read_moff(file_path):
    print(f"reading {file_path}")
    with open(file_path, 'r') as file:
        # Read the first line to determine the number of lines to read
        num_spheres = int(file.readline().split()[1])
        # Read the specified number of lines
        spheres = [list(map(float, file.readline().split())) for _ in range(num_spheres)]
        print(f"#spheres: {len(spheres)}")

    return np.array(spheres)

def read_off(file_path):
    print(f"reading {file_path}")
    v, f = igl.read_triangle_mesh(file_path)
    e = igl.edges(f)
    print(f"#edge: {len(e)}")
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
    new_file_path = f"{base_name}.{new_extension}"
    return new_file_path

def main(moff_file_path):
    if not os.path.exists(moff_file_path):
        print(f"Error: File '{file_path}' does not exist.")
        return
        
    off_file_path = replace_extension(moff_file_path, "off")
    if not os.path.exists(off_file_path):
        print(f"Error: File '{off_file_path}' does not exist.")
        return
    
    ma_file_path = replace_extension(moff_file_path, "ma")
    spheres = read_moff(moff_file_path)
    vertices, edges, faces = read_off(off_file_path)
    write_ma_file(ma_file_path, spheres, edges, faces)

# # run single moff file
# if __name__ == "__main__":
#     if len(sys.argv) != 2:
#         print("Usage: python convert_sat2ma.py input_moff_file")
#         sys.exit(1)
#     moff_file_path = sys.argv[1]
#     main(moff_file_path)


# run all .moff files recursively under the sub-subdirectory
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python convert_sat2ma.py input_moff_folder")
        sys.exit(1)
    folder = sys.argv[1]
    print(folder)
    r = []
    for root, dirs, files in os.walk(folder):
        for name in files:
            if ".moff" in name:
                r.append(os.path.join(root, name))
    for moff_file in r:
        print(moff_file)
        main(moff_file)