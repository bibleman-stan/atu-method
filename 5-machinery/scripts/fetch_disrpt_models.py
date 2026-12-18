"""Fetch, or verify, the DISRPT 2025 trained models and system code, pinned.

Stan, 2026-12-18: download them unless there is evidence they are not what we
believe ("the burden of proof is to show that false"). Notes and provenance:
2-evidence/external-disrpt.md. They live in ../biblical-corpora/models/ and are
never committed: no segmenter states a license, so they are for internal
evaluation only.

Loading safety (nothing here loads a model):
- poyum__test_discut is custom_code: read pipeline.py / utils.py at the pinned
  revision before any trust_remote_code load.
- JuNymphea__Georgetown-qwen3-4B-pruned... ships pytorch_model.bin, a pickle: load
  only with torch.load(weights_only=True), or convert to safetensors first.
- Everything else is safetensors.

Usage:  py -3 5-machinery/scripts/fetch_disrpt_models.py            # fetch what is missing, then verify sizes
        py -3 5-machinery/scripts/fetch_disrpt_models.py --verify   # verify sizes only
        py -3 5-machinery/scripts/fetch_disrpt_models.py --hash     # verify sizes and sha256 (slow: 34 GB)
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2].parent / "biblical-corpora" / "models"

HF = {   # repo id -> revision (2026-12-18)
    "poyum/test_discut": "dfe6c00d8f7322bc1deb2e58ffe21bfc63f1094f",                  # DiscUT segmenter (MELODI)
    "poyum/discut_connective": "03ad69b5e11f402fe7ef5dfe951d7cccb6747edb",            # README only, CC BY-NC 4.0
    "multilingual-discourse-hub/xlm-roberta-large-discret25": "729d9ff8139e9edcd78538195d70b76e9097e666",  # no weights upstream
    "JuNymphea/Georgetown-qwen3-4B-finetuned-for-disrpt2025": "2466ba1504418b114483438a78e2edbd1e78e0d2",  # relations, Apache-2.0
    "JuNymphea/Georgetown-qwen3-4B-pruned-for-disrpt2025": "8998abaac6fa4e450b16816ff5384a6fd14f49c1",     # relations, Apache-2.0
}
GIT = {   # folder -> (url, branch or None, commit)
    "melodi__discut_disrpt25": ("https://gitlab.irit.fr/melodi/andiamo/discoursesegmentation/discut_disrpt25.git",
                                "pipeline", "fcbd876c43bfa51a0b436fc1eea1ba88d74d0d6b"),
    "mortezaezzabady__discut": ("https://github.com/mortezaezzabady/discut.git", None,
                                "7123c4b1034de2dfff0a389d13e7fefaaf6356c5"),   # DISRPT 2021 DiscUT code
}
DRIVE = ("aukbc__secorel", "https://drive.google.com/drive/folders/1g3Rcve50OvlEWuqDzr8twiFipP8YLGhC")  # SeCoRel (AU-KBC)

FILES = {   # path under ROOT -> (bytes, sha256), measured 2026-12-18
    "aukbc__secorel/DISRPT2025-AUKBC-Submission/Update-SubmitAug132025.zip": (111851731, "2f93b68474fcfcfe8472b92325d9f5d249134371e9199c14f0704de486c8689f"),
    "aukbc__secorel/DISRPT2025-AUKBC-Submission/connectiveIdentification-Task2.zip": (849651052, "ddeb01b9c495be13e568445ac9638de1fbc00f6eda07d9b0831f85bf4dd5942d"),
    "aukbc__secorel/DISRPT2025-AUKBC-Submission/discRelationIdentification-Task3.zip": (1000646080, "74f9bed666e9e5e9574fef2ad72ab4f9153521924a4aec98636c9f39ed237e08"),
    "aukbc__secorel/DISRPT2025-AUKBC-Submission/segmentIdentification-Task1.zip": (873235037, "e66e70b3ecac58a2838141c9750fe3296570f53b1eda25c56bd5e29c094fc1a7"),
    "aukbc__secorel/DISRPT2025-AUKBC-Submission/segmentIdentification-Task1/our-model/segIdent-aukbc-model/model.safetensors": (1109842416, "e31198a1470dd51a32461a33ce2d87efb4cac76bac4f1001522ffe04dcc4c49f"),
    "aukbc__secorel/DISRPT2025-AUKBC-Submission/connectiveIdentification-Task2/our-model/connIdent-aukbc-model/model.safetensors": (1109845500, "0f503b5dadbea823f3801f424d925234d3ffd09b6ff157fffe6263c4748ae025"),
    "aukbc__secorel/DISRPT2025-AUKBC-Submission/discRelationIdentification-Task3/our-model/xlmr_dri_model_final/model.safetensors": (1112254224, "cd7377bb74a03f6e2a139a3b9dcdf4b19d8112b8ce38fe58aeca2e70a9069269"),
    "poyum__test_discut/model.safetensors": (2235420048, "87cf8e1e5d4a7e4ed1f5d1833753267f808185322609e6d31c4ab88b948c05ae"),
    "JuNymphea__Georgetown-qwen3-4B-finetuned-for-disrpt2025/model-00001-of-00002.safetensors": (4967215360, "8d5ff0c4dd17059708b44107afb314844771cec1b720d02001bb9a1c375add9d"),
    "JuNymphea__Georgetown-qwen3-4B-finetuned-for-disrpt2025/model-00002-of-00002.safetensors": (2875903728, "500c444fce484696b34b050fa5c04c566061fceef1e2e3a68f6a60e8b43c25a3"),
    "JuNymphea__Georgetown-qwen3-4B-pruned-for-disrpt2025/pytorch_model.bin": (15686311222, "8a8a255196afddb0c953bdf40653df8058efdb0ea014610f53a16fe356e95be0"),
}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def check(files: dict, full: bool) -> list:
    bad = []
    for rel, (size, digest) in files.items():
        p = ROOT / rel
        if not p.exists():
            bad.append((rel, "missing"))
        elif p.stat().st_size != size:
            bad.append((rel, f"size {p.stat().st_size} != {size}"))
        elif full and sha256(p) != digest:
            bad.append((rel, "sha256 differs"))
    return bad


def calibrate() -> None:
    """Must-find: a wrong expected size is reported. Must-not: a true entry passes."""
    rel = "poyum__test_discut/model.safetensors"
    size, digest = FILES[rel]
    assert check({rel: (size + 1, digest)}, False), "must-find: a size mismatch"
    assert not check({rel: (size, digest)}, False), "must-not: the true size"


def fetch() -> None:
    from huggingface_hub import snapshot_download
    for rid, rev in HF.items():
        dest = ROOT / rid.replace("/", "__")
        if not dest.exists():
            snapshot_download(repo_id=rid, revision=rev, local_dir=str(dest))
    for folder, (url, branch, commit) in GIT.items():
        dest = ROOT / folder
        if not dest.exists():
            cmd = ["git", "clone", "-q"] + (["-b", branch, "--single-branch"] if branch else []) + [url, str(dest)]
            subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL)
            subprocess.run(["git", "-C", str(dest), "checkout", "-q", commit], check=True, stdin=subprocess.DEVNULL)
    dest = ROOT / DRIVE[0]
    if not dest.exists():
        dest.mkdir(parents=True)
        subprocess.run([sys.executable, "-m", "gdown", "--folder", DRIVE[1]], cwd=dest, check=True, stdin=subprocess.DEVNULL)
        print("SeCoRel archives fetched: unzip them in place (paths checked to stay inside the folder) before verifying")


def main() -> int:
    if "--verify" not in sys.argv and "--hash" not in sys.argv:
        fetch()
    if (ROOT / "poyum__test_discut/model.safetensors").exists():
        calibrate()
    bad = check(FILES, "--hash" in sys.argv)
    for folder, (_, _, commit) in GIT.items():
        head = subprocess.run(["git", "-C", str(ROOT / folder), "rev-parse", "HEAD"], capture_output=True, text=True,
                              stdin=subprocess.DEVNULL).stdout.strip()
        if head != commit:
            bad.append((folder, f"HEAD {head[:12]} != pin {commit[:12]}"))
    print(f"models at {ROOT}: {len(FILES)} pinned files, {len(GIT)} code repos, {'sha256' if '--hash' in sys.argv else 'sizes'} checked")
    for rel, why in bad:
        print(f"  BAD {rel}: {why}")
    print("ok" if not bad else "MISMATCH")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
