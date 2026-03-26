# IT Systems Administration Toolkit

Python CLI for IT sysadmin operations: Okta identity audit, device fleet compliance, SaaS provisioning tracking, and security posture monitoring.

## Usage
```bash
python perplexity_it_sysadmin.py identity   # Okta identity audit
python perplexity_it_sysadmin.py devices    # Device fleet compliance
python perplexity_it_sysadmin.py saas       # SaaS licence tracker
python perplexity_it_sysadmin.py security   # Security posture
python perplexity_it_sysadmin.py summary    # Full daily report
```

## Testing
```bash
pip install pytest && pytest test_perplexity_it_sysadmin.py -v
```
