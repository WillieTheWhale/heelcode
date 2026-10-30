# HeelCode system paper (draft, November 5, 2026)

`paper.tex` describes the architecture, the Java desktop app, and every evaluation to date: the September 18 policy-generation and classifier comparisons and the November 5 enforcement sweep, live red-team runs, live policy generation, and end-to-end app session.

Build (Tectonic fetches packages on first use):

```sh
cd docs/research/heelcode-system-paper
tectonic -X compile paper.tex --outdir ../../../output/pdf
mv ../../../output/pdf/paper.pdf ../../../output/pdf/heelcode-system-paper.pdf
```

`references.bib` is a copy of the education-policy review's verified bibliography. The underlying evidence is in [`../experiments/2026-09-18`](../experiments/2026-09-18) and [`../experiments/2026-11-05`](../experiments/2026-11-05).

## Figures

The figures are offscreen renders of the real desktop app (`heelcode policy gui --snapshot`, see the [policy-engine README](../../../packages/policy-engine/README.md)), used uncropped: a 1360×860 window at 2×, so 2720×1720 pixels. They were made from recorded data only, with no model calls:

- `ask-declined.png` and `ask-light.png`: the saved November 5 check-only session ([`gui-thread/`](../experiments/2026-11-05/gui-thread)), reopened with `--thread`.
- `policy-review.png`: the saved Luna draft ([`generation/luna-gui-draft/`](../experiments/2026-11-05/generation/luna-gui-draft)) opened with `--review`, with its four recorded review edits replayed by `--edit`. Nothing is activated.
- `tests-redteam.png`: the red-team suite replayed with its gold features. The live Luna and Terra runs exist only as evidence; showing them in the app would mean classifying again.
- `policies-matrix.png` and `admin-editor.png` (not used by `paper.tex`): the active SYS 301 policy and the classifier prompt.

To re-render them, run this from `packages/policy-engine` after `mvn package`. The scratch policy home keeps `~/.heelcode/policy` untouched.

```sh
export HEELCODE_POLICY_HOME=$(mktemp -d)
E=../../docs/research/experiments/2026-11-05
WS=$HEELCODE_POLICY_HOME/workspaces/sys301-demo
RUN=$HEELCODE_POLICY_HOME/runs/sys301-20261105-162206-luna
OUT=$HEELCODE_POLICY_HOME/figures
./run demo
mkdir -p $WS/.heelcode-policy/sessions $RUN
cp $E/gui-thread/sessions/hps_f11e29be54bf405481bc02cf622239ee.json $WS/.heelcode-policy/sessions/
cp $E/generation/luna-gui-draft/bundle.json $E/generation/luna-gui-draft/policy.json $RUN/
# The app saves the last theme and classifier, so every render names them.
gui() { out=$1; shift; ./run gui $WS --classifier gpt-5.6-luna --theme dark --snapshot $OUT/$out "$@"; }
gui ask --view ask --thread hps_f11e29be54bf405481bc02cf622239ee
gui ask --view ask --thread hps_f11e29be54bf405481bc02cf622239ee --theme light
gui review --view policies --review $RUN --edit '*:debug:allow:attempt' --edit a1:debug:allow:attempt --edit a2:debug:allow:attempt --edit a3:debug:allow:attempt
gui tests --view tests --suite redteam:recorded
gui policies --view policies
gui admin --view admin
```
