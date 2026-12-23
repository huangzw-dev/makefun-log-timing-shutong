# Author: 书童
import sys,re
t=sum(map(float,re.findall(r"took=([\d.]+)ms",sys.stdin.read())));print(int(t)if t==int(t)else t)
