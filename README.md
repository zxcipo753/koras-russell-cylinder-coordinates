# Coordinates and stable coordinates on Koras–Russell cylinders

**Qian Peng** (corresponding author, `qianpeng@student.unimelb.edu.au`) and **Peiwei Wu**  
7 December 2026 · Version 1.0.0 · MSC 2020 14R10, 14R20, 13N15  
[Qian Peng’s ORCID](https://orcid.org/0009-0009-2486-2485) · [Peiwei Wu’s ORCID](https://orcid.org/0009-0008-3096-1669)

[Read the preprint](manuscript/koras-russell-cylinder-coordinates.pdf) · [Single-file LaTeX source](manuscript/koras-russell-cylinder-coordinates.tex) · [Versioned release](https://github.com/zxcipo753/koras-russell-cylinder-coordinates/releases/tag/v1.0.0)

For a complex Koras–Russell threefold with coordinate ring $R$, an isomorphism $R[w]\simeq\mathbb C^{[4]}$ would give four free polynomial generators. The paper studies the restrictions on these generators imposed by the distinguished cylinder direction and the special divisors of the threefold. Three-dimensional complex Zariski cancellation and the question of whether these cylinders are affine four-space remain open.

The first-kind equation is $x+x^my+z^a+t^b=0$ with $m,a,b\ge2$ and $\gcd(a,b)=1$. The second-kind equation is $x+(x^d+z^a)^\ell y+t^b=0$ with $d,a,b\ge2$, $\ell\ge1$ and $\gcd(a,db)=1$. In both cases $w$ is the cylinder variable.

| Result | Scope |
| --- | --- |
| Weight support | Any coordinate on a first- or second-kind cylinder has at least three non-collinear bidegrees for the standard two-torus. |
| Stable coordinates | A function fixed by the order-$ab$ subgroup cannot become a coordinate if its restriction to the fixed component $z=t=0$, $x\ne0$ has $w$-degree at least two. This includes monic polynomials of degree at least two with coefficients in $\mathbb C[x,y,z^a]$. |
| Cuspidal projections | For the first kind, every element of $\mathbb C[x,u,v]$ is excluded whenever $(u,v,T)$ is a polynomial change of $(z,t,w)$ over $\mathbb C[x]$. The kernel of any nonzero locally nilpotent derivation on $R$ extended to fix $w$ is also excluded. |
| Rigid fibres | On the Russell cubic every fibre of $yw+\varphi(z,t)$ is rigid for a nonlinear plane coordinate $\varphi$. Together with Cohen’s results this excludes $g+Lw$ for arbitrary $g\in R$ and every nonzero homogeneous linear slope $L$. |
| Simultaneous degree | Four coordinates cannot all have $w$-degree at most one. This holds for the first kind and for the second kind when the exponent $\ell$ of $(x^d+z^a)^\ell y$ is at least two. |
| Graph sections | The section $p=x^n$ of OpenAI’s fourfold in Family 047 is $v^{2n}G+b^2+u^3=v$. For $n=1$, the isomorphism with the Russell cubic is given in both directions by polynomials. |

## Reproducing the calculations

Run the scripts from the repository root with Python and SymPy. The saved receipts use Python 3.12.14 and SymPy 1.14.0.

```sh
python -m pip install sympy==1.14.0
python verification/verify_all.py
```

The runner executes each check separately, in sequence, with assertions enabled. Each [receipt](results/) records the exit code, versions, standard output and standard error.

| Script | Computation |
| --- | --- |
| `check_cuspidal_projection.py` | Computes a quartic presentation, its inverse, the cusp Jacobian and the lengths of finite and nonfinite example fibres. |
| `check_section.py` | Reduces the defining relations and both polynomial compositions for $x=p$ modulo the two defining ideals. |
| `check_slice.py` | Checks a Freudenburg derivation, a slice equation, the corresponding presentation and a coefficient along $F=0$. |
| `check_stable_chart.py` | Evaluates vector fields and exact determinants along five specified axes of the Family 047 chart. |

The general results on group actions, locally nilpotent derivations and homology have mathematical proofs in the manuscript. The LaTeX source builds with Tectonic.

```sh
mkdir -p build
tectonic --keep-logs --outdir build manuscript/koras-russell-cylinder-coordinates.tex
```

## Author contributions and use of AI

Qian Peng and Peiwei Wu conceived the research program, posed the coordinate-obstruction problem for Koras–Russell cylinders, directed the proof strategy, and take responsibility for the content of the paper. AI assistants (Codex and Antigravity) contributed to proof exploration, verification scripting, and manuscript drafting.

The manuscript is licensed under CC BY 4.0 and the verification code under the MIT License. [License terms](LICENSE)
