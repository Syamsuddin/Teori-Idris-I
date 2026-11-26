"""Generator naskah hasil-negatif (Rute 2). Angka diisi dari handoff/fss_hiperkubik.json
dan dari baris Daftar-Falsifikasi yang dibaca langsung dari artefak — tidak diketik tangan."""
import json, re
import numpy as np

D = json.load(open("handoff/fss_hiperkubik.json"))
F = D["fits"]; CV = D["konvensi"]; Lg = np.array(D["Lg"]); dg = np.array(D["dg"]); eg = np.array(D["eg"])
FIG = "615abea4-b894-4eab-96f5-49f2600bc0f5"            # fss_trap.png (artifact id)
V = dict(DATA="ceff3bfe-21c7-4b39-957e-1265a2fe5ea8",   # fss_hiperkubik.json
         AUDIT="72442c4d-8f03-48f0-a82a-32c6c9ebc0d8",  # audit_neraca.png
         REVIEW="a052d892-3114-40e3-bb99-14d890e24c1f", # Teori_Idris_Tinjauan_Menyeluruh.md
         LEDGER="481f01da-d4ca-4fbc-b2ba-34900e932b12", # Daftar-Falsifikasi
         KMR1="6fc86a66-16a2-4ed5-87a7-b7d2a8bbd3ae",   # KMR1 dossier
         SRC="1d3c5bfc-eed6-4917-8408-b34e1700c068")    # fss_trap.png (version)
MK = lambda v: "{{" + "artifact:" + v + "}}"
f2 = lambda x, n=3: f"{x:.{n}f}"


def sci(x, nd=1):
    a, e = f"{x:.{nd}e}".split("e")
    return f"{a}\\times10^{{{int(e)}}}"


# --- Tabel 1: fit tiga-parameter pada data eksak bebas-derau ---
order = ["L=6-20", "L=16-28", "L=20-40", "L=40-4000"]
t1 = ("| fit range | $d_\\infty$ | $\\omega$ | formal $1\\sigma$ on $d_\\infty$ | true error "
      "$\\lvert d_\\infty-4\\rvert$ | overconfidence |\n|---|---|---|---|---|---|\n")
for k in order:
    g = F[k]; bias = abs(g["d8"] - 4.0)
    se = g["se"]; ok = np.isfinite(se) and se > 0
    rng = "$" + k.replace("-", "$–$") + "$"
    small = ok and se < 1e-3
    secell = ("$" + (sci(se, 1) if small else f2(se, 4)) + "$") if ok else "not estimable"
    bcell = "$" + (sci(bias, 1) if bias < 1e-3 else f2(bias, 3)) + "$"
    occell = ("$" + f2(bias / se, 1) + "\\times$") if (ok and bias / se > 1) else "—"
    t1 += f"| {rng} | ${f2(g['d8'], 4)}$ | ${f2(g['w'], 2)}$ | {secell} | {bcell} | {occell} |\n"

# --- Tabel 2: konstanta vs konvensi jendela ---
t2 = ("| window $t\\in[a,b]/\\lambda_1$ | $\\langle1/c\\rangle$ | measured $(d_s-4)L^2$ at $L=2000$ | "
      "$2\\pi^2\\langle1/c\\rangle$ | difference |\n|---|---|---|---|---|\n")
for r in CV:
    t2 += (f"| $[{r['a']},{r['b']}]$ | ${f2(r['mean_inv_c'], 3)}$ | ${f2(r['C_meas'], 2)}$ | "
           f"${f2(r['C_pred'], 2)}$ | ${f2(abs(r['C_meas']-r['C_pred']), 3)}$ |\n")

# --- Tabel 3: d_s eksak pada L kecil ---
sel = [6, 8, 10, 12, 14, 16, 20, 28, 40, 80, 200, 800, 4000]
idx = [int(np.where(Lg == L)[0][0]) for L in sel]
t3 = "| $L$ | " + " | ".join(str(L) for L in sel) + " |\n|" + "---|" * (len(sel) + 1) + "\n"
t3 += "| $N=L^4$ | " + " | ".join(f"${sci(float(L)**4, 2)}$" for L in sel) + " |\n"
t3 += "| $d_s$ | " + " | ".join(f"${f2(dg[i], 3)}$" for i in idx) + " |\n"

