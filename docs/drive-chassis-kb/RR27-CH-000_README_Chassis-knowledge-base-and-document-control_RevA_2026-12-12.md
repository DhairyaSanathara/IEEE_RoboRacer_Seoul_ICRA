# RR27-CH-000 README: Chassis knowledge base and document control

| Field | Value |
|---|---|
| Document | RR27-CH-000 |
| Rev | A |
| Date | 2026-12-12 |
| Owner | Chassis team (Sd) |
| Applies to | Every file in this Drive folder (car_2) |

## 1. Start here

- **Building the car now?** Go to package **300** (acrylic prototype). The file to laser cut is RR27-CH-300-02; the build guide is RR27-CH-300-01.
- **Designing a new part?** Use the 3D master in package **310** (final car rev D).
- **Buying parts?** Go to **04_SOURCING**.
- **Checking the rules?** Go to **01_REQUIREMENTS**, start with RR27-CH-010-04.
- **Looking for every file?** Open the Master Document Register **RR27-CH-001** in this folder. It lists every document, its revision, status and folder.

## 2. Folder map

| Folder | What goes in it | Link |
|---|---|---|
| 00_ADMIN | Read me first | https://drive.google.com/drive/folders/1jzbg7J5-jiZ5iU35ZGasPqq3oPps8FWA |
| 01_REQUIREMENTS | Rules and vehicle specs | https://drive.google.com/drive/folders/1REsmNtDaW6mnU6wU2fLsYrLkBbM5_xfa |
| 02_REFERENCE | Existing and bought designs | https://drive.google.com/drive/folders/1QtTj2wVSrvUVeNveWp_ZqKcslK5Zy2yH |
| 03_ACTIVE | RR27 chassis (current design) | https://drive.google.com/drive/folders/1heQgcvttLusgHSly2UdmKhjzFDgpcfAO |
| 04_SOURCING | BOM, spares and buy lists | https://drive.google.com/drive/folders/1vfZS8TzXbnDPZpc8R3A9NYfSvvJlKiMr |
| 05_PLANS | Engineering plans and reports | https://drive.google.com/drive/folders/1-XqQCHYCDGaWMKZFDg9v-6eI8_kc2lFk |
| 09_ARCHIVE | Superseded designs (do not build) | https://drive.google.com/drive/folders/1CFws6zJBRi6QwG4vykrGe4BNFJVIdHBM |

## 3. Packages

A package is one design or one set of documents. Each package has its own folder and a README (doc number -00) that says what it is, its status, its files, where the sources live, and what is still open.

| Package | Title | Status | Link |
|---|---|---|---|
| 010 | Rules and vehicle requirements | REFERENCE | https://drive.google.com/drive/folders/1REsmNtDaW6mnU6wU2fLsYrLkBbM5_xfa |
| 100 | BFMC 2026 car (Odysiix) original CAD | REFERENCE | https://drive.google.com/drive/folders/16uwUNT16e_1jt37TYLtLSEHa-H0XYvrj |
| 110 | Ready-made chassis bases | REFERENCE | https://drive.google.com/drive/folders/1Lzk9ekP6vt79auz1HTAxCtTVkH_77em1 |
| 120 | Traxxas Slash 4x4 VXL detailed model and spares | REFERENCE | https://drive.google.com/drive/folders/160Dp8h5PPrys6iLlmdxHMYAjzSP8Pkcz |
| 300 | Acrylic laser-cut prototype v1 | CURRENT BUILD | https://drive.google.com/drive/folders/1NireOzeLUu-A7q4p4-2a30xCpKo8aqkl |
| 310 | Final car rev D, real maker models | CURRENT 3D MASTER | https://drive.google.com/drive/folders/1R66c9DIGs0Dsyk8ZjydEQLfp3T-XNUh_ |
| 320 | Plate chassis manufacturing pack rev A | IN WORK - do not cut | https://drive.google.com/drive/folders/1w17t_jhEparMddjI5PEg2EJ2M5ZF5ToN |
| 400 | BOM, spares and buy lists | RELEASED | https://drive.google.com/drive/folders/1vfZS8TzXbnDPZpc8R3A9NYfSvvJlKiMr |
| 500 | Engineering plans and reports | RELEASED | https://drive.google.com/drive/folders/1-XqQCHYCDGaWMKZFDg9v-6eI8_kc2lFk |
| 910 | Traxxas printed-parts deck package (Nov 2026) | SUPERSEDED | https://drive.google.com/drive/folders/1wYueA0cZiKEle5eBoc7uFSBLttP1eJ2w |
| 920 | Team car screenshot recreation | SUPERSEDED | https://drive.google.com/drive/folders/15uZ7aI7hguwlax-Fg83-hB8UJXuZRoJj |
| 930 | ICRA 2027 car on BFMC chassis rev A-B | SUPERSEDED | https://drive.google.com/drive/folders/15SJYs9MKQqI46qtXYzMZYQIn6kjB4RhE |
| 940 | Race car v1 and v1.1 on BFMC | SUPERSEDED | https://drive.google.com/drive/folders/18fyH6I2qWViCYLg7TbOBt0Qe_j3OPFFv |
| 950 | RR27 early chassis layouts | SUPERSEDED | https://drive.google.com/drive/folders/1xhXgmAwj5BotC88Q2xNQY771w6Yzvg_C |
| 960 | Full car rev B camera-only | SUPERSEDED | https://drive.google.com/drive/folders/1-xzRJJyBUwjn21uipJEVhrYN7XrYhlTn |
| 970 | Final car rev C race ready | SUPERSEDED | https://drive.google.com/drive/folders/1cuaVGV2DQ7obz4UzRNHx0WhlAqJhehcR |

