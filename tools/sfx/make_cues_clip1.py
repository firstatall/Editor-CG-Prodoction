"""Cue sheet for clip 1 CG (timings match tools/cg-render-3d/scenes1.js)."""
import json, math

def prog(t, a, b): return min(1, max(0, (t - a) / (b - a)))
def in_out_sine(u): return -(math.cos(math.pi * u) - 1) / 2

# S2: when the thread head passes each year marker
freeze, step, endx = 10.4, 3.2, 4 * 3.2 + .5
def head(t):
    if t >= freeze: return endx
    u = in_out_sine(prog(t, .8, 8)) * .62 + .38 * prog(t, 8, freeze) ** 3
    return -4 + u * (endx + 4)
year_ticks = []
for i in range(5):
    t = next(x / 100 for x in range(0, 1100) if head(x / 100) >= i * step - .4)
    year_ticks.append({"t": t, "type": "tick", "f": 1500 + 120 * i, "db": -4})

clips = [
 {"name": "C1_S1_Map_Thailand_580", "dur": 12, "cues": [
   {"t": 0, "type": "drone", "dur": 12, "f": 55, "db": -6},
   {"t": 0.0, "type": "whoosh", "dur": 1.8, "lo": 200, "hi": 1800, "db": -8},
   {"t": 0.9, "type": "shimmer", "dur": 2.2, "density": 22, "db": -6},
   {"t": 2.0, "type": "thump", "f0": 110, "db": -8},
   {"t": 3.0, "type": "whoosh", "dur": 2.6, "lo": 400, "hi": 5000, "peak": .5, "db": -9},
   {"t": 7.05, "type": "riser", "dur": 1.4, "align": "end", "db": -4},
   {"t": 7.05, "type": "impact", "db": 0},
   {"t": 7.0, "type": "ticks", "t1": 8.6, "n": 24, "db": -10},
   {"t": 8.6, "type": "shimmer", "dur": 1.6, "density": 30, "db": -4},
   {"t": 8.9, "type": "whoosh", "dur": 1.5, "lo": 900, "hi": 6000, "pan_from": -.8, "pan_to": .8, "db": -10}]},
 {"name": "C1_S2_Timeline_2536-2540_Freeze", "dur": 15, "cues": [
   {"t": 0, "type": "drone", "dur": 10.6, "f": 49, "fade": 2, "db": -6},
   *year_ticks,
   {"t": 7.6, "type": "whoosh", "dur": 2.0, "lo": 300, "hi": 2500, "db": -10},
   {"t": 10.4, "type": "tapestop", "dur": 1.6, "db": -2},
   {"t": 10.4, "type": "thump", "dur": 1.4, "f0": 60, "db": -4},
   {"t": 11.0, "type": "drone", "dur": 4.0, "f": 41, "fade": 1.2, "db": -16}]},
 {"name": "C1_S3_Braid_Agencies", "dur": 10, "cues": [
   {"t": 0, "type": "drone", "dur": 10, "f": 55, "db": -8},
   *[{"t": .3 + i * .28, "type": "whoosh", "dur": 2.4, "lo": 250 + 60 * i, "hi": 2600 + 400 * i, "pan_from": [-.9, -.6, .2, .6, -1][i], "pan_to": 0, "db": -11} for i in range(5)],
   {"t": 3.3, "type": "riser", "dur": 1.6, "align": "end", "db": -4},
   {"t": 3.3, "type": "impact", "db": 0},
   {"t": 3.35, "type": "shimmer", "dur": 1.5, "density": 28, "db": -6},
   {"t": 3.6, "type": "whoosh", "dur": 2.8, "lo": 150, "hi": 4000, "peak": .35, "pan_from": -.3, "pan_to": .9, "db": -3}]},
 {"name": "C1_S4_Hope_LightSweep_onBlack", "dur": 3, "cues": [
   {"t": 0, "type": "whoosh", "dur": 2.6, "lo": 600, "hi": 7000, "air": .8, "db": -6},
   {"t": .3, "type": "shimmer", "dur": 2.2, "density": 26, "lo": 3000, "hi": 9000, "db": -4}]},
 {"name": "C1_S4_Counter_48", "dur": 9, "cues": [
   {"t": 0, "type": "drone", "dur": 9, "f": 62, "db": -9},
   *[{"t": k * .22, "type": "whoosh", "dur": .8, "lo": 500, "hi": 6000, "peak": .7, "pan_from": (-1) ** k * .8, "pan_to": -(-1) ** k * .8, "db": -9} for k in range(5)],
   {"t": 3.4, "type": "riser", "dur": 2.0, "align": "end", "f0": 120, "f1": 1000, "db": -5},
   {"t": 1.3, "type": "ticks", "t1": 3.4, "n": 24, "f": 1800, "db": -10},
   {"t": 3.4, "type": "impact", "db": 0},
   {"t": 3.45, "type": "shimmer", "dur": 1.4, "density": 24, "db": -6},
   {"t": 4.6, "type": "whoosh", "dur": 1.8, "lo": 1200, "hi": 7000, "air": .7, "db": -12}]},
 {"name": "C1_S4_Stamp_17May2549", "dur": 5, "cues": [
   {"t": .15, "type": "whoosh", "dur": .3, "lo": 400, "hi": 3000, "peak": .8, "db": -10},
   {"t": .42, "type": "thump", "dur": 1.0, "f0": 95, "db": 0},
   {"t": 1.0, "type": "shimmer", "dur": 1.2, "density": 20, "lo": 4000, "hi": 9000, "db": -8}]},
 {"name": "C1_S5_Network_Branching", "dur": 12, "cues": [
   {"t": 0, "type": "drone", "dur": 12, "f": 52, "db": -6},
   {"t": .2, "type": "whoosh", "dur": 1.4, "lo": 200, "hi": 1600, "db": -9},
   *[{"t": 1.2 + k * .33 + (k % 3) * .07, "type": "tick", "f": 2600 + 180 * (k % 5), "db": -14} for k in range(14)],
   {"t": 1.5, "type": "shimmer", "dur": 5, "density": 8, "db": -10},
   {"t": 4.5, "type": "whoosh", "dur": 7.0, "lo": 150, "hi": 1200, "peak": .45, "air": .2, "db": -12}]},
 {"name": "C1_S5_Growth_48-60-80-92", "dur": 12, "cues": [
   {"t": 0, "type": "drone", "dur": 12, "f": 55, "db": -9},
   *[{"t": tt, "type": "riser", "dur": .6, "align": "end", "f0": 200 * (1.2 ** i), "f1": 700 * (1.2 ** i), "db": -10} for i, tt in enumerate([.6, 3.1, 5.6, 8.1])],
   *[{"t": tt, "type": "thump", "f0": 80 + 15 * i, "db": -4 + i} for i, tt in enumerate([.6, 3.1, 5.6])],
   {"t": 8.1, "type": "impact", "db": 0},
   {"t": 8.15, "type": "shimmer", "dur": 2.0, "density": 26, "db": -5}]},
 {"name": "C1_S7_580_to_Mosaic_DRAFT", "dur": 9, "cues": [
   {"t": 0, "type": "drone", "dur": 9, "f": 58, "db": -8},
   {"t": 0, "type": "shimmer", "dur": 1.2, "density": 14, "db": -10},
   {"t": 1.3, "type": "swell", "dur": .9, "align": "end", "db": -6},
   {"t": 1.3, "type": "glass", "db": -2},
   {"t": 2.0, "type": "whoosh", "dur": 3.0, "lo": 400, "hi": 5000, "peak": .4, "air": .6, "db": -6},
   {"t": 5.6, "type": "whoosh", "dur": 2.4, "lo": 900, "hi": 6000, "pan_from": -.9, "pan_to": .9, "db": -11}]},
 {"name": "C1_S8_Floor_Thread_onBlack", "dur": 7, "cues": [
   {"t": .2, "type": "whoosh", "dur": 3.5, "lo": 200, "hi": 3000, "peak": .85, "pan_from": .3, "pan_to": 0, "db": -5},
   {"t": 3.6, "type": "thump", "f0": 85, "db": -4},
   {"t": 3.65, "type": "shimmer", "dur": 3.0, "density": 10, "db": -8}]},
 {"name": "C1_S8_Thread_BurstToCamera", "dur": 2.5, "cues": [
   {"t": 1.25, "type": "riser", "dur": 1.25, "align": "end", "f0": 150, "f1": 1600, "db": -2},
   {"t": .6, "type": "whoosh", "dur": .9, "lo": 600, "hi": 8000, "peak": .8, "pan_from": 0, "pan_to": 0, "db": -4},
   {"t": 1.3, "type": "impact", "dur": 1.2, "db": 0}]},
 {"name": "C1_S8_EndCard_20Years_MedSUT", "dur": 8, "cues": [
   {"t": 0, "type": "whoosh", "dur": 2.3, "lo": 250, "hi": 3000, "peak": .6, "pan_from": -.9, "pan_to": 0, "db": -6},
   {"t": 2.3, "type": "impact", "dur": 3.0, "f0": 52, "f1": 30, "db": -2},
   {"t": 2.35, "type": "shimmer", "dur": 2.5, "density": 18, "db": -6},
   {"t": 2.0, "type": "drone", "dur": 6, "f": 55, "fade": 1.5, "db": -8},
   {"t": 4.2, "type": "whoosh", "dur": 1.8, "lo": 1500, "hi": 8000, "air": .9, "db": -14}]},
 {"name": "C1_UTIL_BG_Plate", "dur": 10, "cues": [
   {"t": 0, "type": "drone", "dur": 10, "f": 55, "fade": 2, "db": 0}]},
]
json.dump({"clips": clips}, open("cues_clip1.json", "w"), ensure_ascii=False, indent=1)
print(len(clips), "clips; S2 year ticks at", [c["t"] for c in year_ticks])
