import csv
import ast
with open("D:\\Project\\科研可视化与论文制图作品集\\cases\\02_UR10e运动规划多面板Figure\\A Multimodal Motion Planning Dataset Synchronized\\Processed Data\\ros-tcp-pose-topic.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if(row['tour']=='1' and row['algoritm']=='SBL'):
            print(f"Algorithm:: {row['algoritm']}")
            print(f"Tour:: {row['tour']}")
            a=ast.literal_eval(row['header'])
            print(f"Time:: {int(a['sec'])-1762157179+(int(a['nanosec'])-111318806)/1000000000}")
            b=ast.literal_eval(row['pose'])
            c=b['position']
            print(f"x::{c['x']}")
            print(f"y::{c['y']}")
            print(f"z::{c['z']}")
            l
