# PC-1743 · Five hidden qubit states separate projective measurements from POVMs

[Proof](submission/proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Check output](check_output.txt) · [Selected AI activity](trajectory.md)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions as solvers.

At visibility 0.3714 a common ensemble of five states suffices for every projective test of the two-qubit Werner state. No ensemble of at most five states suffices for all POVMs. This settles the existential question in PC-1743. The proof leaves the optimal five-label radii undetermined.

Run in this directory with Python 3.10 or later, standard library only.

```sh
python3 -B submission/verify.py
python3 -B submission/test.py
```

The first script verifies the finite arithmetic in the proof, including a rational grid with 68,800 boxes. The second checks the projective model by enumeration, certifies the height inequality by a separate interval method and recomputes the scalar exclusion with adaptive subdivision. It also runs four failure controls. The proofs reducing the quantum question to those tests are analytic. No platform checker is designated.

OpenAI Codex (gpt-6.3-astra high) assisted research, proof development, writing and verification.

## Development session

[Redacted session](trace/session.jsonl) · [Manifest and omissions](trace/manifest.json)

The 69 records include preliminary fits, unsuccessful relaxations, the moment constraint, grid refinement, both parts of the draft and the checks. Events 52, 57, 59 and 62 contain the initial verifier, manuscript and second program; 64 and 66 record the edits. The exported material reproduces the submitted proof source, both programs, work log and check output byte for byte after those edits. Event 67 includes the matching hashes of both programs, the source and the PDF. This is a partial pc-trace/1 export of the original development session, with UTC times. The final manuscript supersedes the drafts and exploratory calculations. The session contains archival commands, not instructions for reproduction. Unrelated tasks, private data, internal context and separate reviews are excluded. OpenAI Codex (gpt-6.3-astra xhigh) prepared and checked this export.
