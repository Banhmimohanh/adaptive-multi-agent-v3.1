# Compatibility matrix

| Component | Windows | Linux | macOS | Evidence |
| --- | --- | --- | --- | --- |
| Skill discovery | documented V2 paths | documented V2 paths | documented V2 paths | official V2 skill guide |
| Python installer/runtime | tested locally | CI configured, pending run | CI configured, pending run | Python 3.12.10 local tests |
| PowerShell wrapper | pending direct wrapper test | not applicable | not applicable | shared Python implementation |
| POSIX shell wrapper | not tested | pending | pending | syntax intended for POSIX sh |
| JavaScript scorer | Node 22.14.0 tested | CI configured | CI configured | four test groups including exhaustive ratings |
| Optional OpenCode plugin | host integration unverified | host integration unverified | host integration unverified | scorer execution is separate |

Current host CLI observed: OpenCode v2.4.3. Source guidance follows V2
[skill discovery](https://opencode.ai/docs/skills) and
[plugin documentation](https://opencode.ai/docs/build/plugins).
No universal OpenCode version range or provider support is claimed.

The skill is model/provider neutral and requires host discovery of exact IDs,
tools, variants, prices and quotas. A catalog listing does not establish successful
inference or free account usage. Provider failures are availability outcomes,
not reasoning scores. No model accounts or paid dependencies are required by
the offline package, installer, scorer or local demo.

QUICK, STANDARD, DEEP, SWARM and RECOVERY are advisory execution modes. Actual
parallelism and effort overrides require host support. The Python preview runs
serially even when a prompt uses the word SWARM.