Package numbers: 0xx admin and requirements, 1xx reference designs, 3xx active RR27 work, 4xx sourcing, 5xx plans, 9xx archive.

## 4. File naming

`RR27-CH-<package>-<NN>_<TYPE>_<Title>_Rev<X>_<YYYY-MM-DD>.<ext>`

Example: `RR27-CH-300-02_MFG_Complete-chassis-laser-cut-3mm-CUT-ONLY_RevB_2026-12-12.dxf`

- **RR27** project (our 2027 car), **CH** chassis discipline.
- **Package** three digits, **NN** two-digit document number inside the package (00 is always the README).
- **Date** is the date of that revision (India time).

| TYPE | Meaning |
|---|---|
| README | Package front page |
| REG | Register / index |
| REQ | Requirement, rule |
| DOC | Description, guide, report |
| PLN | Plan |
| DRW | 2D drawing (PDF, DXF for reading) |
| MFG | Manufacturing file (laser DXF, print STL) |
| CAD | 3D model (STEP, GLB, f3z, zip of these) |
| BOM | Parts list, buy list, spares list |
| IMG | Render, screenshot, photo |
| SRC | Scripts that generate the files |
| DATA | Tables, CSV |
| REF | Maker datasheet or maker model |

## 5. Status codes

| Status | Meaning | What you may do |
|---|---|---|
| CURRENT BUILD | What we are building now | Use, cut, print |
| CURRENT 3D MASTER | Reference 3D model of the car | Design against it |
| IN WORK - do not cut | Numbers not verified | Read only; measure first |
| RELEASED | Approved document | Use |
| REFERENCE | Outside or earlier design | Read only |
| SUPERSEDED | Replaced | Do not build; history only |

The status is in the package folder name and in the register.

## 6. Revisions

- Revisions are letters: A, B, C... A change that alters form, fit or function gets a new letter. Outside files keep **Orig**. Plan documents may use numbers (Rev6).
- **Never overwrite a released file.** Upload the new revision with the next letter, then move the old one to 09_ARCHIVE (or mark it SUPERSEDED in the register if it is kept for reference).
- Every change gets one line in the **Revision log** tab of RR27-CH-001 and an entry in the project log.

## 7. How to add a document

1. Pick the package (or create the next free package number and folder with its status tag).
2. Take the next free NN in that package from the register.
3. Name the file by section 4 and upload it.
4. Add a row to the register (Register tab) and a line to the Revision log.
5. Update the package README file table.
6. Add an entry to the project log (Drive doc "RoboRacer project log" and PROJECT_LOG.md in the GitHub repo).

## 8. Where else things live

- **GitHub repo** DhairyaSanathara/IEEE_RoboRacer_Seoul_ICRA, folder `cad/`: source of truth for scripts and large files. Each README names its repo path.
- **Fusion 360** project "roboraccer": live designs. Drive holds the exported files.
- **Files over about 10 MB** go to the repo; the register's "Not in Drive" tab lists them.

## 9. Known gaps (12 Dec 2026)

- BFMC native CAD exports (package 100, 100-02..07, ~450 MB) are waiting on Sd's PC for a drag-drop into package 100.
- Dimensions in packages 120 and 320 are estimated; measure real Slash parts before any manufacturing release.
