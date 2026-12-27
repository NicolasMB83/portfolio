"""Deck Text Randomizer's icon, constructed: three arrows on one circle, a third of a turn apart, around the letter.
Rewrites the arrows, the letter box and the turning point in parts/dtr-icon.json (the outlines of the tile and the letters stay)."""
import json, math, pathlib
P = pathlib.Path(__file__).resolve().parent / 'parts' / 'dtr-icon.json'
CX, CY, R = 511.5, 501.5, 300        # the centre of the tile, and the one radius
SEEN = 98                            # degrees each arrow covers, round ends included
HEAD = 45                            # half the opening of the head
A_H, A_UP = 290, 14                  # height of the letter; a triangle looks low when it is centred by its box
at = lambda a, r=R: (CX + r * math.cos(math.radians(a)), CY + r * math.sin(math.radians(a)))


def arrow(start, w, leg):
    cap = math.degrees(w / 2 / R)
    a0, a1 = start + cap, start + SEEN - cap
    (x0, y0), (x1, y1) = at(a0), at(a1)
    # the shaft curves under the head, so the head points along the chord of its own length, not along the tangent at the tip
    aim = a1 + 90 - math.degrees(leg * math.cos(math.radians(HEAD)) / R) / 2
    legs = [(x1 - leg * math.cos(math.radians(aim + s * HEAD)), y1 - leg * math.sin(math.radians(aim + s * HEAD))) for s in (1, -1)]
    return dict(arc=f'M{x0:.2f} {y0:.2f}A{R} {R} 0 0 1 {x1:.2f} {y1:.2f}', w=w, hw=w,
                head=f'M{legs[0][0]:.2f} {legs[0][1]:.2f}L{x1:.2f} {y1:.2f}L{legs[1][0]:.2f} {legs[1][1]:.2f}')


d = json.loads(P.read_text())
d['y'], d['w'], d['hub'] = arrow(180, 46, 82), [arrow(300, 28, 66), arrow(60, 28, 66)], [CX, CY]
a_w = A_H * 325.67 / 313.38          # the letter keeps its own proportions
d['Abox'] = [CX - a_w / 2, CY - A_H / 2 - A_UP, CX + a_w / 2, CY + A_H / 2 - A_UP]
P.write_text(json.dumps(d))
