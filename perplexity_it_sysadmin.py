"""IT Systems Administration Toolkit — CLI POC for Perplexity IT ops."""
import argparse, csv, os
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

def load_csv(name):
    with open(os.path.join(DATA_DIR, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def cmd_identity(args):
    rows = load_csv("identity.csv")
    print("\n=== OKTA IDENTITY AUDIT ===")
    for r in rows:
        tag = "[OK]" if r["mfa_enabled"] == "yes" else "[!!]"
        print(f"  {tag} {r['user']:25s} | Role: {r['role']:15s} | MFA: {r['mfa_enabled']:3s} | Last login: {r['last_login']}")
    no_mfa = [r for r in rows if r["mfa_enabled"] != "yes"]
    print(f"\n  Total users: {len(rows)} | MFA missing: {len(no_mfa)}")

def cmd_devices(args):
    rows = load_csv("devices.csv")
    print("\n=== DEVICE FLEET COMPLIANCE ===")
    for r in rows:
        tag = "[OK]" if r["compliant"] == "yes" else "[!!]"
        print(f"  {tag} {r['device']:20s} | OS: {r['os']:12s} | Encrypted: {r['encrypted']:3s} | MDM: {r['mdm_enrolled']:3s} | User: {r['assigned_to']}")
    non_compliant = [r for r in rows if r["compliant"] != "yes"]
    print(f"\n  Total devices: {len(rows)} | Non-compliant: {len(non_compliant)}")

def cmd_saas(args):
    rows = load_csv("saas.csv")
    print("\n=== SAAS PROVISIONING TRACKER ===")
    for r in rows:
        usage = int(r["active_users"]) / int(r["total_licences"]) * 100 if int(r["total_licences"]) > 0 else 0
        tag = "[!!]" if usage > 90 else "[OK]"
        print(f"  {tag} {r['app']:20s} | Licences: {r['active_users']:>3s}/{r['total_licences']:>3s} ({usage:.0f}%) | SSO: {r['sso_enabled']}")

def cmd_security(args):
    rows = load_csv("security.csv")
    print("\n=== SECURITY POSTURE MONITOR ===")
    for r in rows:
        tag = "[OK]" if r["status"] == "pass" else "[!!]"
        print(f"  {tag} {r['check']:35s} | Status: {r['status']:4s} | Last scan: {r['last_scan']}")
    fails = [r for r in rows if r["status"] != "pass"]
    print(f"\n  Total checks: {len(rows)} | Failing: {len(fails)}")

def cmd_summary(args):
    print(f"\n{'='*60}")
    print(f"  IT SYSTEMS ADMIN — DAILY SUMMARY")
    print(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"{'='*60}")
    cmd_identity(args)
    cmd_devices(args)
    cmd_saas(args)
    cmd_security(args)
    print(f"\n{'='*60}\n")

def main():
    parser = argparse.ArgumentParser(description="IT Systems Administration Toolkit")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("identity", help="Okta identity audit")
    sub.add_parser("devices", help="Device fleet compliance")
    sub.add_parser("saas", help="SaaS provisioning tracker")
    sub.add_parser("security", help="Security posture monitor")
    sub.add_parser("summary", help="Full daily summary")
    args = parser.parse_args()
    cmds = {"identity": cmd_identity, "devices": cmd_devices, "saas": cmd_saas, "security": cmd_security, "summary": cmd_summary}
    if args.command in cmds:
        cmds[args.command](args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
