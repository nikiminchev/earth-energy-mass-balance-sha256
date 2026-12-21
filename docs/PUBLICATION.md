# Publication checklist

Repository: [nikiminchev/earth-energy-mass-balance-sha256](https://github.com/nikiminchev/earth-energy-mass-balance-sha256).
Suggested description: Research into how energy sources, storage, radiation and matter exchange affect Earth's mass–energy balance.

Publication and continuing review checklist:
- [x] Owner authorized public release and delegated license selection. MIT selected; the copyright notice follows the GitHub-generated license.
- [x] Owner authorized publication of the prepared research proposal. Continue reviewing future materials before releasing them.
- [ ] Review by climate/energy and relativity/geodesy specialists; document limitations and dissent.
- [x] Local SHA-256 and tests validated. Repeat after any edits.
- [x] Public repository and [Discussions](https://github.com/nikiminchev/earth-energy-mass-balance-sha256/discussions) enabled; issue template included.
- [ ] After upload, verify workflow conclusion for the exact commit and push event.
- [ ] Preserve this ZIP's original SHA-256 separately if publishing.

For a new empty repository (replace URL with your actual repository):

```bash
python3 scripts/integrity.py verify
python3 -m unittest discover -s tests -v
git init --object-format=sha256 -b main
git add .
git commit -m "Initial research proposal v0.1.0"
git remote add origin https://github.com/YOUR-ACCOUNT/earth-energy-mass-balance-sha256.git
git push -u origin main
```

After intentional edits, review the diff before regenerating the manifest with `python3 scripts/integrity.py write`, and then re-verify. A manifest and code can be changed together by an attacker: use trusted release hashes, signed tags and protected branches as appropriate. Do not imply CI has run remotely until the actual run is inspected.
