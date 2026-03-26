import subprocess, sys, os
SCRIPT = os.path.join(os.path.dirname(__file__), "perplexity_it_sysadmin.py")
def run(cmd):
    r = subprocess.run([sys.executable, SCRIPT, cmd], capture_output=True, text=True, timeout=10)
    return r.stdout, r.returncode
def test_identity():
    out, rc = run("identity")
    assert rc == 0 and "IDENTITY AUDIT" in out
def test_devices():
    out, rc = run("devices")
    assert rc == 0 and "DEVICE FLEET" in out
def test_saas():
    out, rc = run("saas")
    assert rc == 0 and "SAAS PROVISIONING" in out
def test_security():
    out, rc = run("security")
    assert rc == 0 and "SECURITY POSTURE" in out
def test_summary():
    out, rc = run("summary")
    assert rc == 0 and "DAILY SUMMARY" in out
