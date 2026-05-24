# Validation Ladder

Use this ladder before deciding whether a bug bounty finding is reportable.

| Level | Meaning | Typical Output |
| --- | --- | --- |
| `static candidate` | Source, traffic, or docs suggest a bug, but behavior is not reproduced. | Hypothesis or review note. |
| `local hardening` | Local/mocked proof shows defense-in-depth concern only. | Hardening note. |
| `practical local PoC` | Local app or lab demonstrates real exploit behavior. | Local report or validation memo. |
| `owned live proof` | Approved live test on tester-owned assets proves the boundary. | Candidate bounty report. |
| `bounty-grade` | Scope, impact, evidence, and program rules support submission. | Bounty submission. |
| `closed-no-finding` | Evidence does not support a vulnerability. | Closure note. |

Do not call a live target finding `bounty-grade` unless owned live proof exists or the program explicitly accepts source/local proof.
