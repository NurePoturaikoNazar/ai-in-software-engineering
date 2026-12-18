"""Відтворює вимірювання ЛР3: метрики T0/T1, матрицю мутацій, виправлення, Bandit.

Запуск із теки lab3: python experiments/run_lr3.py
R0 — app/ (той самий код, що в lab02-implemented), T1 — файли з reports/lr3/t1-freeze.txt,
T0 — вони ж без test_lr3_*.py.
Усе виконується в тимчасових копіях; результати — в reports/lr3/.
"""

import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "reports/lr3"
RUNS = OUT / "runs"
FREEZE = OUT / "t1-freeze.txt"
R0_SHA256 = "03d5b30e1b6c1d0ad15ead52974ccf63ab69f797ccc82831f69e08c3dea4fac3"


def sh(cwd, *args):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True)


def py(cwd, *args):
    return sh(cwd, sys.executable, *args)


def digest(folder):
    """Хеш набору .py-файлів: ім’я та вміст кожного за алфавітом."""
    total = hashlib.sha256()
    for path in sorted(folder.glob("[!.]*.py")):  # без службових «._*.py» macOS
        total.update(path.name.encode() + b"\0" + path.read_bytes() + b"\0")
    return total.hexdigest()


def copy(base, name, tests, patches=()):
    """Копія R0 з набором T0 або T1; хеші гарантують, що вихідні файли не змінилися."""
    target = base / name
    skip = shutil.ignore_patterns("__pycache__", "._*")
    shutil.copytree(ROOT / "app", target / "app", ignore=skip)
    assert digest(target / "app") == R0_SHA256, "app/ відрізняється від R0"
    shutil.copy(ROOT / "pytest.ini", target)
    (target / "tests").mkdir()
    for line in FREEZE.read_text().splitlines()[1:]:
        sha, file = line.split()
        content = (ROOT / file).read_bytes()
        assert hashlib.sha256(content).hexdigest() == sha, f"{file} змінено після заморожування"
        if tests == "T1" or "test_lr3" not in file:
            (target / file).write_bytes(content)
    for patch in patches:
        patch_file = str(ROOT / "experiments" / patch)
        done = sh(target, "git", "-c", "core.autocrlf=false", "apply", patch_file)
        assert done.returncode == 0, done.stderr
    return target


def pytest(cwd, log, *args):
    started = time.monotonic()
    done = py(cwd, "-m", "pytest", "-q", "-W", "ignore", "--tb=short", *args)
    seconds = time.monotonic() - started
    assert done.returncode in (0, 1), done.stdout + done.stderr  # 2+ — збій запуску, не мутація
    (RUNS / log).write_text(done.stdout.replace(str(cwd), ".").replace(str(ROOT), "."))
    passed = re.search(r"(\d+) passed", done.stdout)
    failed = re.findall(r"^FAILED (.+?)(?: - .*)?$", done.stdout, re.M)
    return int(passed[1]) if passed else 0, failed, round(seconds, 2)


def baseline(base):
    """Послідовно, щоб час T0 і T1 вимірювався за однакових умов."""
    result = {}
    for tests in ("T0", "T1"):
        cwd = copy(base, f"r0-{tests}", tests)
        runs = [pytest(cwd, f"r0-{tests.lower()}.log") for _ in range(3)]
        report = OUT / f"coverage-{tests.lower()}.json"
        pytest(cwd, f"r0-{tests.lower()}-cov.log", "--cov=app", "--cov-branch",
               "--cov-report=term-missing", f"--cov-report=json:{report}")
        totals = json.loads(report.read_text())["totals"]
        assert all(not failed for _, failed, _ in runs), runs
        result[tests] = {
            "app_sha256": digest(cwd / "app"),
            "tests_sha256": digest(cwd / "tests"),
            "passed": runs[0][0],
            "lines": f"{totals['covered_lines']}/{totals['num_statements']}",
            "branches": f"{totals['covered_branches']}/{totals['num_branches']}",
            "seconds": sorted(r[2] for r in runs),
        }
    return result


