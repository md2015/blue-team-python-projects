from pathlib import Path
import subprocess, sys
ROOT=Path(__file__).resolve().parents[1]
def test_log_analyzer(tmp_path):
    out=tmp_path/"log.csv"
    subprocess.run([sys.executable, str(ROOT/"tools/log_analyzer.py"), str(ROOT/"data/sample_auth.log"), "--output", str(out)], check=True)
    assert out.exists() and "ips" in out.read_text()
