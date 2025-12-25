import argparse
import sys
import os
import glob

parser = argparse.ArgumentParser(description="None")
parser.add_argument("input_ma", type=str, help="input ma file")

def load_ma(filepath):
    lines = []
    with open(filepath) as file:
        for line in file:
            lines.append(line)
    l_id = 0
    info  = lines[l_id].split(' ')
    v_num, e_num, f_num = int(info[0]), int(info[1]), int(info[2])
    # print("v num:{} e_num:{} f_num: {}".format(v_num, e_num, f_num))
    l_id += 1

    v_nbr_set = []
    faces = []
    for i in range(v_num):
        v_nbr_set.append(set())
        l_id += 1

    for i in range(e_num):
        l_id += 1

    f_set = set()
    for i in range(f_num):
        f_prop = lines[l_id].strip().split(" ")
        v1,v2,v3 = int(f_prop[1]),int(f_prop[2]),int(f_prop[3])
        v_nbr_set[v1].add(v2)
        v_nbr_set[v1].add(v3)
        v_nbr_set[v2].add(v1)
        v_nbr_set[v2].add(v3)
        v_nbr_set[v3].add(v1)
        v_nbr_set[v3].add(v2)
        faces.append((v1,v2,v3))
        f_set.add(frozenset([v1,v2,v3]))
        l_id += 1

    tet_set = set()
    for i in range(f_num):
        f = faces[i]
        v1,v2,v3 = f[0],f[1],f[2]
        v1_nbr,v2_nbr,v3_nbr = v_nbr_set[v1], v_nbr_set[v2], v_nbr_set[v3]
        shared_v = v1_nbr.intersection(v2_nbr, v3_nbr)
        shared_v.discard(v1)
        shared_v.discard(v2)
        shared_v.discard(v3)
        
        for sv in shared_v:
            f1 = frozenset([v1,v2,sv])
            f2 = frozenset([v1,v3,sv])
            f3 = frozenset([v2,v3,sv])
            valid = (f1 in f_set) and (f2 in f_set) and (f3 in f_set)
            if valid:
                tet = frozenset([v1,v2,v3,sv])
                tet_set.add(tet)
            # if len(shared_v) != 0:
            #     print(shared_v)
            #     print("f:{}, v1:{} {} v2:{} {} v3:{} {}".format(i,v1, v1_nbr, v2, v2_nbr, v3, v3_nbr))
            #     print(valid)
            #     break

    tet_num = len(tet_set)
    
    return v_num, e_num, f_num, tet_num


if __name__ == "__main__":
    argc = len(sys.argv)
    args = parser.parse_args()
    v_num, e_num, f_num, t_num = load_ma(args.input_ma)
    print("v num:{} e_num:{} f_num: {}, t_num: {} Euler: {}".format(v_num, e_num, f_num, t_num, v_num - e_num + f_num - t_num))
    #ma_files = glob.glob(os.path.join(args.input_ma, '**', '*.ma'), recursive=True)
    #for file in ma_files:
    #    v_num, e_num, f_num, t_num = load_ma(file)
    #    print("{} v num:{} e_num:{} f_num: {}, t_num: {} Euler: {}".format(file, v_num, e_num, f_num, t_num, v_num - e_num + f_num - t_num))