def mutant_run(base, mutant, tests):
    cwd = copy(base, f"{mutant}-{tests}", tests, [f"mutants/{mutant}.patch"])
    runs = [pytest(cwd, f"{mutant}-{tests.lower()}.log") for _ in range(2)]
    assert runs[0][:2] == runs[1][:2], "повторний прогін дав інший результат"
    passed, failed, _ = runs[0]
    return [mutant, tests, digest(cwd / "app")[:12], digest(cwd / "tests")[:12],
            "так" if failed else "ні", passed, len(failed), "; ".join(failed)]


def fix_run(base, mutant):
    """fail → fix → pass: ті самі тести T1 на мутанті та на виправленій копії."""
    patches = [f"mutants/{mutant}.patch", f"fixes/{mutant}-fix.patch"]
    cwd = copy(base, f"{mutant}-fixed", "T1", patches)
    runs = [pytest(cwd, f"{mutant}-fixed-t1.log")[:2] for _ in range(2)]
    control = py(cwd, str(ROOT / "experiments/control_lr3.py")).stdout
    return {"passed": runs[0][0], "failed": runs[0][1], "repeat_same": runs[0] == runs[1],
            "app_sha256": digest(cwd / "app"), "equals_r0": digest(cwd / "app") == R0_SHA256,
            "control": control.splitlines()}


def bandit(base, name, patches):
    cwd = copy(base, f"bandit-{name}", "T0", patches)
    report = OUT / f"bandit-{name}.json"
    py(cwd, "-m", "bandit", "-q", "-r", "app", "-f", "json", "-o", str(report))
    found = json.loads(report.read_text())["results"]
    return name, [f"{i['test_id']} {i['filename']}:{i['line_number']} {i['issue_text']}" for i in found]


def main():
    RUNS.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(6) as pool:
        base = Path(tmp)
        summary = {"python": sys.version.split()[0], "r0": baseline(base)}

        controls = []
        for name in ("r0", "m1", "m2", "m3"):
            patches = [] if name == "r0" else [f"mutants/{name}.patch"]
            cwd = copy(base, f"control-{name}", "T0", patches)
            controls.append(f"== {name}\n" + py(cwd, str(ROOT / "experiments/control_lr3.py")).stdout)
        (OUT / "control.txt").write_text("\n".join(controls))

        pairs = [(m, t) for m in ("m1", "m2", "m3") for t in ("T0", "T1")]
        rows = list(pool.map(lambda pair: mutant_run(base, *pair), pairs))
        with open(OUT / "matrix.csv", "w", newline="") as file:
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(["mutant", "tests", "app_sha", "tests_sha", "detected", "passed",
                             "failed", "failed_tests"])
            writer.writerows(rows)
        summary["mutation_score"] = {
            t: f"{sum(r[4] == 'так' for r in rows if r[1] == t)}/3" for t in ("T0", "T1")
        }

        scans = [("r0", []), ("m3", ["mutants/m3.patch"])]
        fixed = [m for m in ("m1", "m3") if (ROOT / f"experiments/fixes/{m}-fix.patch").exists()]
        if "m3" in fixed:
            scans.append(("m3-fixed", ["mutants/m3.patch", "fixes/m3-fix.patch"]))
        summary["fixes"] = dict(zip(fixed, pool.map(lambda m: fix_run(base, m), fixed), strict=True))
        summary["bandit"] = dict(pool.map(lambda scan: bandit(base, *scan), scans))
    text = json.dumps(summary, ensure_ascii=False, indent=2)
    (OUT / "summary.json").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    if not sys.flags.utf8_mode:  # Windows: інакше кирилиця у звітах спричиняє UnicodeEncodeError
        os.environ["PYTHONUTF8"] = "1"
        sys.exit(subprocess.call([sys.executable, __file__]))
    main()
