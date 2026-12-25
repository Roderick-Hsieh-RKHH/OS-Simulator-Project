from pathlib import Path
import os, subprocess, sys

root = Path(__file__).resolve().parents[1]
tests = sorted((root / 'tests').glob('*-test.js')) + [root / 'tests' / 'test.js']
tests.append(root / 'tests' / 'v11-static-test.py')
env = dict(os.environ, PYTHONUTF8='1')
results = []
failed = []
for path in tests:
    cmd = [sys.executable if path.suffix == '.py' else 'node', str(path)]
    completed = subprocess.run(cmd, cwd=root, env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    results.append(f'=== {path.name} (exit {completed.returncode}) ===\n{completed.stdout}{completed.stderr}')
    if completed.returncode:
        failed.append(path.name)
    print(f'{path.name}: {"PASS" if completed.returncode == 0 else "FAIL"}', flush=True)
results.append(f'\nExecuted {len(tests)} suites; failures: {len(failed)}\n')
(root / 'tests' / 'v11-lecture-fixes-results.txt').write_text('\n'.join(results), encoding='utf-8')
print(results[-1], end='')
sys.exit(bool(failed))
