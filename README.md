# kepler-drift-estimator

A first-order scalar estimate related to the mean-motion change caused by a semimajor-axis offset in a circular two-body orbit.

## How it works

It evaluates n = sqrt(μ/a³), then returns 1.5 n Δa/a. The result has units of radians per second and uses Earth’s gravitational parameter by default.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m kepler_drift_estimator "{"a_m":7000000,"delta_a_m":10}"
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

The implementation returns the sign of Δa. Since dn/da is negative, confirm this sign convention before interpreting the value as a physical mean-motion change. It also does not propagate an accumulated along-track phase difference. The model assumes a small perturbation and a circular two-body orbit, not a high-fidelity trajectory.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
