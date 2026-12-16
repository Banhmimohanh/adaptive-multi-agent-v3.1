# Contributing to Adaptive Multi-Agent

## Ways to Contribute

- Report bugs or request features via issues
- Submit pull requests with fixes or new functionality
- Improve documentation
- Add test cases
- Help triage issues and verify reports

## Issue Reporting

### Bug Reports

Use the bug report template to describe the issue, reproduction steps, and expected behavior. Include:
- OpenCode version and skill release
- Steps to reproduce the behavior
- Expected vs. actual results
- Relevant module(s) affected
- Configuration (OS, model, provider)

### Feature Requests

Use the feature request template to describe the suggested enhancement and its use case. Align with the project roadmap (see ROADMAP.md).

### Other Templates

- **Documentation**: Suggest docs improvements or additions
- **Provider**: Propose new model/provider integration
- **Benchmark**: Propose performance measurement improvements
- **Integration**: Suggest new system or platform integrations
- **Installation**: Report installation issues or request setup guides

## Pull Request Process

1. Fork the repository and create a branch from `main`
2. Make your changes in a descriptive branch
3. Ensure all checks pass (validation, tests, lint)
4. Submit a pull request using the template, netting scope, acceptance criteria, and verified files
5. Address review feedback
6. Maintainers will review and merge

## Development Setup

- Python 3.12+ required
- Install the skill using `python scripts/install_skill.py`
- Validate package: `python scripts/validate_package.py`
- Run tests: `python -m unittest discover -s tests`
- Follow existing formatting conventions in `docs/` and `.github/`

## Documentation

- Update relevant docs in `docs/` directory
- Follow existing formatting conventions
- Ensure relative links are correct
- Add new issue templates to `.github/ISSUE_TEMPLATE/` as needed

## Code of Conduct

- Follow the [Code of Conduct](CODE_OF_CONDUCT.md)
- Be respectful and constructive in all interactions
- Do not share credentials, private keys, or secrets

## Community candidate checks and licensing

The canonical skill path is `adaptive-multi-agent/`. Preserve all 35 modules and
existing policy fields; changes to the compatibility fixture require explicit
review against the original baseline. Do not regenerate it to hide regressions.
Keep runtime state and generated `dist/` output out of Git.

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate_policy.py --schema
python scripts/check_repository.py
python scripts/validate_package.py
python -m unittest discover -s tests
node --test plugin/score.test.mjs
python scripts/build_release.py
python examples/community_demo.py
```

No project license has been adopted. Review the unadopted
[MIT proposal](docs/license-proposal.md) with the owner before relying on
redistribution/contribution licensing. Do not add third-party code without
recording its provenance and applicable license.
