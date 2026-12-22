# project-files: full copy of the team's shared cloud folder

Snapshot taken 22 Dec 2026 of every file in the Claude project's shared folder (`/mnt/project-files/`), so nothing lives only in the cloud.

- Same folder names as the cloud folder. Newer work is in dated folders (`*-2026-12-DD`).
- Left out on purpose: personal uploads and lab photos (kept in Sd's own Drive only), temporary transfer folders, Python caches, and four bundles whose contents are already in this repo (`knowledge-base-2026-12-09.zip` = `knowledge-base/`, the three sim tarballs = `software/`).
- The organised, curated copies of the same work are in the top-level `cad/`, `docs/`, `planning/`, `software/`, `vehicle-kb/` and `knowledge-base/` folders. When both exist, the curated folder is the one to edit; this folder is the raw archive.
- Big binaries (STL, STEP, DWG, PDF, PNG, zip...) are stored with Git LFS. Run `git lfs install` once before cloning.
