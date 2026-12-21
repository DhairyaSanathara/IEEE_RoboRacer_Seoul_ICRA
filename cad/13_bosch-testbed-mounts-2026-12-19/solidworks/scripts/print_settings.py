"""Print settings for the SolidWorks STLs, from the cloud file with the corrected notes.  python print_settings.py REPO_CAD13_DIR"""
import sys, os, glob
C = sys.argv[1]; O = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'PRINT_NOW', 'PRINT_SETTINGS.md')
s = open(glob.glob(C + '/PRINT_NOW*/PRINT_SETTINGS.md')[0], encoding='utf-8').read()
import re
s = re.sub(r'(?m)^> \*\*HOLD.*\n(?:>.*\n)*\n?', '', s)  # that warning is about the old cloud files
def r(a, b):
    global s; assert s.count(a) >= 1, a; s = s.replace(a, b)
r('# PRINT SETTINGS: RR27-TB Bosch test-bed mounts (19 Dec 2026)', '# PRINT SETTINGS: RR27-TB Bosch test-bed mounts, exported from SolidWorks (19 Dec 2026)')
r('**Rev 2 (19 Dec):** TB-04 and TB-05 fixed (board posts now tied to the frame). Old copies of those two files must not be printed.',
  '**Print these files, not older copies.** TB-01, TB-03, TB-05, TB-07, TB-09, TB-11, TB-12 and all TB-14 wedges differ from the cloud rev 2 files on purpose. **TB-11, TB-12 and TB-14 only fit each other: never mix old and new ones.**\n\n'
  '- TB-01: 1 mm deeper reliefs at the rear edge, so the rear saddle nuts have room.\n'
  '- TB-03: the board posts sit 2.5 mm further back and the Jetson ports face right. Otherwise the Jetson touches the rear saddle or the power board.\n'
  '- TB-05: the board posts are 10.5 mm high, not 4, because the Nucleo pins stick out 8.4 mm below the board. The posts take M2.5 inserts and screws, because an M3 head hits the pin header.\n'
  '- TB-07, TB-09, TB-11: the clamp nut pockets were closed inside the wall, so no nut could go in. They now open into the 20 mm bore. Drop the nuts in before the post.\n'
  '- TB-07, TB-09: two gussets blocked the lower clamp screws. They moved to the corner of the wall.\n'
  '- TB-07: the two outer screw holes had nothing under them once the old body posts are off. They now sit over the two 2.9 mm holes in the bumper holder.\n'
  '- **If you have already printed the kit (19 Dec), print only TB-15, TB-16 and TB-17.** TB-15 holds the URM37 on the nose TB-07 you have, TB-08 is not used. TB-16 and TB-17 carry the Jetson UPS and the Jetson on the tray TB-03 you have. Print them in PETG, 4 walls, no supports: TB-15 with the foot on the bed at 100 %, TB-16 and TB-17 with the flat side on the bed at 40 %.\n'
  '- TB-11, TB-12, TB-14: the camera shelf blocked the two lower screws. The screws are now 21 mm apart, with channels in the shelf for the screwdriver. The holes in TB-12 are short slots for the 10 to 20 degree wedges, and its back plate is 5 mm taller.\n'
  '- TB-01, TB-03, TB-04, TB-05, TB-09: the engraved names run along the car, with FRONT > pointing forward where there is room.')
r('Uses the two BFMC 20 mm standoffs', 'Uses the two BFMC 20 mm standoffs'); r('the nose uses their 2 holes.', 'the nose covers that area. Put the M3 nuts in the clamp pockets from inside the bore.')
r('Saddle sits on the tower top, cheeks either side of it.', 'Saddle sits on the tower top, cheeks either side of it. Nuts go in from inside the bore.')
r('2 needed: front and rear.', '2 needed: front and rear. Nuts go in from inside the bore.')
r('Hardware per part is in `../README.md` section 8 and in `parts.json`.', 'Hardware: see `CHECKS.md`, section "Screws, nuts and inserts". It replaces the list in the cloud README, because some screw lengths there do not fit.')
r('The 4 carriage screws sit above and below the camera, so the pitch can be changed with the camera on.', 'Bolt it to the carriage before the camera goes on: the lower screws sit behind the camera. To change the pitch, take the camera off (3 screws).')
r('Sits on the deck strip beside the Jetson, left side (grid nodes x -70 and -50, y +50). Print 2: the second fits the right strip at the same nodes if the Jetson ports face left.', 'Sits on the deck strip beside the Jetson, left side (grid nodes x -70 and -50, y +50). The second is a spare: on the right side it would stand in front of the Jetson ports.')
r('Plate on the bed, bosses up.', 'Plate on the bed, bosses up. M2.5 inserts in the 3 board posts.')
r('so the Jetson comes off without tools.', 'so the Jetson comes off without tools. Ports face right.')
s = re.sub(r'(?m)^\| `RR27-TB-08_.*\n', '', s)
if 'RR27-TB-15_URM37' not in s:
    i = s.index('| `RR27-TB-J1'); s = s[:i] + """| `RR27-TB-15_URM37-holder_PETG_x1.stl` | 1 | 100% | 4 | no | short, 7 cm3 | NEW. Print as it comes. The 4 small pegs go through the holes of the URM37. |
| `RR27-TB-16_UPS-frame_PETG_x1.stl` | 1 | 100% | 4 | no | short, 19 cm3 | NEW. Frame on the bed, posts up. 4 M3 inserts in the post tops. |
| `RR27-TB-17_Jetson-frame-above-the-UPS_PETG_x1.stl` | 1 | 100% | 4 | no | short, 16 cm3 | NEW. Print as it comes. 4 M2.5 inserts in the bosses. |
""" + s[i:]
open(O, 'w', encoding='utf-8').write(s); print('ok', O)
