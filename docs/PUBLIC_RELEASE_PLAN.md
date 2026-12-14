# Public release plan

1. Create a new public repository named:
   european-minor-crops-plant-protection-intelligence
2. Push code/documentation/derived summary tables only; do not blindly publish all raw snapshots.
3. Keep DATA_LICENSES.md visible at repository root.
4. Run scripts/run_analysis.ps1 from frozen authorised source snapshots and archive the successful log.
5. Tag v0.1.0 after repository QA.
6. Build a release archive and SHA-256 manifest.
7. Deposit the release archive to Zenodo only after repository release is stable.
8. Insert the actual Zenodo DOI into CITATION.cff, README and manuscript only after Zenodo returns it.
9. Never use a placeholder/fabricated DOI.
