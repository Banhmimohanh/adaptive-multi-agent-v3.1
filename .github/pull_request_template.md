## What changed?

Describe the changes you've made. Be specific about what problem this solves or what feature this adds.

## Verification

- [ ] I ran the relevant checks or explained why a check could not run.
- [ ] I updated docs for behavior changes.
- [ ] I updated CONTRIBUTING.md if contribution guidelines changed.
- [ ] If I changed the installable skill, I rebuilt and validated the ZIP.
- [ ] I ran `python scripts/validate_package.py` and resolved any issues.
- [ ] I ran `python -m unittest discover -s tests` and all tests pass.
- [ ] I verified the ZIP package matches the source `adaptive-multi-agent/` directory.
- [ ] I checked that line endings are consistent (normalized to \n for Markdown and JSON).

## Related issue

Link to any related issue using `Fixes #<issue-number>` or `Related to #<issue-number>`.

## Known limits or follow-up work

Describe any known limitations, trade-offs, or follow-up work that should be addressed.

## PR Checklist

- [ ] The change is focused and addresses a single issue or purpose.
- [ ] I have followed the contribution guidelines in CONTRIBUTING.md.
- [ ] I have updated relevant documentation in `docs/`.
- [ ] I have added or updated issue templates in `.github/ISSUE_TEMPLATE/` if needed.
- [ ] I have updated CODEOWNERS if ownership changed.
- [ ] My code follows the existing style and conventions in the repository.
- [ ] I have added appropriate comments for complex logic.
- [ ] I have verified there are no unintended side effects on existing functionality.
- [ ] I have run the validation script: `python scripts/validate_package.py` - results OK.
- [ ] I have run the test suite: `python -m unittest discover -s tests` - all passing.
- [ ] I have checked that the adaptive-multi-agent/ code path remains canonical.
- [ ] I have not introduced any new secrets, credentials, or sensitive data.
- [ ] The change is compatible with the current roadmap version (see ROADMAP.md).
- [ ] I have reviewed the SECURITY.md guidelines and omitted any sensitive data.