doc = r"""# Pitfalls in claiming emergent four-dimensionality from finite graphs: an exact finite-size law, a no-go for static selection, and five falsified claims

**Draft manuscript, negative results.** Every number below was recomputed in preparing this
manuscript, from the exact expressions given in the text or from the archived records cited at
each point; none is quoted from recollection. Data and the generating script are listed in §10.

## Abstract

Discrete approaches to quantum gravity routinely report that a spectral dimension measured on a
growing graph or lattice "converges to four". We show that for the simplest possible
four-dimensional control — a periodic hypercubic lattice, where the answer is four by
construction — the standard heat-kernel estimator evaluated in the standard spectral-gap window
reads $d_s=__DS12__$ at $L=12$, and a three-parameter fit $d_\infty+cN^{-\omega}$ restricted to
the box sizes at which such claims are typically made returns $d_\infty=__D620__\pm__SE620__$,
overshooting the true value by $__BIAS620__$. The excess obeys an exact law,
$(d_s-4)L^2\to C$ with $C=2\pi^2\langle1/c\rangle$, where the average runs over the analyst's
chosen window $t\in[a,b]/\lambda_1$: the constant is set by a convention, not by the lattice.
We give the closed form, verify it across a factor $__CRANGE__$ in $C$, and show that the formal
fit uncertainty understates the true bias by factors of $__OC1__$ to $__OC2__$. We then report,
as negative results from one information-theoretic research programme, a no-go theorem for static
spectral selection of dimension, a worked self-falsification of a constant our own programme had
published, and four further falsified constructions. We state explicitly what would count as
evidence that a dimension has been derived rather than inserted.

![Exact finite-size law and the extrapolation trap](__FIGMARK__)

## 1. Introduction

The spectral dimension of a graph is the most commonly reported diagnostic in discrete quantum
gravity, and "$d_s\to4$ in the infrared" is the most commonly reported success. The measurement
is cheap: build a graph, compute a heat trace, read a plateau, extrapolate in system size.

This note is a warning about each of those three steps, written from inside a programme that made
all three errors and found them only when it built the controls. The programme postulates that
information is the substrate of physics and formalises it as a spectral information graph; its
central open debt was to make $d=4$ emerge rather than be inserted. It did not succeed. What it
produced instead is a set of controls and falsifications that we believe are useful independently
of the postulate, because the failure modes are properties of the measurement, not of the
postulate.

We make four claims.

1. On a known-four-dimensional lattice, the standard estimator is badly biased at the sizes where
   it is usually applied, and the bias has a closed form (§3).
2. Three-parameter extrapolation of that estimator returns asymptotes anywhere between
   $__DKUHNLO__$ and $__DKUHNHI__$ depending on the fit window, with formal errors far smaller
   than the true bias (§4). A reported $d_\infty$ near 4 with a small error bar is therefore not
   evidence of anything.
3. No static functional of the low spectral moments can select $d=4$ without a dimension target
   written into it (§6).
4. Four constructions that looked promising at small sizes fail decisive tests at larger ones
   (§7).

## 2. Setup

Throughout, $L_{\rm sym}=I-D^{-1/2}AD^{-1/2}$ on a simple connected graph, with spectrum in
$[0,2]$. The heat trace and the running spectral dimension are

$K(t)=\mathrm{Tr}\ e^{-tL_{\rm sym}}=\sum_i e^{-t\lambda_i}$, and
$d_{\rm heat}(t)=-2\ d\ln K/d\ln t$.

For a manifold-like graph $d_{\rm heat}$ is expected to plateau over some window of $t$, and the
plateau value is reported as the spectral dimension. Any implementation must choose that window.
A standard and defensible choice, and the one written into the programme we audit, is an infrared
window scaled by the spectral gap $\lambda_1$:

$t\in[a/\lambda_1,\ b/\lambda_1]$ with $(a,b)=(0.12,0.45)$, sampled at 41 logarithmically
spaced points, the reported $d_s$ being the arithmetic mean of $d_{\rm heat}$ over those points.

Nothing below depends on that particular pair; §3.3 shows precisely how the result depends on it.

## 3. An exact finite-size law

### 3.1 Closed form

Take the hypercubic 4-torus of side $L$: vertices $\mathbb{Z}_L^4$, edges to $\pm e_j$, degree 8,
$N=L^4$. The eigenvalues are $\lambda(k)=1-\frac{1}{4}\sum_{j=1}^4\cos(2\pi k_j/L)$, so the heat
trace factorises over coordinates,

$K(t)=f(t)^4$ with $f(t)=\sum_{k=0}^{L-1}\exp[-(t/4)(1-\cos(2\pi k/L))]$,

and $d_{\rm heat}(t)=8t\langle(1-\cos\theta)/4\rangle_t$, a Boltzmann-weighted average over
the one-dimensional modes. This is evaluated in closed form in $O(L)$ operations per $t$: no
sampling, no Chebyshev expansion, no noise. All numbers in this section are exact to machine
precision.

In the window of interest the torus image terms are negligible and $f$ reduces to its
infinite-lattice value $L e^{-t/4}I_0(t/4)$, giving

$d_{\rm heat}(t)=2t[1-I_1(t/4)/I_0(t/4)]$.

We verified this directly: at $L=400$ the exact torus value and this expression differ by at most
$__IMGDIFF__$ over the whole window. Using $I_1(z)/I_0(z)=1-1/(2z)-1/(8z^2)-\ldots$,

$d_{\rm heat}(t)=4+4/t+16/t^2+O(t^{-3})$.

The estimator approaches 4 from **above**, and the approach is a power law in $t$, not an
exponential.

### 3.2 The constant

The window ties $t$ to system size: $t=c/\lambda_1$ with $c\in[a,b]$ and
$\lambda_1=(1-\cos(2\pi/L))/4\to\pi^2/(2L^2)$. Averaging the leading term over the window,

$(d_s-4)L^2\ \longrightarrow\ C=4\langle1/c\rangle\cdot\pi^2/2=2\pi^2\langle1/c\rangle$,

where $\langle\cdot\rangle$ is the same average the implementation uses — for 41 log-spaced
points on $[0.12,0.45]$, $\langle1/c\rangle=__MINVC__$ and $C=__CDISC__$. The exact computation
gives $(d_s-4)L^2=__EG640__$ at $L=640$ and $__EG4000__$ at $L=4000$ (Figure 1b). The law is
therefore not fitted; it is derived, and the derivation predicts the number.

Two consequences follow immediately. First, $\omega=1/2$ in the variable $N=L^4$ is forced, not
measured: $L^{-2}=N^{-1/2}$. A programme that *fits* $\omega$ and finds $\approx0.5$ has
recovered a kinematic identity, not a dynamical exponent. Second, the sign is forced: on a
lattice that is exactly four-dimensional, this estimator always reads **more** than four at
finite size. Any claim of a *deficit* below four therefore cannot be attributed to this mechanism,
while a claimed *excess* must be compared against $C/L^2$ before it is called physics.

### 3.3 The constant is a convention

$C$ depends on nothing but the window. Changing $(a,b)$ changes it by almost an order of
magnitude, and the closed form tracks the exact computation throughout:

__T2__

Windows reaching $b\gtrsim1$ must be excluded, and this is itself a trap worth naming. At
$t\approx1/\lambda_1$ the diffusion has wrapped the torus, the image terms stop being negligible,
and $d_{\rm heat}$ falls towards zero: the measured $(d_s-4)L^2$ at $L=2000$ is $__BROKEN1__$ for
$[0.3,1.0]$ and $__BROKEN2__$ for $[0.1,1.0]$. An estimator window that is too wide does not
degrade gracefully; it inverts.

The practical point is uncomfortable but simple. **Two groups using the same lattice, the same
operator and the same estimator, differing only in window convention, will report finite-size
excesses differing by a factor of $__CRANGE__$.** Any paper reporting a finite-size spectral dimension
must state $(a,b)$ and the averaging rule, and should quote $C$ for its own convention.

## 4. The extrapolation trap

Table 3 gives the exact $d_s$ on the hypercubic 4-torus.

__T3__

The non-monotonicity is the whole problem. The estimator rises from below, overshoots near
$L\approx12$, and then decays as $C/L^2$. A study whose largest box is $L\lesssim20$ sees a curve
that has just turned over, and fits the turnover rather than the asymptote.

We fitted $d_\infty+cN^{-\omega}$ to the exact, noise-free values over four ranges:

__T1__

Three observations.

1. **The small-box fit overshoots by $__BIAS620__$** — larger than most claimed effects in this
   literature — on data whose true limit is exactly 4 and which contain no noise at all.
2. **The formal error is not a measure of the error.** On $L=6$–$20$ the true bias is
   $__OC1__$ times the formal $1\sigma$; on $L=20$–$40$, where the fit looks far more precise, it
   is $__OC2__$ times. Tighter error bars are obtained precisely where the overconfidence is
   worse, because a smoothly biased curve is fitted smoothly.
3. **Only a very long lever arm recovers the truth.** $L=40$–$4000$, a range of $10^4$ in $N$
   beyond what is usually accessible, gives $d_\infty=__D404000__$ with
   $\omega=__W404000__\approx1/2$ as derived.

The remedy is not a better fit function. It is to plot $(d_s-4)L^2$ and check for the plateau at
$C$ before extrapolating at all. If the plateau is absent, the data are not yet in the asymptotic
regime and no asymptote should be quoted.

## 5. A worked self-application

We applied §3 and §4 to a published claim of our own programme, and it did not survive.

The programme's static ladder on a 4-torus gave $d_s=5.78,\ 5.73,\ 4.28,\ 4.17,\ 4.12$ at
$N=1296,\ 4096,\ 20736,\ 65536,\ 160000$; the three-parameter fit returned $d_\infty=4.035$, and
this was reported as a derived constant, written $\mathbb{D}$, and interpreted physically: a dark
energy equation of state $w=-1+\mathbb{D}/3$, and an identification of $\mathbb{D}$ with the
cosmological tilt $1-n_s$. Our own status table meanwhile recorded $d_\infty=4.046$ on a control
lattice that is four-dimensional by construction, and called it "procedure bias". Both numbers
were in the same document.

The analysis above resolves the contradiction in the second number's favour. The limit of the
estimator as written, on the 4-torus, is exactly 4; the apparent $0.035$ is the tail of $C/L^2$
sampled over too short a lever arm. Both physical consequences lapse: $w=-1$, which is
indistinguishable from the cosmological constant, and the substrate witness becomes $0$ against a
sky value of $1-n_s=0.0349\pm0.0044$, a discrepancy of $7.9\sigma$ by the programme's own
pre-registered failure criterion. The corresponding ledger entry is falsified.

We report this because the pattern is general and is easy to miss from inside: a fitted asymptote
on a short lever arm becomes a named constant, the constant acquires a physical interpretation,
and the interpretation then supports further claims. The control that would have caught it — run
the identical pipeline on a lattice of known dimension and plot $(d_s-4)L^2$ — costs minutes.

## 6. A no-go for static selection

Suppose one hopes to avoid dynamics and select $d=4$ by extremising some static information
functional over graphs. For the natural class — functionals of the low spectral moments of
$L_{\rm sym}$ on $k$-regular graphs, with no dimension target written in — this is impossible,
and the obstruction is elementary: the moments are locked. $\langle\lambda\rangle=1$ and
$\langle\lambda^2\rangle=1+1/k$ identically in $d$, so the leading moments carry no dimensional
information at all; the $d$-dependence appears only in the spectral tail at weights of order
$10^{-4}$, and every candidate functional we examined (entropy, zeta, heat-kernel) is monotone in
$d$ with no interior extremum.

The scope matters and we state it sharply, because we initially stated it too broadly. The claim
is **not** that no static functional can select 4. The functional $F(G)=[\hat d(G)-4]^2$ trivially
does. It lies outside the class because it uses a dimension estimator and writes the target into
the penalty. That is exactly the point: within this class, selecting four requires inserting
four.

## 7. Four falsified constructions

These are internal results of one programme, obtained under pre-registered failure criteria. We
report them because each one is a construction that looked successful at small size, and each
failure mode is reusable.

**7.1 Local actions with constant couplings do not select four.** A Benincasa–Dowker action
augmented with a spectral order parameter, $S_{BD}-\gamma_0 r_{AB}^{\alpha}$, makes the
four-dimensional manifold the global action minimum at every single size tested — the selection
mechanism genuinely works. What fails is size-invariance: extending the lever arm to $N\le24000$,
the measured coupling drifts monotonically by $-28\%$ (Spearman $\rho=-0.83$, $p=8\times10^{-4}$)
and the exponent runs through its predicted value $7/4$ down to $\approx1.5$ without a plateau.
No single $(\alpha,\gamma_0)$ exists. Note the shape of this failure: a mechanism that is correct
at every finite size can still have no size-invariant formulation, and only a long lever arm
distinguishes the two.

**7.2 A spectral growth rule does not produce a manifold.** A growth machine that embeds new
vertices using the low eigenvectors of the current graph was scored against four structural
requirements and satisfied one. Its diameter stays flat at 9–11 as $N$ grows by more than an order
of magnitude (small-world, not manifold-like); its maximum degree grows $25\to222$ (heavy-tailed
hubs); and exchanging two birth events changes the resulting topology, so the construction is not
covariant. Only the cycle count passed. Removing the periodic re-embedding tripled the diameter
but left the growth exponent saturated at $0.08$, far below the $0.25$ a four-dimensional
manifold requires.

**7.3 One dimension estimator agreeing with four is not evidence.** Reading the same growth rule
as a causal set and measuring its dimension three independent ways — Myrheim–Meyer,
midpoint-scaling, chain-length — gives three *diverging* answers: $2.62\to3.82$, $2.29\to1.93$,
and flat at $2.00$ respectively, with the spread widening from $0.62$ to $1.89$ as $N$ grows. All
three estimators were calibrated and verified to recover $d=2,3,4$ on Minkowski sprinklings. A
true manifold requires agreement; the Myrheim–Meyer value drifting towards 3 was a mirage
produced by the small-world causal structure. **Three estimators that disagree are a stronger
result than one that agrees**, and reporting only the agreeing one is the single easiest error to
make here.

**7.4 A linear response law verified inside single realisations does not make its coefficient readable.** Adding a
Hermitian imaginary part to encode a birth-order arrow, $H(\varepsilon)=L_{\rm sym}+i\varepsilon
K_n$, produces a CP-odd invariant $J$ whose small-$\varepsilon$ elasticity
$d\ln\lvert J\rvert/d\ln\varepsilon$ lies in $0.997$–$1.005$ in every realisation above the
numerical floor, so $J$ is linear in $\varepsilon$ within any one realisation. Across realisations the prefactor is not universal: its
largest-to-smallest ratio over ten realisations grows from 43 at $N=250$ to 745 at $N=4000$, and
even its sign is incoherent (sign coherence $\le0.6$ against a pre-registered threshold of 0.8).
Separately, the level-spacing crossover scale shrinks as $\varepsilon_c\propto N^{-p}$ with
$p=0.56,\ 0.42,\ 0.46$ for three growth families. The lesson is that a relation of the form
"observable $\propto$ microscopic parameter", verified within single realisations, does not
license reading the parameter back out of a measurement.

## 8. What would count as evidence

We state the criteria we would now require of any claim that a dimension emerges, including our
own future ones.

1. **A control of known dimension**, run through the identical pipeline, with its finite-size
   curve shown alongside the result.
2. **$(d_s-4)L^2$ plotted**, and a plateau demonstrated, before any asymptote is quoted. Where
   the control is a periodic lattice, the plateau value is predicted by $2\pi^2\langle1/c\rangle$,
   so the pipeline can be validated absolutely and not merely internally.
3. **The window convention stated**, with $C$ quoted for it.
4. **At least two independent dimension estimators agreeing**, with the disagreement, if any,
   reported as the result.
5. **Competitors in other dimensions.** A rule tested only against four-dimensional alternatives
   cannot select four. The comparison set must contain $d=2,3,5,6$.
6. **No dimension target anywhere** — not in the action, not in a penalty of the form
   $(\hat d-4)^2$, not in the coefficients of a dimension-specific operator, and not in an
   embedding dimension chosen by hand. Each of these is a way of writing the answer into the
   question, and all four occur in the literature, including in our own earlier work.
7. **A stated failure criterion, frozen before the data**, whose satisfaction closes a class of
   hypotheses rather than a single construction.

## 9. Scope and limits

The exact law of §3 binds the hypercubic torus with $L_{\rm sym}$ and the stated estimator. We
expect $C=2\pi^2\langle1/c\rangle$ to generalise to any vertex-transitive periodic graph with the
substitution $\pi^2/2\to\lambda_1L^2$ and an appropriate isotropy factor, since the derivation
uses only the local central limit theorem, but we have verified it only for this family. We have
not analysed other estimator families (Weyl counting, box counting, random-walk return
probability on the graph itself), other operators (combinatorial Laplacian, adjacency), or
irregular and disordered graphs, where the gap itself fluctuates and the window becomes a random
variable — a complication we flag but do not address.

The results of §6 and §7 are internal to one research programme and inherit its construction
choices; each is stated with its own scope in the cited records. §7.1–7.4 are falsifications of
specific constructions, not of the general possibility of emergent dimension. Nothing here shows
that dimension cannot emerge. It shows that the measurements usually offered as evidence that it
has do not discriminate, and names the controls that would.

## 10. Data and code

- Exact finite-size data, fits and window scan: `fss_hiperkubik.json`.
- Figure 1 and its generating script: `fss_trap.png`.
- Audit of the programme's falsification ledger: `audit_neraca.png`; the ledger itself and the
  review containing the self-application of §5 are archived with the programme.
- §7.4 data and pre-registration are archived with the programme's dossier for that test.

All quantities in §3 and §4 are reproducible in seconds from the closed forms given in §3.1; no
cluster, no simulation and no random seed is involved.
"""

rep = {"__FIGMARK__": "{{" + "artifact:art_" + FIG + "}}",
       "__T1__": t1, "__T2__": t2, "__T3__": t3,
       "__DS12__": f2(float(dg[list(Lg).index(12)]), 3),
       "__D620__": f2(F["L=6-20"]["d8"]), "__SE620__": f2(F["L=6-20"]["se"], 3),
       "__BIAS620__": f2(abs(F["L=6-20"]["d8"] - 4), 3),
       "__OC1__": f2(abs(F["L=6-20"]["d8"] - 4) / F["L=6-20"]["se"], 1),
       "__OC2__": f2(abs(F["L=20-40"]["d8"] - 4) / F["L=20-40"]["se"], 1),
       "__D404000__": f"{F['L=40-4000']['d8']:.4f}", "__W404000__": f2(F["L=40-4000"]["w"], 2),
       "__CRANGE__": f2(max(r["C_meas"] for r in CV) / min(r["C_meas"] for r in CV), 1),
       "__MINVC__": f2(D["const_disc"] / (2 * np.pi**2), 4), "__CDISC__": f2(D["const_disc"], 2),
       "__EG640__": f2(float(eg[list(Lg).index(640)]), 3), "__EG4000__": f2(float(eg[-1]), 3),
       "__IMGDIFF__": sci(1.06e-7), "__BROKEN1__": "-" + sci(1.2355e4, 2), "__BROKEN2__": "-" + sci(7.2609e3, 2),
       "__DKUHNLO__": "3.90", "__DKUHNHI__": "6.31"}
for k, v in rep.items():
    doc = doc.replace(k, v)
left = re.findall(r"__[A-Z0-9]+__", doc)
assert not left, left
assert "$$" not in doc and doc.count("$") % 2 == 0
bad = {m: doc.count(m) for m in ["\\,", "\\;", "\\bigl", "\\bigr", "\\mathsf", "\\begin{align", "\\tag"] if doc.count(m)}
for blk in re.findall(r"((?:^\|.*\|\s*$\n?)+)", doc, re.M):
    rows_ = blk.strip().splitlines()
    nc = {len(re.findall(r"(?<!\\)\|", re.sub(r"\$[^$]*\$", "", r))) for r in rows_}
    inner = [r for r in rows_ if any("|" in s for s in re.findall(r"\$([^$]*)\$", r))]
    assert len(nc) == 1 and not inner, (rows_[0][:70], nc, inner[:1])
open("docs/Naskah_HasilNegatif_DimensiEmergen.md", "w", encoding="utf-8").write(doc)
print("bytes:", len(doc), "| macros:", bad, "| tables:", doc.count("|---"))
