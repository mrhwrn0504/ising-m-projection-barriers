# Independent human review brief — current claims

Status: prepared for review; no human researcher has reviewed these claims. No review request has been sent externally. AI reviews and successful PDF compilation are not mathematical certification.

New local fixed-point audit (2026-11-29): for the fixed-bit scalar map, verify the exact identity connecting the derivative of the stationary ridge curve to the radial Jacobian. At n=500, beta=.85, directed-decimal shell sums certify a stationary point with J_rad>1. For the Gaussian subcritical limit, the curve simplifies to h(a)/[2a(1-a^2)], with a=sqrt(1-beta) and h=phi/Q; the accompanying note gives an analytic proof of a unique minimum on 0<beta<1. Please check that derivative and uniqueness proof, then assess whether a finite-n continuation theorem and a monotone-schedule passage argument can be proved. Neither finite-n fold persistence nor empirical escape/bridge preservation is established.

Follow-up finite-size evidence: `certify_finite_n_stationary_fold.py/json` uses directed-decimal exact-shell intervals at n=500 to show lambda_*'(.70)<0<lambda_*'(.80), hence at least one fold in that interval. Please independently verify the conditional-variance derivative formula and interval arithmetic. The certificate does not show uniqueness or schedule reachability.

New conditional nuisance-bias calculation: in the frozen residual recursion with covariance D, ridge lambda, and leading MLE bias gradient g_perp, the exact equilibrium is eta_*=g_perp/(4M lambda). The note combines this with a Fisher-dual bound to obtain O(sqrt(t)log n/n) in the dilute tube. Please verify the normalization and assess whether the slowly varying, noncommuting empirical recursion can inherit this bound; radial forcing and stochastic tube invariance remain open.

The note now states a time-varying linear-recursion lemma that does not require commuting D_t: uniform spectral bounds D_t≈t_t²/n² and Fisher-dual bias bounds ||g_t||_(D_t^-1)=O(n²/sqrt(t_t)) imply a residual norm at most the initial norm plus O(log n/sqrt(n)) over log n<=t_t<=O(n). Please check the forcing/contraction ratio and assess the gap from the actual nonlinear empirical Jacobian and radial coupling.

New reference-path noise claim: the pair-residual score matrix under a permutation-invariant CW law satisfies E[W²]=(d_res tau_res/(n-1))P_1 by symmetry and zero row sums. A scalar-Jacobian M-sample recursion then has filtered matrix variance O(n/(M lambda)) and Freedman jump O(n³/(M log² n)), giving max operator norm O(log n/sqrt(n)) over polynomial horizons. Please check the matrix identification, normalization, variance telescope, and Freedman application. It does not cover the nonsymmetric empirical Jacobian after the first batch.

## Central question and protocols

Known labelled coordinates and rank-one planted class; unknown sign vector s up to global sign. Uniform initial law; all unscaled pair features. The fixed verifier is the supplied bit A(y)=1{((s·y)^2-n)/2>0}. It is richer than checking whether y=±s. Both comparison algorithms receive it. The separate two-block quantile theorem receives still richer marginal energy rankings and knows the block partition. Do not identify these protocols.

## Claims to falsify

### A. Fixed-floor obstruction

Source: `asymptotic_obstruction.tex`, labels `lem:poisson_barrier`, `thm:fixed_floor_obstruction`, `cor:same_verifier`.

For fixed positive canonical penalty floor and fixed positive acceptance floor, exact population projection from uniform has endpoint mass o(n^-C), for every fixed C, uniformly over rounds and adaptive schedules, as even n grows. This is not an empirical symmetry-breaking lower bound.

Please check:

1. Canonical coordinates and effective penalty under feature rescaling; orthogonal gauge symmetry of the full feature fit.
   Include loss normalization: a summed weighted likelihood with penalty lambda_sum has canonical coefficient lambda_sum/W; a dimension-averaged ridge has coefficient lambda_avg/d. A constant software hyperparameter need not meet the positive-floor hypothesis.
2. Folded-shell central factor 1/2, absolute weighted tails, and fixed-c Poisson errors (relative endpoint log^5(n)/n; mean log^6(n)/n; variance log^7(n)/n).
3. Exact finite-n barrier criterion and invariant-interval induction for adaptive maps. Its necessity is for invariance from every initial point in the interval, not reachability from zero.
4. The fixed-bit variant: acceptance at least 1/60; conditional energy mean monotone in temperature.
5. New empirical counterexample paragraph: a balanced-endpoint batch yields endpoint exponent lambda/4; a finite-n parameter-norm bound gives positive conditional probability at every round, hence eventual occurrence almost surely. Check the specified empty-batch convention, fixed penalty, even batch size and order of limits. This is not a polynomial-budget result.

Latest source edit makes two proof seams explicit. Verify that positive ridge plus gauge/permutation and global-flip invariance uniquely reduces the full-feature fit to the scalar Curie--Weiss family, and that `R_n(0)=0`, `R_n'=(D_n/n)Var(X)>0`, upper-quantile mean dominance, and the increasing ridge fit equation establish nonnegative fitted temperatures. Then check that the negative residual at `a_n` and monotonicity imply forward invariance of `[0,a_n]` for every time-varying schedule. Audit this together with the Poisson shell errors and canonical `2 lambda beta/n` ridge term.

New separate negative result (fixed_verifier_saturation.tex): even lambda=0 population refitting with the fixed bit A=1{S^2>n} takes exponentially many rounds to leave an ordered strip. Check exponential p(A^c) at beta=1.1, ordered-strip lower bound on R', inverse comparison before bounding the output, and adaptive-map induction through exp(a n). It does not prove an empirical sample lower bound. This new argument postdates the earlier AI reviews.

### B. Structured recovery with the same bit

Sources: `structured_recovery.tex` (`thm:structured_recovery`); optional `spectral_recovery.tex` (`prop:spectral_recovery`).

Anchor-sign recovery uses O(n^2 log(n/delta)) uniform proposals; the spectral refinement uses O(n log(n/delta)). It identifies ±s and constructs a model with target mass at least 1-epsilon. It uses the known rank-one class explicitly and is not M-projection.

Please check the fourth moment, acceptance bound, pair signal, proposal-cap/accepted-stream coupling, sign margins, and energy gap. Trace every algorithm input: caps, quotas, anchor, coupling strength and signs depend only on public inputs and the observed bit transcript. Terminal verification and numerical energy values are unnecessary. The supplied intermediate oracle is not constructed from rare terminal labels.

New exact reduction: for n>=5, q's full linear/pair moments match a unique finite gauged CW law, R_n(beta_eff)=r in (0,1); for n=4 it is the endpoint closure law. Check the one-defect acceptance argument and monotonicity of R_n. This increases overlap with inverse-Ising moment learning, despite q having hard zeros. It is not a strict target-misspecification success theorem.

### C. Original quantile update: vanishing-penalty bridge theorem

Source: `full_sample_schedule.tex`, label `thm:full_sample_schedule`.

Constant-penalty warm-up O(sqrt(n) log n), followed by O(log n) rescue at penalty n^-2, yields inverse-polynomial target mass and bridge survival with polynomial raw proposals. Exact sampling/fitting and supplied rankings are assumptions. No polynomial arithmetic cost or strict-misspecification success is proved.

Dependency chain: `critical_warmup.tex`, `growing_warmup.tex`, `warm_stability.tex`, `warm_energy_stability.tex`, `empirical_quantile_tracking.tex`, `cutoff_free_rescue.tex`, `good_rescue.tex`, `bridge_survival.tex`.

Recent proof-text repairs: the critical rescue theorem's success proof now covers initial states already past its selected target barrier via forward invariance; the bridge-survival proof now explicitly chooses a slightly larger exponent `r'` when applying the subcritical expansion at a gap scaled by `1/C`. Verify both strict-slack choices.

Priority checks: moving critical/ordered/dilute limits; summability of covariance-mode amplification; active quantile branches at ties; convex-birth covariance bound and folded boundary error; conditional concentration of product weights on the same batch; bootstrap for nonsymmetric empirical parameters; event-mass transfer uniformly throughout the schedule; stopping time independent of planted signs.

Weakened rescue envelope: good_rescue.tex now only needs sup_t lambda_t <= eta_n with eta_n sqrt(log n) -> 0, since penalty eta_n log(n)/n is o(sqrt(t)/n) uniformly for t>=c log n. Full empirical transfer also works for fixed-within-rescue lambda_n >= n^-B, in particular 1/log n. Check the uniform envelope and the application of the general cutoff-free theorem rather than its n^-2 specialization. No sharp critical constant is claimed.

New critical-scale refinement (critical_rescue_scale.tex, prop:critical_rescue_scale): for lambda_n=kappa/sqrt(log n), candidate exponent c*=kappa^2/(16 s_alpha^2) now has a written two-sided proof: C<c* is obstructed in population; C>c* is reached from every stated dilute warm state in gamma log n rounds, for gamma>2sqrt(B)/s_alpha. A fresh read found that the original positive-side proof did not cover initial states with t_0<C log n/2 despite the theorem allowing them. The proof is repaired without narrowing the statement: choose c in (max{c*,C/2},C); positive residual at beta(c) makes its upper-temperature interval forward invariant, while states above this barrier use the two dilute drift ranges. Check this monotonicity split, every uniform remainder and the extra-round invariance. Equality is unaddressed. This extension was written after the earlier AI reviews and is not covered by them. Prior statement about no sharp constant refers to the older broad envelope; the new constant concerns this specific canonical model and target exponent only.

An added inexact-fit extension converts objective-gap <= n^(-2H-2) or gradient-residual <= 2n^(-H-2) into parameter error <= n^-H by strong convexity and the n^-2 penalty floor. Check that the prior noise bootstrap accepts this additive error conditional on the actual history. The extension assumes certified errors and does not supply efficient partition-function evaluation or sampling.

Approximate-sampling extension: take total deterministic proposal cap M at failure delta/2; assume each raw draw, conditional on all preceding history, is within TV delta/(2M) of the frozen current joint model. Sequential coupling adds at most delta/2 failure. Unconditional marginal TV bounds are explicitly insufficient. No efficient oracle or TV-certificate computation is provided.

Constructive local sampler added: anchor signs from current pair coefficients select a rank-one reference line; orthogonal projection defines a finite-shell proposal only, leaving the fitted model unchanged. Rejection correction samples the full current model exactly. Check residual norm <= (n+1)epsilon near any nonnegative CW parameter (split beta>n epsilon versus beta<=n epsilon), B<=Cn^2 epsilon, acceptance >= exp(-2B), and the capped-transcript coupling. Exact finite categorical/exponential coins are still primitives; no finite-bit running time or efficient fitter is supplied.

## Originality and requested verdict

Foundational dependencies revisited: the boundary-projection proof now derives exponential form from orthogonality to the affine constraint kernel, without requiring independent moment constraints. The reversed-hybrid proof has an explicit target-leaking side-information counterexample demonstrating why prior-prefix independence is essential even though finite-sum exchange is always valid. Please check these two distinctions separately from the asymptotic/sampling arguments.

Classical antecedents explicitly acknowledged: CE/IGO quantile refitting, EM/CCCP, moment and spectral recovery, Markov-field EDAs, birth operators and convex ordering. See `prior_art_audit.md` for theorem-level comparisons. Differences of assumptions do not prove novelty.

New close antecedent: arXiv2410.13800v4 already contrasts global MLE and conditional learning on metastable CW data. The same-data/different-fitting narrative is explicitly attributed. Please compare its strong-metastability/conditional-bias guarantees with our exact canonical barrier and supplied-verifier protocol; no direct theorem subsumption or exclusion is yet established.

New close coverage antecedent: Huang et al., arXiv2611.14467v1, Section 2.1 gives a fixed-reference KL/REINFORCE coverage-collapse lower bound; Sections 3–4 give moving-reference APMD and squared-loss coverage-preserving guarantees. Their bound is polynomial in base response coverage; for our uniform two-endpoint target that coverage is `2^(n-1)`, and their guarantee is therefore not polynomial in `n` for this instance. They analyze a different update and reward/feature setup. Please check whether any reduction nevertheless maps their results to our canonical quantile projection or bridge theorem. The related-work paragraph now states the broad overlap and this scaling distinction, without claiming priority.

New boundary calculation for that comparison: relative to the moment-matched CW law, eta(P,q)/omega_P >= c sqrt(n) for any reversible kernel satisfying the cited spin-flip condition. Check r<=59/(n-1), beta_eff<=61/62 eventually, the least-even-above-sqrt(n) shell mass via Stirling, and its n/2 exiting flips. This only shows that the cited bias guarantee is uninformative for this direct mapping; it does not show pseudo-likelihood failure or certify novelty.

For each claim, please return: valid under stated assumptions / repairable with a precise missing assumption / false with a counterexample / unresolved. Please identify any prior theorem that subsumes the claim. Human identity, review date, reviewed file versions and unresolved objections must be recorded before calling this independently reviewed.

Rebuild: run `python build_revision.py`, then `tectonic --keep-logs audited_revision.tex` in this directory. These commands check document generation, not proof validity. The restored Desktop originals are not overwritten.

Optional diagnostic: `python verify_local_rejection.py` writes 48 finite-state floating checks to verify_local_rejection.json. It compares shell proposals and rejection-corrected laws with enumerated model probabilities, including near-zero cases with wrong anchor signs. It is not an independent or rigorous proof certificate.

`python verify_critical_rescue_scale.py` records 54 floating Poisson-surrogate residual checks, using an exact fractional-tail gain formula now derived in good_rescue.tex. It checks leading constants and tie handling only; finite-CW approximation and uniform asymptotic error bounds still require proof review. Its equality/second-order columns are exploratory and do not establish the C=c* case.

`python compare_rescue_scales.py` compares the actual warm hitting-time schedule and four rescue penalties at n=200,2000,20000, using full finite-shell population sums. The n200 bridge minima can be far from one (.644 for n^-2, .702 for inverse-log), despite the asymptotic bridge guarantee. Do not extrapolate c* or 1-o(1) to a specified finite n without thresholds. No interval rounding or empirical update is used by this diagnostic.

New finite-size early-stop proposition: seven warm rounds at 2.1 and one rescue at 200^-2, n200, have directed-Decimal joint lower bound .917598667 and all-round bridge lower bound .917762350. Review finite_early_stop.tex, certify_early_stop.py/.json and its imported interval arithmetic. All beta inputs and exponential exponents are terminating decimals. This is a specific prescribed-stop population certificate, not an empirical budget or infinite-time bridge claim.


## 2026-11-28: finite-size fixed-verifier delay criterion

Added Proposition `prop:finite_verifier_delay`: for q=P_b0(A^c), a certified derivative lower bound d on [b0,b1+1], and e=2q/((1-q)d)<=1, every nonnegative adaptive penalty schedule from uniform stays below b1 through any integer T with Te<=b1-b0. This removes asymptotic approximations from the criterion, but does not yet provide a directed-rounding numerical instance.

The grid recipe is justified analytically by |(log R_n')'|<=n/2, using the centered third moment and the exact even-n range of X. Maximum grid spacing h permits d=exp(-nh/4) times the minimum certified grid derivative. All shell sums use public n and temperatures, not planted coordinates.

Floating diagnostic `check_finite_verifier_delay.py/.json`: n=200 gives no positive delay budget from this conservative recipe; n=2000 suggests 17150 rounds below beta=1.2, with rejection approximately 2.6323e-7 at beta=1.1. These are NOT directed-rounding certificates and are not asserted as certified numerical bounds in the manuscript. They do not concern empirical stochastic updates.

Rechecked structured recovery: inference consumes only initial uniform proposals, supplied task-dependent bit, coordinate labels and known rank-one class. Terminal verification is unused. This confirms the stated information accounting, not independent human certification. Corrected a malformed math-font command in the metastability boundary sum. New propositions remain outside the scope of earlier AI reviews.


## 2026-11-28: directed-rounding fixed-verifier delay instance

`certify_finite_verifier_delay.py/.json` now supplies a concrete n=2000 certificate for the finite-size criterion. The 221 grid points from beta1.1 to2.2 have spacing.005. At precision60, grid derivative lower=.1159377418..., whole-strip lower=.0095167493... using exp(-2.5); rejection upper at1.1=2.632308389805186e-7; step upper=.0000553195; 1000-step drift upper=.0553195<.1. Endpoint upper at beta1.2=8.16825706345e-103. Thus all adaptive nonnegative penalty schedules from uniform satisfy endpoint mass<1e-102 through round1000 for the exact population fixed-A recurrence. The argument is gauge-independent.

Arithmetic audit: all beta*(-2k(n-k))/2000 exponents on this grid are terminating decimals exactly represented within60digits; comb integers are exact; multiplication/division/addition use directed bounds. Variance is enclosed by E X^2-(E X)^2, and the proven log-derivative Lipschitz bound covers all grid gaps. Folded central-shell multiplicity is1, other shells2. This remains a code-dependent computer-assisted certificate, not independent human review or a finite-sample empirical lower bound.

First execution rejected an overly strong provisional assertion endpoint<1e-200. No such bound was placed in the manuscript. Rerun with a conservative assertion completed successfully, and the full interval output supports the reported1e-102 bound. This corrects the previous floating-only status for this specific instance; earlier broader statements retain their original limitations.


## 2026-11-28: protocol audit and verified-output conversion

Checked the restored original: its two-block C5 model explicitly uses phi=(phi2(u),phi2(v)), so the revised block-diagonal feature restriction matches that example. The full-sample theorem now explicitly states known block partition and weak energy rankings with ties identified. Numerical energy values and unknown planted signs are not inputs. Concealing ties in an arbitrary strict ranking is outside the specified fractional equal-shell-weight algorithm; no extension to that protocol is silently asserted.

Added a verified-output conversion after the sampler discussion. At training failure delta/2, freeze the final model with event mass at least n^-C and take ceil(n^C ln(2/delta)) fresh independent model proposals, testing the supplied terminal verifier. Conditional no-hit probability is at most delta/2, hence total failure at most delta. This is polynomial in the same proposal-count model and does not require training terminal hits. Capped-sampler versions must reserve an additional failure share and include output draws in their request cap. Bridge survival remains a law-level property, not per-proposal certainty.

This closes an operational presentation step, not the human review gate, arithmetic-cost gap, or stochastic lower-bound question. No new novelty claim is attached to the elementary sampling conversion.


## 2026-11-28: quantitative Poisson error accounting

Reaudited critical rescue at lambda=kappa/sqrt(log n). Its negative side uses an exact monotone invariant barrier, uniformly over all allowed schedules/rounds. Its positive side uses deterministic comparison increments in two dilute ranges, with c,D fixed after choosing C,kappa,alpha. Inputs initially beyond the target barrier remain beyond it by monotonicity; no uniform Poisson approximation at arbitrarily high temperatures is needed.

Expanded `lem:dilute_quantile_gain`: uniform weighted l1 discrepancies of orders j=0,1,2 are O((log n)^(7+2j)/n), for fixed B,c. This follows from relative shell error O(log^7/n) below L=ceil(log^3 n), Poisson moments O(log^(2j)), and superpolynomial weighted tails. Mean errors are O(log^9/n), second moment O(log^11/n); relative endpoint error O(log^7/n) comes from the normalizer and exact k0 weight, NOT from absolute TV error. Fractional retained-mean transfer error is O(log^9/(alpha n)) for fixed alpha. The normal trimmed-mean limit remains qualitative o(sqrt t); no unproved Berry--Esseen rate is inserted.

No time-sum of these errors is needed: bounds compare the exact scalar map with barriers, rather than stochastically coupling an entire trajectory to independent Poisson variables. Equality C=c* and explicit global n0 remain open. This audit is by the same AI and does not satisfy independent researcher review.


## 2026-11-28: HS/cumulant induction audit, explicit negative-temperature case

Rechecked C4.2 (original Theorem 6.2) line by line. DV uses s=1/8 and the exact cumulant increment f(beta+1/4)-f(beta). Global convexity makes that increment monotone even for negative beta; Gaussian HS is required only at 3/4 and Jensen only at 1/2. No negative-beta Gaussian representation is used.

The n=4 event S={S=0} has uniform mass 3/8 and accepted pair moment -1/3; KKT forces beta_1<0 for every positive penalty. Thus symmetry alone cannot justify an induction restricted to [0,1/2]. The theorem's upper-bound induction instead uses global convexity and remains valid for negative beta.

A further audit found the sentence claiming p_{beta/n}(S_m) increases in beta was unsupported unless the target is increasing in trap energy. Corollary c2_cw only guarantees S_m={+/- y*}, with no alignment to v^trap. The main proof now replaces this monotonicity claim with a pointwise two-state bound. The KKT lower bound beta_t >= -n/[2 lambda_*(n-1)] gives the compact invariant [-B_*,1/2], and the central-shell partition lower bound controls each of the two target weights uniformly on both the negative and nonnegative portions. The original exponential target-mass conclusion follows without target/trap alignment. Please independently check the central-shell factor for odd n, the B_* simplification, and the final constants. Empirical samples can break symmetry and remain outside this scalar population argument without separate tracking.


## 2026-11-28: remove unsupported experiment assertions from main text

Full-text audit found that the inherited neural section still asserted "we train" and experimental validation after an unverified disclaimer. The generator now preserves the original section verbatim in `unverified_neural_archive.tex` and replaces the revised main-text section with an evidence-status statement. Archive equality with the restored original excerpt was checked; Desktop original remains untouched. Unsupported neural measurements, phase-window tables and monitor claims are not presented as evidence in the revised paper. No data were reproduced or authenticated.

Updated abstract and computational open problem: constructive local rejection and inexact-fit tolerances already exist, while finite-bit sampling primitives, efficient full-feature fitting, explicit global n0 and useful sample exponents remain unproved. This removes a stale implication that no local sampling construction had been supplied. Human review and theorem-priority checks remain open.


## Literature novelty update

Regularized CEM is prior art: Sanokowski, Sun, Khadiv derive a Gaussian-prior CEM with mean pull, diagonal covariance prior, and optional momentum from a BLR/KL objective (OpenReview workshop manuscript 2026). The present manuscript no longer implies canonical quadratic regularization as a general method novelty. It limits its claimed distinction to the stated canonical Ising objective and the specific barrier/bridge guarantees; full parameterization equivalence is unclassified. Dhanakshirur et al. already address verifier-risk/CE mismatch under different support/entropy assumptions. Human reviewer still unavailable; this AI literature check is not certification.

New targeted review request: C1-b.3 now explicitly defines `rho_targ = max_y Pr_{Omega~pi_Omega}(y in S_m^(Omega))`. Please check that (i) the reversed hybrids have identical prefix/query marginals under the stated seed/side-information independence; (ii) averaging the null-world hit term gives this prior envelope, and (iii) the deterministic-verifier Gini identity and its bound by mutual information are correct. The earlier notation `P_omega(y in S_m^(omega))` was ambiguous and has been removed from the theorem and proof.

### Sharpened necessary regularization constant (new 2026-11-28)

`asymptotic_obstruction.tex`, Corollary `cor:floor_scaling`, now sharpens the older Cauchy--Schwarz constant. For fixed `alpha_0` and endpoint exponent `C`, any population schedule with `alpha_t>=alpha_0`, penalty floor `lambda_t>=ell_n`, and a hit of mass `>=n^{-C}` for every sufficiently large even n must satisfy
`limsup ell_n sqrt(log n) <= 4 s_{alpha_0} sqrt(C)`, where `s_alpha=phi(Phi^{-1}(alpha))/alpha`.
The proof chooses a fixed `c>C` barrier along a subsequence and uses the uniform dilute quantile gain plus invariant-interval monotonicity. Please audit the limsup/subsequence quantifiers, strict endpoint margin, monotonicity in alpha/lambda, and matching with `prop:critical_rescue_scale`. The equality case remains open. This is a population statement, not an empirical-path lower bound.
The proof also records the equivalent finite-barrier asymptotic `sqrt(log n) Lambda_n(b_n, alpha_0) -> 4 s_{alpha_0} sqrt(c)` at `b_n=0.5 log[n/(c log n)]`. Please check this normalization against the exact definition `Lambda_n=n[H-R]/(2b)` and the canonical ridge equation `H=R+2 lambda beta/n`.
Additional C1-b.3 adversarial check: the phrase “initial information is independent of Omega” is now explicitly joint over side information, private seed, feature map and initial query mechanism. Please check that the proof really uses this joint condition (or the stronger per-history query-kernel condition). Marginal independence is insufficient: for uniform n-bit Omega and independent A, the components A and B=A xor Omega are each marginally independent of Omega but jointly reveal it, permitting a one-query hit with constant feedback.


### Fresh source-level check of asymptotic quantifiers and information access (2026-11-28)
Please verify against the exact source the fixed-floor invariant-barrier quantifiers, the limsup-to-subsequence strict margin in `cor:floor_scaling`, and the `4 s_alpha sqrt(c)` versus `ell_n sqrt(log n)` normalization. For the Poisson bridge, check both tail ranges, the `k^2`-weighted normalization error, the `1/alpha` Wasserstein control of fractional lower-tail means, and that only per-round deterministic barriers (not summed stochastic approximation errors) are used. For `prop:critical_rescue_scale`, verify the choice `c in (max{c*,C/2},C)`, strict drift in both ranges, and forward invariance after crossing. Also independently check that the positive empirical theorem's supplied task-dependent weak energy rankings are precisely the stated feedback; it uses more information than the one-bit comparison. Its warm stopping rule is gauge-independent, and no planted sign/terminal hit is supplied. The metadata/prior-art comparisons have not been refreshed from online records in this pass.


### C5 interval certificate implementation correction (2026-11-28)
The C5 checker now encloses the rational shell exponent itself via directed interval multiplication/division before applying monotone `exp`; previous code rounded that exponent to a point and therefore did not formally enclose the exact input, despite the large displayed margins. The n=200 inequalities were re-run and retain the same bounds. Please independently audit this corrected arithmetic path, Decimal.exp enclosure, the analytic derivative bound over each grid cell, and the ladder verification. The result is still a finite-n certificate only, not a uniform asymptotic climb theorem.


### New matched-data proposition requiring independent review (2026-11-28)
Audit `thm:matched_one_step` line by line. Both algorithms use the same uniform proposal stream, one-bit verifier, and accepted-sample prefix; the empirical M-projection receives the larger batch `n^2(log n)^4`, while structured recovery uses an `O(n^2 log n)` prefix. Check that the population penalized projection is forced by symmetry to the scalar CW family; `r_q<=60/sqrt(D_n)`; `r_n(1.1/n)` has a strictly positive limit; and therefore `beta_q<1.1` uniformly for all `lambda_n>=lambda_0`. Verify the feature-mean mean-square bound, the `1/log n` Markov threshold, the C5 strong-convexity Lipschitz constant, and the event-mass density-ratio bound with feature diameter `O(n)`. Check that the two algorithms' proposal caps can be nested in one stream and that the terminal-hit probability is negligible. The result is one-step only; it must not be extended to multi-round empirical failure without a new proof. This is an AI-produced argument, not an independent researcher review.

Operational clarification: `thm:matched_one_step` now specifies the finite common raw-proposal cap `N_n=120M_n`; its projection guarantee includes the `e^{-M_n/4}` acceptance-cap failure term. Audit the Chernoff bound and verify the structural learner's shorter raw cap nests in this common stream for large n.

### New targeted review request: fixed-bit saturation versus staged regularization (2026-11-28)

Please audit `fixed_verifier_saturation.tex`, especially `prop:fixed_verifier_saturation` and the finite-size certificate, alongside `good_rescue.tex` and `full_sample_schedule.tex`:

1. Verify that conditioning on `A={S^2>n}` makes `H_A(beta)` monotone; that `p_beta(A^c)` is exponentially small at `b0=1.1`; and that the range bound yields `H_A(beta)-R_n(beta)<=4e^{-rho n}` on the ordered strip.
2. Check the uniform positive lower bound on `R_n'` over `[1.1,2.2]`, the mean-value comparison before inversion, and the induction for all adaptive `lambda_t>=0` through `exp(a n)` rounds. This proposition is population-only; do not infer an empirical stochastic lower bound.
3. For the positive staged theorem, verify the fixed-parameter order in the dilute Poisson lemma, the uniform penalty envelope, bridge constants, and the warm-mode derivative/branch argument. Confirm that the theorem's weak rankings of both planted block energies are strictly richer feedback than the one-bit verifier; the two results are different protocols.
4. Check the polynomial *proposal-count* transfer and its exact/certified-oracle assumptions. It gives no polynomial arithmetic-time guarantee and no explicit global `n_0`.

Current internal review found no counterexample in these arguments, but this is not independent researcher review. Same-one-bit multi-round empirical success or impossibility, the equality case at the critical penalty scale, and exhaustive theorem-priority review remain open. No fresh external literature lookup was made in this pass, consistent with the user's local-only instruction.

### Corollary added: polynomial-round obstruction under fixed one-bit feedback (2026-11-28)

The revised manuscript now states `cor:fixed_bit_no_poly_rounds`: any polynomial horizon is eventually shorter than the proven `exp(a n)` saturation time, so every nonnegative size- and round-dependent penalty schedule leaves the exact population endpoint mass `o(n^-C)` for every fixed `C`. Please check that the quantifier transfer from the proposition is written correctly. The conclusion remains population-only and does not settle empirical multi-round symmetry breaking. The source was regenerated from the restored Desktop original and compiled successfully; this is document-build evidence, not proof certification.

### Target-dependent information audit: structured recovery (2026-11-28)

The theorem statement now says the terminal verifier is not queried during training. Please check the information flow in both the anchor and spectral estimators: coordinate 1 is a public arbitrary gauge anchor; all labels come from correlations on accepted samples; the spectral sign ambiguity is resolved on a fresh sample split; all quotas and coupling strengths depend only on public parameters. The learner does receive the explicitly target-dependent bit `A(y)=1{E*(y)>0}`; this is a supplied oracle assumption, not an internally discovered signal. Current AI review found no hidden planted signs, energy values or terminal answers in the algorithm. This is not researcher certification.

### Re-audit request: sharp floor and critical rescue constants (2026-11-28)

The current AI pass found the strict-side constants consistent. Please independently verify the limsup-to-fixed-subsequence margin, the endpoint exponent `n^-c(1+o(1))`, the exact normalization `Lambda_n=n[H-R]/(2 beta)`, and the penalty cost `2 lambda beta/n`. For the positive side, check `c in (max(c_*,C/2),C)`, both drift ranges, and forward invariance. The claimed match excludes equality; it gives no explicit uniform `n_0`. The theorem applies to canonical population quantile updates; rescaling features or changing loss normalization changes the effective penalty. No empirical multi-round conclusion follows.

### Targeted Poisson-tail review request (2026-11-28)

Please check the two distinct approximation regimes in the source rather than transferring one lemma's uniformity to the other: fixed `c` and cutoff `log^2 n` for the endpoint barrier; fixed `B,c` and `t in [c log n,B log^2 n]` with cutoff `log^3 n` for rescue. Verify the two tail ranges after `k^j` weights for `j<=2`, the folded central-shell factor, relative endpoint error from normalization, and fractional-quantile transfer via `W_1/alpha`. No claim is made for growing `B,c`, vanishing lower `c`, or ordered temperatures. The present AI pass found no counterexample; independent human review remains required.

Latest proof-text additions to check in `good_rescue.tex`: the lower-`alpha` variational functional is maximized by the full-below/fractional-at-cutoff rule, and its difference across laws is bounded by `alpha^-1 W_1 <= alpha^-1 sum_k k|P(k)-Q(k)|`. In `warm_energy_stability.tex`, the central-shell exponent is now explicitly bounded using `m_{b_n}^2~3 log(n)/sqrt(n)`, hence `n m_beta^4>=c log^2(n)`. These statements were added after earlier review notes; verify their exact current source versions.

### Targeted review request: empirical product-quantile transfer (2026-11-28)

Please verify the pointwise nesting identity for fractional weights, the product inequality `|b_u b_v-a_u a_v|<=|b_u-a_u|+|b_v-a_v|`, the population factorization/normalizer, and the normalized-moment error bound excluding zero empirical mass. No independence of selected observations is assumed. Separately check that the full theorem actually satisfies the tracking theorem's inverse-polynomial cutoff-shell margins and polynomial products of the true quantile Jacobians; frozen-filter Jacobians are insufficient. The result requires supplied tied weak rankings and exact/certified oracles and must not be conflated with the one-bit comparison.

### Targeted review request: ordered warm Jacobian products and W14

Please check the full four-mode accounting along the actual population quantile map, especially: (i) telescoping of linear-standard/pair-residual modes; (ii) summability of the linear-trivial and pair-standard excesses; (iii) the convex-residual sign-change argument in `lem:convex_birth`; (iv) the folded birth-rate correction at the last shells and its uniform `n^C exp(-c log^2 n)` tail; and (v) the quadratic-hinge covariance expansion using only fourth moments. Verify that nearby tied branches remain within the stated inverse-polynomial tube and that the ideal critical-to-ordered tracking error meets its initial-tube requirement. Frozen-filter Jacobians do not verify this theorem. AI review found no counterexample; independent researcher review is still needed.

### Reversed-hybrid private-randomness clarification (2026-11-28)

The current source now defines the hybrid laws on transcripts augmented by the complete initial state `Xi`, including the private random tape. The query-kernel assumption is conditional on `Xi` and history; the telescope is performed before averaging over `Xi`. This is needed because marginalizing a persistent seed can make the suffix kernel given the transcript differ across adjacent hybrids. Please verify the augmented transcript TV identity, the conditional prefix law, and the prior-envelope average. This clarifies proof scope; it does not weaken the theorem's prohibition on target-correlated initial information or Omega-dependent query kernels.

### Reversed-hybrid channel factorization repair (2026-11-28)

The C1-b.3 statement now requires the oracle response law conditional on the complete pre-query state `Xi`, the observable history, the query, and `Omega=omega` to equal `Q_omega(.|y)`. This excludes shared random coins between a policy's preloaded seed and oracle noise; without it the marginal channel statement alone does not justify the claimed augmented-transcript conditional-TV identity. The proof conditions on `Xi`, uses the common query/suffix kernels across adjacent hybrids, and then averages the bounded conditional TV over `Xi`. Please audit this formalization and whether the intended oracle model permits such shared randomness. No independent researcher has reviewed it.

### C4.3-a chain-rule history notation repair (2026-11-28)

The full-trajectory information proof now explicitly defines `H_{j-1}=(Y_1,R_1,...,Y_{j-1},R_{j-1})`, with `H_0` empty, before applying the chain rule. This prevents accidentally conditioning the query-information term on the current query itself; the query term vanishes because the query kernel given `(Xi,H_{j-1})` is independent of `Omega`. Please verify this expansion and that the response entropy bound uses the terminal-null response marginal `H_0(R_j)`. This repair was found by AI source audit and is not independent certification.

### Matched-information bridge status

The fixed-bit population projection loop has a polynomial-round obstruction for every nonnegative penalty schedule. A new empirical negative result now covers every fixed polynomial horizon when the positive stage ridge is constrained to `[n^{-K},2n^{-K}]`, with `K=240+2A_0` for horizon `T<=n^{A_0}`, polynomial proposal budgets, and exact sampling/fitting oracles. A separate same-bit structured update still succeeds in one estimation/construction step; the positive multiround bridge theorem still uses richer weak rankings of both block energies. Please do not cite that richer-feedback theorem as a same-feedback solution. The unresolved bridge is now the behavior of empirical projection under general inverse-polynomial stage schedules, together with any matched one-bit multiround success result. This partial theorem is AI-derived and requires independent researcher review.

### New audit request: polynomially vanishing ridge, one-step matched stream

Please check `cor:matched_vanishing_ridge` in `structured_recovery.tex` against its proof: the population scalar fit bound uniformly over `lambda_n>=0`; feature-mean MSE `d_n/M_n`; Markov exponent with `M_n=n^(2+2a+eta)`; strong-convexity factor `1/(2 lambda_n)`; `O(n)` log-density-ratio distortion; and the nested raw cap and no-terminal-hit union bound. The claim is only one-step for each fixed `a,eta`; it must not be promoted to multi-round same-bit failure or success. This extension is AI-derived and requires an uninvolved researcher review.

The AI re-audit of the polynomially vanishing-ridge corollary found no counterexample under its stated assumptions. In particular, the canonical per-coordinate KKT equation has no extra feature-count factor; accepted observations from the infinite proposal stream are iid after rejection; cap failure is handled separately; and the log-density ratio bound follows from the range of the natural-parameter increment. Please independently verify these details. The argument does not cover iterative noise accumulation.

### New review request: local-curvature MLE stability at tiny ridge

Audit `cor:matched_tiny_ridge` and its integrated version. Check that the accepted-law moment bound places its full-feature unregularized projection at `beta<.99`; the gauge-invariant feature covariance lower bound `c/n` follows from conditioning on each spin and taking the largest coefficient row; the global third-cumulant bound is `O(n^3)`; the local ball radius `c n^-4` preserves curvature; and boundary growth plus convexity localizes the global empirical minimizer. Check the `n^13` mean-error/Markov exponents, the `lambda_n<=n^-6` gradient term, and the shared proposal cap. The theorem is only one update. The AI audit caught and corrected an overbroad phrase: it covers ridge at most `n^-6`, not a sequence below every inverse-polynomial envelope. Independent researcher review is required.

### Multiround empirical bridge: do not rely on eventual rare batches

The fixed-even-batch endpoint repetition proves only almost-sure eventual occurrence at each fixed `n`; the displayed lower bound on its per-round probability is super-small and supplies no polynomial budget. A promising next proof target is a same-bit fixed-event tracking theorem using conditional covariance Jacobians. Unlike empirical quantiles, the fixed verifier has no moving cutoff or tie margin, but one must still prove polynomial contiguous Jacobian products through the critical and ordered regimes, including stage-dependent small ridge. This remains unresolved.

### New conditional bridge theorem: fixed-event cumulative acceptance

Please audit `cor:fixed_verifier_cumulative_tracking`: prove `Cov(phi|A) <= Cov(phi)/alpha`; check the exact mode factor `[alpha_t(1+2 lambda_t/sigma_{t+1,i})]^-1` and covariance telescoping; verify compatibility with the prescribed fixed-event rejection sampler and `prop:long_tracking`. For the unregularized planted-bit path, `prop:fixed_bit_unregularized_rejection_sum` now proves cumulative rejection `O(log n)` through the transient by telescoping the scalar moment `R_t`. The new polynomial-horizon empirical corollary transfers this to positive penalties in `[n^{-K},2n^{-K}]` by perturbation. Please audit that telescope and the perturbation argument separately; arbitrary stage schedules remain uncovered. This is AI-produced and requires independent review.

Please recheck the central-shell partition-function lower bounds in the revised C3.2 survival proof and the C4.2/Theorem 6.2 endpoint-mass proof. The revised denominator uses `binom(n,floor(n/2)) >= 2^n/(n+1)` and a central-shell energy factor at least one, so no constant factor is lost. For the C4.2 endpoint estimate, verify the target has two states and inspect the explicit treatment of negative-beta iterates. Confirm that no monotonicity of target mass in trap energy is assumed without target/trap alignment.

## Focused adversarial recheck — scale boundary and matched recovery (2026-11-28)

Please independently audit the latest exact versions of `thm:fixed_floor_obstruction`, `cor:floor_scaling`, `lem:dilute_quantile_gain`, `prop:critical_rescue_scale`, and the matched one-step recovery/projection theorems. The internal recheck found no counterexample under the stated canonical hypotheses. In particular, confirm: the success-for-all-large-even-n quantifier in the limsup contradiction; normalization of `Lambda_n` and the ridge KKT term; strict margins on both sides of `c_*`; forward invariance after crossing; the fixed-`B,c` Poisson range and weighted-moment error powers; and that endpoint relative error does not rely on absolute TV.

Audit the information comparison separately. The rank-one structured update uses the supplied bit `A(y)=1{E*(y)>0}`, proposal coordinates, and a public anchor only; it does not inspect planted signs, numerical planted energies, or terminal hits. The same-stream one-step projection theorem receives the same bit. The multiround two-block bridge theorem instead receives weak rankings of both block energies, knows the block partition, and assumes exact/certified sampling and fitting. It is not a matched one-bit multiround theorem. Please also check canonical ridge conversion under feature rescaling, summed loss, and dimension-averaged loss.

The internal pass found no counterexample, but equality at `C=c_*`, explicit global `n0`, empirical multiround behavior under the same one-bit feedback, complete priority clearance, and human review remain open. Record the reviewing researcher's identity, date, exact file versions, and objections; an AI review does not satisfy this request.

### New partial theorem for the empirical bridge audit

Please review `cor:fixed_bit_log_horizon_empirical` in `commuting_tracking.tex`: verify that the fixed-verifier population bound keeps beta in `[0,1.2]`; the covariance floor lemma applies uniformly at row interaction width 1.2; the fixed event and full covariance matrices share one eigenbasis; alpha remains at least `1/60`; and the tracking theorem's polynomial proposal budgets work for `T=O(log n)` and `lambda_t>=n^-b`. Check the `n^-2` parameter accuracy transfers an exponential endpoint bound through the `O(n)` feature diameter. This is a new AI-derived partial result, not independent certification. It covers logarithmically many empirical rounds only and does not prove same-bit multiround bridge survival.

### Adversarial recheck of the fixed-bit empirical tracking corollary

Please audit the latest `cor:fixed_bit_log_horizon_empirical` and its exact oracle language. Verify the uniform beta cap from Proposition `prop:fixed_verifier_saturation`, alpha floor, covariance floor at interaction width 6/5, common eigenbasis for accepted and unconditional covariances, and density-ratio transfer at n^-2 accuracy. Confirm that the polynomial proposal claim relies on exact model sampling and exact regularized fitting oracles and makes no arithmetic-time claim. The statement covers only O(log n) rounds and ridge floors lambda_t>=n^-b; it does not establish arbitrary polynomial-horizon tracking. A fresh AI source audit found no counterexample under the stated assumptions; unaffiliated researcher review is still required.

### New polynomial-horizon same-bit empirical obstruction (2026-11-28)

Please independently audit `prop:fixed_bit_unregularized_rejection_sum` and `cor:fixed_bit_tiny_stage_ridge_poly_empirical` in `commuting_tracking.tex`. The new population identity is `R_{t+1}-R_t=((1-alpha_t)/alpha_t)(R_t-H_{A^c})`, with `H_{A^c}<=0`; it gives `1-alpha_t<=min{1,R_{t+1}/R_t-1}<=log_2(R_{t+1}/R_t)`. The initial moment lower bound uses `E(S^2-n)^2=2n(n-1)`, an `O(n^4)` fourth-moment upper bound, interpolation, and `R_1>=c/n`. Please verify all normalizations and the telescoping indices.

The empirical corollary additionally claims that schedules `lambda_{n,t} in [n^{-K},2n^{-K}]`, `K=240+2A_0`, stay within `n^{-A_0-120}` of the zero-ridge population path for `T<=n^{A_0}`. Its stated bookkeeping uses a contiguous zero-ridge Jacobian-product bound `n^{100}`, local second derivative `n^{14}`, and ridge forcing `O(n^{2-K})`, then transfers the `O(log n)` rejection sum and invokes the existing fixed-event tracking theorem. High-priority audit points: the local IFT branch is the global M-projection; covariance remains bounded below in the asymmetric tube via density-ratio comparison; the `n^{14}` second-derivative exponent covers all terms; and the empirical theorem's exact-oracle/proposal assumptions are unchanged. This is an AI-derived result, not independent certification; please record objections before relying on it.

### New polynomial-horizon same-bit empirical obstruction (2026-11-28)

Please independently audit `prop:fixed_bit_unregularized_rejection_sum` and `cor:fixed_bit_tiny_stage_ridge_poly_empirical` in `commuting_tracking.tex`. The population identity is `R_{t+1}-R_t=((1-alpha_t)/alpha_t)(R_t-H_{A^c})`, with `H_{A^c}<=0`; it yields `1-alpha_t<=min{1,R_{t+1}/R_t-1}<=log_2(R_{t+1}/R_t)`. The initial moment lower bound uses `E(S^2-n)^2=2n(n-1)`, an `O(n^4)` fourth-moment upper bound, interpolation, and `R_1>=c/n`. Verify normalizations and telescoping indices.

The empirical corollary claims that for `T<=n^{A_0}`, positive stage schedules `lambda_{n,t} in [n^{-K},2n^{-K}]`, with `K=240+2A_0`, stay within `n^{-A_0-120}` of the zero-ridge population path. The bookkeeping uses contiguous zero-ridge Jacobian products `n^100`, local second derivative `n^14`, and ridge forcing `O(n^{2-K})`; it transfers the `O(log n)` rejection sum and applies the fixed-event tracking theorem. High-priority audit points: the local IFT branch is the global M-projection; covariance remains bounded below in the asymmetric tube by density-ratio comparison; the `n^14` second-derivative exponent covers all terms; and exact-oracle/proposal assumptions are unchanged. This is AI-derived, not independent certification.

### Typesetting correction during adversarial audit (2026-11-28)

A source inspection caught three doubled-backslash `\\varepsilon` tokens in the polynomial-horizon corollary's remainder estimate. They were corrected to `\varepsilon`. The source was regenerated, Tectonic compiled successfully, and the proof page was rendered and visually checked. This was a TeX source defect, not a mathematical counterexample.

Second-pass local-map audit: the proof now states why the implicit-function critical point is the global unregularized M-projection (convex objective) and why the positive-ridge branch is the unique global fit (strict convexity). It also differentiates the branch with respect to lambda to justify `O(n^2 lambda)`, and specifies that the `O(n^4)` map derivative keeps the image inside the density-ratio covariance tube. Please independently verify this local continuation argument and the operator-norm cumulant estimates; current status remains AI-only.

### Superseded candidate: vanishing-floor expanding cycle

The vanishing-floor variant was replaced by the fixed positive floor below. Its old numeric claims and finite-shell values are historical only and are not the current proposition.

### Review request: analytic nonmonotone expanding cycle

Please audit current Proposition `prop:fixed_bit_expanding_cycle` in `commuting_tracking.tex`, `fixed_bit_expanding_cycle.py`, and `certify_gaussian_floor_cycle.py`. It uses two warm penalties fixed at `lambda_w=0.01`, then the deterministic public shell-sum reset penalty `lambda_{r,n}=n[H_A(beta_2)-R_n(.85)]/(2*.85)`. The limiting temperatures are `.85 -> .8934459709707 -> .9198781319168 -> .85`; reset ridge tends to `5.47003992484`. The pair-trivial factors are enclosed by the JSON certificate and their product lies in `(1.15928265643998216,1.15928265647130534)`. Verify: (i) canonical scalar normalization including the warm penalty term `2 lambda_w beta'` in the limiting root equation; (ii) pair-trivial eigenvalue `D_n Var(X)` and denominator `D_n Var_p(X)+2 lambda`; (iii) subcritical Curie--Weiss/W1 convergence transfers truncated moments through `S^2>n` using fourth-moment uniform integrability and the null Gaussian boundary; (iv) reset positivity and exact cycle closure; and (v) the directed interval certificate. The theorem gives eventual finite-even-n expansion by convergence, with no explicit finite-n threshold. The endpoint exponential bound is inherited from the fixed-verifier population obstruction. This is linearized population instability only; it does not prove empirical escape or a monotone-decreasing-schedule failure. AI-derived; unaffiliated researcher review remains outstanding.
Additional proof check: confirm the symmetry reduction is justified at the full-feature level. The proof uses positivity of all three stage penalties, strict convexity/uniqueness, and equivariance under the gauge-fixed global-sign and coordinate-permutation symmetries to conclude the unique minimizer lies in the scalar Curie--Weiss subfamily. Verify that these symmetries preserve both the fixed event and the canonical ridge norm.

### Focused review target: headline negative/positive pair

The latest local adversarial read found no counterexample under the exact hypotheses in `asymptotic_obstruction.tex` and `structured_recovery.tex`. Please independently try to falsify: (1) the fixed-`c` Poisson shell expansion and weighted tail bounds, including the central-shell factor and the passage from an invariant barrier to all-round uniformity; (2) the canonical unscaled pair-coordinate KKT ridge term `2 lambda beta/n`, and how it changes under summed/averaged loss or feature rescaling; (3) the population and empirical quantifiers in `cor:matched_vanishing_ridge` and `cor:matched_tiny_ridge`; (4) whether accepted examples remain iid after separating infinite-stream analysis from the finite raw proposal cap; and (5) whether the positive structured rule accesses only the supplied bit, coordinates, public anchor/model class, and no target signs, numeric energy, terminal hit, or terminal verifier. Distinguish a valid algorithm using an explicitly supplied informative verifier from a same-information claim. This AI pass is provisional; independent researcher review has not occurred.

### Additional focused review request: three proof seams

1. For `lem:c1_equiv` / boundary Pythagorean uniqueness, verify the exposed-face support reduction, strict positivity of the KL minimizer on every face state, rank-deficient multiplier argument, exact identity, and its passage through every closure point of finite KL. In particular, use the Pythagorean identity to show `D(p*||p_theta_k)` stays bounded before ruling out a missing face state.
2. For `thm:c1b3` / reversed-hybrid TV, verify the complete augmented prefix/suffix kernels and the prior/query product law. The theorem assumes Xi is jointly independent of Omega and the oracle response is conditionally `Q_omega(.|y)` even given Xi; this rules out shared seed/noise randomness. Assess whether this is the intended oracle model.
3. For `thm:c42` / HS-CW lock-in, verify that the log-partition is defined for all real beta, the DV inequality applies for negative beta, and convexity makes `f(beta+1/4)-f(beta)` nondecreasing globally. HS is only invoked at positive arguments below one. Check separately the KKT lower bound on negative outputs and endpoint partition estimate.

The current internal audit found no counterexample under these exact hypotheses. Human researcher certification remains outstanding.

### New combined one-step ridge-scale corollary

Please check `cor:matched_all_positive_ridge` in `structured_recovery.tex`. It combines `cor:matched_tiny_ridge` on `0<lambda_n<=n^-6` with `cor:matched_vanishing_ridge` at `(a,eta)=(6,1)` on `lambda_n>n^-6`, using a common cap of `120 ceil(n^15)` raw proposals and the structured estimator's `O(n^2 log n)` accepted prefix. Verify the probability union bound, the common-stream nesting, and that its wording asserts failure at this particular polynomial budget rather than at every polynomial budget. It is one-step only and should not be read as a multiround impossibility theorem.

### Focused recheck: fixed-floor obstruction and structured recovery (2026-11-29)

Please independently reconstruct `thm:fixed_floor_obstruction`, `cor:same_verifier`, `thm:structured_recovery`, and `thm:matched_one_step` from their current fragments. For the quantile map, check continuity and monotonicity when the fractional boundary-tie acceptance changes with `beta`: the proof should use monotone-likelihood-ratio quantile coupling, not a derivative formula that treats the selected event as fixed. Check the inclusive `alpha=1` case separately. Then verify the fixed-`c=C+1` Poisson error/tail scope, adaptive schedule quantifier, positive canonical ridge KKT coefficient, and exact feature/loss scaling. For recovery, check the fourth-moment count, constant acceptance and pair signal, accepted-prefix iid law without conditioning on finite-cap success, terminal no-hit union bound, and the energy-gap/output-mass calculation for every `0<epsilon<1`. Finally confirm the exact information boundary: both algorithms receive the supplied target-dependent membership bit and public rank-one prior; the positive rule additionally converts anchor correlations into couplings, and neither gets planted signs, numerical energy, or a terminal hit. This supports only a model-specific comparison of update rules. It is not an information-theoretic lower bound or a multiround empirical result. Prior-art and full bibliography checks remain unrefreshed under the no-browser constraint, and independent researcher review is still required.

### Focused adversarial review request: full empirical bridge theorem

Please independently audit `thm:full_sample_schedule` and its complete dependency chain (`cor:population_uniform_success`, `prop:critical_access`, `prop:ordered_good_tracking`, `lem:trap_warm_stability`, `thm:cutoff_free_rescue`, and `cor:product_quantile_tracking`). In particular:

1. Check that the supplied feedback is exactly the weak order, including ties, of both marginal planted energies, and that the proof never uses planted signs, numerical energies, or the terminal verifier before final output. The known block partition and exact/certified oracle assumptions must remain explicit.
2. Verify the deterministic warm stopping time is gauge-independent and that the two-block product weights have normalizer bounded away from zero; empirical selected observations are dependent, so concentration must apply to the original batch and exclude zero normalizer.
3. Audit the branch-extension argument at quantile ties, especially the trivial-pair energy mode and the use of the convex-birth lower-tail covariance estimate. Check the five trap derivative-mode limits and the uniform strict contraction throughout `[0, 3/10]`.
4. Check that the weighted mode products cover the entire long good-block warm segment, that the warm output is within the inverse-polynomial tube required by rescue, and that the `n^{-R}` parameter error transfers bridge and target probabilities with the claimed exponents.
5. For the local rejection sampler, verify the reference law is computable from current fitted coefficients without planted signs, the exponential correction samples exactly from `p_theta`, and the `e^{-2B}` acceptance lower bound applies throughout the tracking tube. For approximate samplers, require the stated conditional-on-history TV guarantee, not only marginal closeness.

The internal reread found no counterexample under these hypotheses. This theorem uses richer ranking feedback than the one-bit matched comparison, and it counts proposals rather than arithmetic time. AI review is not independent certification; record the exact bundle manifest, theorem versions, findings, and any counterexample in a separate human review.

### New review target: modewise ridge condition for long-horizon tracking

Please audit `cor:modewise_ridge_tracking` in `commuting_tracking.tex`. Check the fixed-event inequality `Q_t <= C_t/alpha_t`, the conversion of `2 lambda_t >= (alpha_t^{-1}-1) sigma_{t+1,i}` into a telescoping Jacobian-product bound, and that the covariance exponent `B` is the same one used for the lower/upper eigenvalue and ridge-floor assumptions inherited from `prop:long_tracking`. Confirm the conclusion is only empirical tracking of a prescribed population path; it gives no target-growth or bridge-survival guarantee. This is a trajectory-dependent sufficient condition, not a necessary schedule threshold, and remains AI-derived pending independent review.

Check also the stated conservative specialization `lambda_t >= max{n^{-B}, (alpha_0^{-1}-1)n^B/2}` under `sigma_{t,i}<=n^B` and `alpha_t>=alpha_0`; verify that it satisfies the modewise floor and is explicitly not claimed to preserve population progress.

Also audit `cor:modewise_bridge_transfer`, which composes that tracking result with population mass margins. Verify the eventwise density-ratio bound from parameter accuracy, the choice `R>B+1`, and the quantifier that any requested final exponent `C>C_0` follows from a population target mass `n^{-C_0}`. It is a conditional composition theorem: it does not prove that a trajectory meeting the modewise ridge floor also meets the population target/bridge margins.

### C3.1 denominator audit

The generated revision now assumes `p_0(B)>0` wherever C3.1 divides by `p_0(B)` or claims strict prior inversion. Its zero-KL boundary case is separated from the positive-KL threshold, avoiding division by zero. Please verify this statement edit and check whether any other cited ratio or inversion elsewhere silently permits a zero-mass event.

### Critical-scale product rescue bridge

Please audit the generalized `cor:cutoff_free_product_rescue` in `cutoff_free_rescue.tex`. It now allows a per-instance fixed positive penalty `lambda_n` with `n^{-B}<=lambda_n<=n^B` over `O(log n)` rescue rounds, so it can actually be applied to `lambda_n=kappa/sqrt(log n)` in `critical_rescue_scale.tex`. Check that the one-block cutoff-free theorem's polynomial derivative/Hessian bounds remain uniform over this range, the direct-sum weighted norm handles product weights, and the statement only transfers population margins for the specified ideal path. In particular, verify bridge survival using the separate any-nonnegative-penalty population result; the tracking corollary itself does not create those margins.

### Bibliography review request: two 2026 curriculum records and full-list audit

Please compare all 33 bibliography items directly with authoritative primary records, checking author order/initials, exact titles, version-specific wording, and venue/year. Two entries require immediate resolution: `rajaraman2026selfcurriculum` (arXiv:2603.18325) lists the Foster coauthor as `D. J. Foster`, while `rajaraman2026coverage` (arXiv:2606.27721) lists `D. Foster`. The local bundle contains no source copies or author metadata capable of resolving whether this is a genuine author-string variation or a bibliography typo; do not infer the correction from the shared author group. Earlier theorem-level comparisons of these works are historical notes, not a substitute for checking their author records. Also assess priority for the exact canonical-Ising obstruction, the matched same-verifier comparison, and the staged polynomial-proposal bridge; distinguish direct theorem subsumption from general methodological overlap. Browser use was excluded in the current local-only audit, so this review item is open.

### Zero-ridge attainment seam for fixed-bit saturation

A recent proof edit makes the `lambda=0` case explicit. Independently verify that the conditional law `p_beta(.|A=1)` has zero gauged first moments and one common gauged pair moment `H_A(beta)`, with `0<H_A(beta)<1` because both endpoint and one-defect shells have positive accepted mass. Verify that `R_n` maps `[0,infinity)` strictly increasingly onto `[0,1)`, so a finite CW parameter matches all canonical moments. Finally check that the degree-one/two Walsh features are linearly independent modulo constants under the uniform full-support base, making the log partition strictly convex and the moment-matching law the unique attained full-family M-projection. This is necessary because the saturation proposition allows a zero penalty; symmetry alone would not establish existence of the unregularized minimizer.

### Packet/version alignment note (2026-11-28)

`external_review_packet.md` has been updated with the latest `good_rescue`, `warm_energy_stability`, zero-ridge attainment, C5 certificate, and bibliography items. Reviewers should use `audited_revision.tex` plus the individual source fragments in the bundled current revision; earlier notes in the packet are historical where they conflict with this addendum. The bundle manifest pins each included file by SHA-256. No researcher has reviewed the current bundle.

### Addendum: critical-scale rescue quantifiers

Please verify that `prop:critical_rescue_scale` now explicitly quantifies fixed `B>0`, fixed `C>c_*`, and `gamma>2 sqrt(B)/s_alpha`, and that its `n_0` dependence is compatible with all uniform Poisson/moment estimates. In particular, do not extend the result to `B=B_n` growing with n or to equality at the exponent/time thresholds. An AI adversarial pass found this missing quantifier and no substantive counterexample under the corrected fixed-parameter reading; independent human proof review is still required.

### Addendum: matched-comparison scope and prose repair

Please verify the corrected final scope sentence in `cor:matched_vanishing_ridge`: its hypothesis is a polynomial lower floor `lambda_n>=n^{-a}` with fixed `a`, so superpolynomially small ridges are covered only by the subsequent tiny-ridge corollary. Also inspect the repaired endpoint-mass sentence in that tiny-ridge proof. An independent AI audit found this scope error and no proof counterexample, including in the fixed-floor barrier, same-stream prefix/cap conditioning, local covariance curvature, and event-mass transfer. Human review remains required.

### C1 boundary, reversed-hybrid, and C4.2 re-audit

Current-source AI reread found no new gap in `lem:c1_equiv`, `thm:c1b3`, or `thm:c42`. For C1 boundary projection, verify face positivity, rank-deficient multiplier handling, the exact Pythagorean identity and the closure argument excluding missing face states. For C1-b.3, the complete pre-query state must be jointly independent of the planted instance; the response kernel conditioned on the entire state/history must equal the stated `Q_omega(.|y)`; this excludes shared response randomness. Terminal-membership labels are harmless to the hit bound only because the null-world coupling is used up to the first hit. For C4.2, verify HS only at positive endpoints and global log-partition convexity for negative iterates, plus the KKT lower bound. No human has verified these proofs.

## Targeted review request: asymptotic obstruction and full sample schedule (2026-11-28)

Please review `focused_theorem_audit_20261128.md` together with the exact current source files. The key independent questions are: (i) does `lem:poisson_barrier` control the endpoint *relative* asymptotic and first two moments with the stated fixed-c error uniformly enough for the invariant-barrier theorem; (ii) is the scalar penalty coefficient exactly the one induced by the manuscript's canonical feature/loss normalization; (iii) can any legal adaptive alpha/lambda schedule leave the barrier from beta_0=0; (iv) do the stated weak rankings with ties suffice to implement the two-block empirical schedule without sign leakage; and (v) do warm/rescue Jacobian products, empirical product-weight normalization, and density-ratio transfer prove the advertised polynomial raw-proposal and bridge bounds? Please also assess whether any cited truncated-distribution, Ising-structure, moment/Chow, cross-entropy/IGO, or RLVR result implies the same theorem under matching feedback, objective, and oracle-cost units.

The current internal AI review found no counterexample, but it is not human certification. The ranking-feedback schedule and the fixed one-bit comparison must be treated as different protocols. No researcher has been contacted.

## Follow-up: sharpened bridge open problem (2026-11-28)

The revised Section 10 now explicitly separates the positive weak-ranking theorem from the fixed-one-bit question. Please check that this separation matches the theorem hypotheses, and focus the unresolved question on empirical symmetry breaking for arbitrary deterministic stage-dependent ridge schedules with polynomial batches, target mass and bridge mass bounded below throughout. The current source has a population obstruction for every nonnegative ridge schedule, plus empirical obstructions only for the stated schedule classes; it does not claim a general empirical impossibility. The PDF open-problem page was visually inspected after compilation.


### Addendum: critical-scale empirical bridge corollary (2026-11-28)

Please independently audit `cor:critical_scale_sample_bridge` in `critical_rescue_scale.tex` (Corollary 7.52 in the generated manuscript). Verify the two-stage inheritance: the warm theorem reaches `n exp(-2 beta_u) <= B(log n)^2` and keeps `beta_v <= 1/2`; the fixed-parameter strict-side rescue proposition reaches exponent `C0` for any `c_*<C0<C`; and the empirical cutoff-free rescue tracker applies to `lambda_n=kappa/sqrt(log n)` with the stated polynomial raw batches. Check that `2 sqrt(1/10)/s_{1/50}<2/3`, including the inserted Mills-bound argument proving `s_{1/50}>1`; and that `2/3<1/(2 ln 2)` gives the bridge window. Finally check exponent slack, the `exp(O(n^{1-R}))` density-ratio transfer for `R>2`, simultaneous bridge survival, and the conditional failure-budget allocation. Confirm the theorem is correctly limited to blockwise weak rankings with ties identified, exact sampling/fitting oracles, and polynomial proposal complexity. This is an AI derivation only; no human review has occurred.


### Addendum: necessary empirical departure corollary (2026-11-28)

Please independently verify `cor:fixed_bit_departure` in `fixed_verifier_saturation.tex`. Check the population saturation proposition first, including that accepted energy is strictly positive and every ridge `lambda_t>=0` therefore produces a nonnegative next temperature. Then audit the shell-Jensen argument in `cor:fixed_bit_departure`: for `k=floor(sqrt(n))`, verify `||phi(x)-E[phi(Y)|d_H(Y,x)=k]||<=4k`, `binom(n,k)>=(n/k)^k`, and the resulting `||hat theta_t||>=(1/16)ln n` for endpoint mass `n^{-C}`. The population parameter norm is below 1, giving the stated `(1/32)ln n` departure pathwise even for history-dependent penalties when compared to the population recursion under the realized schedule. Confirm this is necessary-only, not an escape construction or bridge theorem. This is an internal derivation and still needs independent human review.

### New conditional polynomial-horizon escape obstruction

Please audit `cor:fixed_bit_polynomial_tracking_no_go` in `commuting_tracking.tex`. It composes the fixed-bit population endpoint bound with `prop:long_tracking` under a deterministic polynomial-horizon schedule, polynomial ridge floor, and polynomial contiguous Jacobian products. Check that the fixed-bit path's acceptance floor, polynomial covariance eigenvalue bounds, and common eigenbasis really are automatic from the temperature cap and covariance lemma; the theorem no longer assumes them separately. Verify that the tracker permits the same fixed verifier at each round, that `n^{-2}` parameter accuracy yields the `2/n` eventwise log-density bound, and that the bridge lower margin transfers on the same high-probability event. Its conclusion is conditional: it rules out target success whenever the path remains polynomially trackable, but does not show every decaying schedule has polynomial products or that superpolynomial amplification succeeds. It is AI-derived and needs independent researcher verification.

Please also audit the exact finite-n monotonicity lemma in the final section of `empirical_diffusion_tradeoff_note.md`: for fixed `A={X>0}`, verify that `H_A(beta)` is nondecreasing, that the regularized inverse map decreases with `lambda` on nonnegative inputs, and that induction gives a nondecreasing population beta path for every deterministic nonincreasing ridge schedule. Check the separate pointwise comparison with the zero-ridge path for arbitrary nonnegative ridge schedules. This lemma says nothing about empirical off-axis motion or Jacobian products; confirm the text does not overstate it. Internal AI derivation only.


### Superseding addendum: planted-radial escape boundary (2026-11-29)

Please review the current `cor:fixed_bit_departure` statement in `fixed_verifier_saturation.tex` and generated `audited_revision.tex`. The former total-Euclidean-norm lower bound has been strengthened: if the empirical full-feature model assigns inverse-polynomial mass to either planted endpoint, its parameter must differ from the matched population parameter by at least `(1/(8 sqrt(2))) log n` after projection onto the two-dimensional planted radial space spanned by the planted field vector and planted rank-one pair vector. Verify the exact shell-mean coordinates, the Jensen likelihood-ratio inequality, `||w||^2=(8+o(1))n` for `k=floor(sqrt n)`, and `log binom(n,k)=(1/2+o(1))sqrt(n) log n`; check the endpoint selection and subtraction of the bounded population projection. The conclusion remains necessary-only and does not prove an empirical escape or bridge theorem. AI proof audit only; independent human verification remains outstanding.


### Focused local-curvature review request (2026-11-29)

Please audit the research-note derivation `Transfer of the third-cumulant bound to the symmetric CW point` and the exact Hessian identity `D^2 log det C[T,T] = Cov(||Z||^2,T^2)-2-||E[ZZ^T T]||_F^2` for a unit-Fisher direction. The claimed scope is the exactly symmetric dilute Curie--Weiss law at `t=tau log n`, for one four-vertex residual direction, extended to its permutation residual module by irreducibility. Check: (i) the CW/product-phase-mixture shell density ratio and normalization error `O(log^3 n/n)` on `K<=L log n`; (ii) the relative full-covariance and whitened-mean estimates, including tail requirements; (iii) the product-law block contractions and the event-conditioned bounds `E[|X|||Z||^2]=O(nt)` and `E[|X|||Z||]=O(t)`; and (iv) that whitening, recentering, variance normalization, and discarded tails yield `||G_CW||_F=o(n/sqrt(t))`, so the trace term `(2+o(1))n^2/t` dominates. Please also check the claimed residual-module extension under the permutation representation. This is local curvature evidence only; it does not prove a tube-uniform MLE drift, multiround escape, polynomial proposal success, or bridge preservation. Internal AI re-audit only; independent researcher review is still required.


### Uniform ordered-to-dilute saddle lemma review request (2026-11-29)

Please check the new research-note subsection `Uniform dilute-ordered saddle for the symmetric one-step drift`. It claims a uniform discrete Laplace expansion for the fixed-bit accepted CW law over `4 <= beta <= (1/2) log(n/(tau log n))`, with saddle `x_beta` solving `log((1-x)/x)=2 beta(1-2x)`, factorial moments and beta derivatives through order six, residual covariance `16 x_beta^2(1+o(1))`, radial covariance `8 n x_beta(1+o(1))`, and positive second-order radial drift under `lambda=c n^2/(M log n)`. In particular verify global uniqueness/localization of the selected-basin saddle, differentiated moment remainders uniformly down to `n x_beta=Theta(log n)`, the central rejected-tail estimate, contributions of the other covariance modes, and the regularized MLE remainder for `M=n^K, K>34`. The claim is restricted to the exactly symmetric state and one-step expectation; no multiround empirical success or bridge theorem follows. This subsection is an AI-derived working lemma awaiting independent proof review, not yet part of the main manuscript.


### Population-to-empirical handoff scale review request (2026-11-29)

Please audit the new subsection `A polynomial handoff scale from population warm-up to empirical bias` in `empirical_diffusion_tradeoff_note.md`. It selects `u=n(beta-1)^2` by `(3/4)u=(K-7/4)log n+(7/8)log log n`, using the ordered Landau gap `Delta f=(3/4)(beta-1)^2+O((beta-1)^3)`, to arrange rejected mass `n^{-(K-3/2)}log^{-5/8}`, population drift `n^{1-K}log^{-1/8}`, ridge displacement `n^{1-K}log^{-1}`, and post-handoff second-order bias `n^{1-K}`. Check saddle prefactors, the drift-to-ridge comparison, the dyadic hitting-time exponent `K-3/2+o(1)`, and that the fixed-bit cumulative-rejection tracking corollary applies with the size-dependent ridge floor. This is a polynomial warm-up handoff calculation, not a proof that the subsequent empirical path remains in a nuisance tube or reaches the endpoint with a live bridge.


### Positive-ridge cumulative-rejection extension review request (2026-11-29)

The handoff note now states the exact extension needed to apply polynomial empirical tracking to its positive-ridge warm-up. If `d_t=H_A(beta_t)-R_n(beta_t)`, `gamma_t=2 lambda beta_{t+1}/n`, and `gamma_t<=eta d_t` for fixed `eta<1`, then the scalar recurrence implies `R_{t+1}/R_t >= 1+(1-eta)(1-alpha_t)/alpha_t`, hence cumulative rejection telescopes to `O(log n)`. Please verify this algebra and, separately, the claimed uniform estimate `gamma_t/d_t=o(1)` up to the selected moving-critical handoff. The first implication is exact under its premise; the latter is still an asymptotic shell estimate requiring proof.


### Uniform ridge-payment/gap comparison review request (2026-11-29)

The handoff note now claims `inf_{0<=beta<=beta_h} d(beta) >= c_K n^(1-K)(log n)^(-1/8)`, where `d=H_A-R_n`, by combining fixed-subcritical `Theta(1/n)`, moving-subcritical `Theta(1/(n sqrt(epsilon)))`, critical `Theta(n^-3/4)`, and moving-ordered `Theta(epsilon^(3/2)e^{-3n epsilon^2/4})` estimates. Check this entire regime cover, especially the lower bound and monotonicity in the moving-ordered interval with the selected `u_n`, and all saddle prefactors. If valid, the population cap `beta_{t+1}<=6/5` gives `sup gamma/d=O((log n)^(-7/8))` for `lambda=c n^(2-K)/log n`, which licenses the exact positive-ridge rejection telescope and polynomial tracking warm-up. If any estimate only has pointwise or nonuniform `o(1)`, the handoff argument is not yet justified.


### Score-gap regime table review request (2026-11-29)

The handoff note now exposes the identity `d=H_A-R_n=R_n'(xi)(F_0(beta)-beta)` and separates the four proposed scales: fixed subcritical `(1/n)`, moving subcritical `1/(n sqrt(epsilon))`, bounded critical `n^-3/4`, and moving ordered `epsilon^(3/2)e^(-3n epsilon^2/4)`. Please verify the derivative `R'_n=sigma_pair-rad/n`, that the mean-value point `xi` stays in the stated window, and that the moving-ordered increment is decreasing up to the handoff. The claimed global minimum and `gamma/d=O(log^-7/8)` rely on uniform constants across overlaps of these four regimes; pointwise asymptotics alone do not suffice.


### Mean-value interval check for the score-gap table (2026-11-29)

The gap table now labels `R'_n` on the full mean-value interval between `beta` and `F_0(beta)`, not only at the fitted endpoint. The note explains why the increments stay inside each moving window and why the fixed-subcritical fit image remains subcritical. Please verify these claims; in particular check the limiting fit map stays in a compact subset of `(0,1)` for each fixed subcritical input interval.


### Direct score-gap lower bound review request (2026-11-29)

The handoff note now uses the exact mixture identity `d=(1-alpha)/alpha (R-H_{A^c})` to lower-bound the selection gap directly in the moving ordered handoff window. Check the central-shell estimate `1-alpha=Theta(sqrt(epsilon) exp[-3n epsilon^2/4])` for `U_0<=u=n epsilon^2<=C_K log n`, the energy gap `R-H_{A^c}>=c epsilon`, and the resulting lower bound `d>=c epsilon^(3/2)exp[-3n epsilon^2/4]`. The large-`u` saddle constants may depend on fixed `U_0`; the bounded critical region must be covered separately by the quartic limit. In particular, do not use `R=3epsilon(1+o(1))` uniformly down to fixed `u`; the note now claims only `R=Theta(epsilon)` there. The note explicitly excludes fixed positive supercritical offsets, where the rejection mass is exponentially small and this polynomial lower bound fails. Also check the first-three-regime lower bounds and the separate mean-value estimate used for hitting time.


### Central-shell proof at the handoff review request (2026-11-29)

A new derivation in the note evaluates the rejected numerator and full partition function separately for `u=n(beta-1)^2` between a fixed large constant and `C_K log n`: `Z_c=Theta(2^n)`, `Z_beta=Theta(2^n epsilon^(-1/2) exp(3u/4+o(1)))`, hence `p(A^c)=Theta(sqrt(epsilon)exp(-3u/4+o(1)))`. It now claims only `R_n=Theta(epsilon)` uniformly down to fixed large `u` (constants may depend on the lower cutoff), not `3epsilon(1+o(1))`; `|E[X|A^c]|<=1/(n-1)` then recovers the score-gap order. Please audit the shell prefactor, discrete Laplace width, uniformity of the `o(1)` exponent through `u=O(log n)`, and coverage of the bounded critical interval by the separate quartic limit. This is a handoff-window estimate only; fixed positive supercritical offsets remain exponentially slow at population level.


### Current-source re-audit request: obstruction, matched comparison, and spectral recovery (2026-11-29)

Please independently review the actual current `audited_revision.tex`, including `thm:fixed_floor_obstruction`, `cor:floor_scaling`, `cor:same_verifier`, `thm:structured_recovery`, `prop:spectral_recovery`, and the matched one-step empirical corollaries. Check: (1) the fixed-`c` Poisson shell approximation, central-shell half weight, and tails after `k^j` weights for `j<=2`; (2) the quantifier order in the uniform-in-round barrier and the strict-side necessary ridge constant; (3) canonical feature/loss normalization and the factor `2 lambda beta/n`; (4) the fourth-moment/acceptance lower bound and target-mass energy ratio in structured recovery; (5) the spectral eigengap, Matrix Bernstein constants, pilot/refinement sample split, and conditional scalar Bernstein bounds; (6) every target-dependent input, especially that the only such training input is the explicitly supplied bit and that the rank-one class is a public prior; and (7) the local covariance/stability argument for the tiny-ridge empirical branch. Distinguish these one-step claims from multiround empirical success/failure. This AI-only audit found no counterexample but is not mathematical certification. No researcher has yet reviewed the current bundle.


### Tracking-versus-stage-II batch applicability check (2026-11-29)

The research note now compares the candidate `lambda=c n^(2-K)/log n`, `M=n^K`, `T=n^(K-1+o(1))` stage with `prop:long_tracking`. Please audit the derived sufficient-batch exponent from its bootstrap choices `epsilon<=1/(4PT M_n)`, `xi=epsilon/(4PT)`, `eta=2n^-B xi`, global `M_n=O(n^(10B))`, and coordinate Hoeffding. In particular check the illustrative choice `B=K-1` and the approximate `29K+4L` exponent, while keeping clear that the actual tube covariance floor and contiguous-product exponent have not been proved. This is the sufficient batch exponent for that direct global-bound/coordinate-Hoeffding proof route, not a universal sample lower bound. The intended conclusion is only that the generic tracker is too coarse to decide the proposed `n^K` regime—not that the candidate succeeds. Also identify a sharper local tracking inequality if the current assumptions permit one.


### Deterministic spectral bridge criterion (2026-11-29)

Please verify the new research-note lemma for a joint Ising law with exponent `H_u(u)+h^T v+(1/2)v^T Jv+u^T Kv`: conditional on `u`, the energy bound is `s_n=sqrt(n)||h||_2+(n/2)||J||_op+n||K||_op`; compare numerator and normalizer to uniform and combine with `U(B_delta^c)<=2exp(-delta^2 n/2)`. Confirm that `s_n=o(n)` implies bridge mass `1-o(1)` uniformly in the good block. This deterministic implication is established separately from the unproved trajectory claim; the candidate still needs a high-probability uniform bound on the fields and within/cross-block operator norms.


### Radial clock calculation for the candidate ordered stage (2026-11-29)

Please check the conditional scaling calculation in `empirical_diffusion_tradeoff_note.md`: from `E Delta beta ~= (n^2/(4Mt))(1-c beta/log n)`, `sigma_pair-rad=D_n Var(X)~=8t`, and `Var Delta beta~=n^2/(D_n M sigma_pair-rad)=1/(4Mt)`, it obtains `Theta(M/n)` rounds to move `t=Theta(n)` to `Theta(log n)` and radial quadratic variation `O(log n/n^2)`. The fixed ordered segment has `sigma_pair-rad=Theta(n)`, bias `Theta(n/M)`, and accumulated radial variance `O(1/n^2)`. Confirm the natural-coordinate-to-beta conversion and ridge constant/positivity range; distinguish this symmetric local scale calculation from a theorem for the nonsymmetric empirical path. The unresolved condition is uniform contraction-weighted control of nonradial bias and cross blocks over that horizon.


### Integrated ridge damping in radial and residual modes (2026-11-29)

Please verify the candidate `lambda=c n^2/(M log n)` damping integrals in `empirical_diffusion_tradeoff_note.md`. In the compact ordered segment, `sigma_rad=Theta(n)`, `sigma_res=Theta(1)`, `T=Theta(M/n)` gives cumulative ridge factors `Theta(1/log n)` and `Theta(n/log n)`. In the dilute saddle, `sigma_rad=Theta(t)`, `sigma_res=Theta(t^2/n^2)`, `dT/d beta=Theta(Mt/n^2)`, and `d beta=-(1/2+o(1))dt/t` give radial integrated attenuation `Theta(1)` versus residual attenuation `Theta(n^2/log^2 n)`. Check the verifier-conditioning covariance correction and the fixed lower cutoff in `t`. These are idealized modewise scales, not proof that empirical residual/cross-block bias stays in the tube.


### Residual-mode Jacobian product from the integrated ridge budget (2026-11-29)

Please verify the product bound `J_(t,i) <= (sigma_(t,i)/sigma_(t+1,i))[alpha_t(1+2lambda_t/sigma_(t+1,i))]^-1` and its application to the candidate symmetric path. With cumulative rejection `O(log n)`, polynomial endpoint covariance ratios, and the integrated ridge sums in the prior request, the note claims residual products `n^C exp[-Theta(n/log n)]` on a compact ordered segment and `n^C exp[-Theta(n^2/log^2 n)]` through the dilute segment, while radial ridge attenuation remains `exp[-O(1)]`. Check all `sigma` scalings, interval endpoints, and the fixed-verifier covariance inequality. This is exact only in the common symmetric eigenbasis; the note explicitly leaves empirical mode rotation and radial/residual coupling open.


### Stage-II rejection occupation integral (2026-11-29)

Please audit the conditional calculation in the research note: at `u_h` chosen by `(3/4)u_h=(K-7/4)log n+(7/8)loglog n`, the rejected mass is `q_h=n^(-(K-3/2))log^(-5/8)`. With mean radial speed at least `c n/M`, the note changes variables `u=n epsilon^2` and obtains `(M/n) integral q(beta)d beta=O(log^(-9/8)n)`. Check the prefactor `n^-3/4 u_h^-1/4`, endpoint-dominated integral, and the tail split: choose fixed `C_1` large relative to `K`, use `n Delta f>=c u` from `u=C_1 log n` to `epsilon=n^-1/3`, then use the `exp(-Omega(n^(1/3)))` ordered tail. This is only a mean-path estimate; an actual empirical occupation/rejection bound still needs the stochastic drift bootstrap.


### Contraction-weighted residual-bias threshold (2026-11-29)

Please check the quantitative threshold in the research note. With residual recursion `eta_(t+1)=(I-Kappa_t)eta_t+b_perp/M+xi_t` and weakest ridge contraction `kappa_min=Theta(n^2/(M log n))`, the systematic bias displacement is bounded by `sup||b_perp||_2 log n/n^2`; hence `o(n^2/sqrt(log n))` fits the Frobenius `O(sqrt(log n))` tube. For bridge spectral control, a matrix bias bound `o(n^(3/2)/sqrt(log n))` gives operator displacement `o(sqrt(log n/n))`. Verify the mode normalization and note the explicit condition that stage-II verifier-conditioning expansion is `O(1)`. The corresponding time-uniform subGaussian matrix-noise and bias estimates for the actual empirical MLE remain unproved.

### Spectral-recovery Bernstein erratum (2026-11-29)

The current main source corrects one range bound in `prop:spectral_recovery`. For `W_i=Y_i<Y,v>-v_i`, the safe bound is `|W_i-EW_i|<=2(sqrt(n)+1)<=(5/2)sqrt(n)` for `n>=16`, not `2sqrt(n)`. The proof now uses Bernstein denominator `120+(5/3)sqrt(n)|m_i|`. At `m_0=1/(4sqrt(30n))`, this denominator is `120+5/(12sqrt(30))<121`, preserving exponent `K_2/(58080n)` and the stated union bound. Please check this corrected constant chain in the current `audited_revision.tex` and generated PDF. This repair was made by the same AI reviewer and is not independent certification.

### Adaptive empirical-Jacobian mean-square recursion (2026-11-29)

Please verify the stopped-recursion lemma newly appended to `empirical_diffusion_tradeoff_note.md`. For predictable `A_t,b_t`, pathwise `||A_t||<=1-kappa`, centered conditionally square-integrable innovations with conditional second moment at most `v`, and `||b_t||<=beta`, check that `E||x_t||^2 <= (1-kappa/2)^t||x_0||^2+2v/kappa+6 beta^2/kappa^2` follows without assuming independent Jacobians. Then check the candidate Fisher scales `v=O(n^2/M)` and `beta=O(n^2/(M sqrt(t)))`, distinguishing the uniform weakest contraction `kappa_min=Theta(n^2/(M log n))` from local modewise `kappa_t=Theta(n^4/(M log(n)t^2))` when `sigma_res=Theta(t^2/n^2)`. The former correctly gives the conservative `beta/kappa_min=O(log(n)/sqrt(t))`, enough for the `O(log n)` second-moment estimate; the latter gives the sharper `beta/kappa_t=O(log(n)t^(3/2)/n^2)` and agrees with the prior local contraction-weighted bias calculation. Check the local covariance and contraction assumptions and ensure the two bounds are not conflated. This only controls the second moment at each stopped time. It does not prove a high-probability maximum-over-time tube, operator-norm control, or the pathwise contraction hypothesis for the noncommuting empirical Jacobian. The derivation is AI-only and requires independent mathematical review.

### Researcher review request: adversarial proof audit of the paired headline results (2026-11-29)

Please independently try to falsify `thm:fixed_floor_obstruction` / `cor:same_verifier` and `thm:structured_recovery`, reading the current generated source and its fragments. For the obstruction, check (i) the fixed-`c` Poisson approximation and all tail terms weighted through `K^2`; (ii) uniformity in `C`, round count, adaptive schedule, and planted gauge; (iii) the fractional tie convention needed for symmetry; (iv) the exact canonical normalization and `2 lambda beta/n` penalty term. For recovery, check the fourth-moment multigraph count, acceptance and pair-correlation constants, capped-prefix independence, all `delta,epsilon` endpoint cases, and the event excluding terminal samples. Confirm that the learner sees only the supplied bit and coordinates but does use the public rank-one structural prior. Assess the results as a paired model-specific comparison, not universal lower bound or novel general moment-learning principle. AI review is not certification; no independent researcher has signed off.

### Conditional maximal tube theorem for predictable empirical Jacobians (2026-11-29)

Please verify the new mgf argument in `empirical_diffusion_tradeoff_note.md`: conditional directional subGaussian parameter `sigma^2`, conditional squared-norm mgf `exp(u v+C_0u^2w)`, predictable pathwise contractions `||A_t||<=1-kappa`, and predictable forcing `||b_t||<=beta` imply the displayed finite-horizon maximum bound for `theta<=min(kappa/(32 sigma^2),u_0/2)`. Check the Cauchy--Schwarz constants, Young inequality, Jensen recursion, and stopped-process/reset argument. Then audit the candidate substitution `d~n^2`, `M=n^K`, `kappa~n^2/(M log n)`, `sigma^2~1/M`, `v~d/M`, `w~d/M^2`, and `beta^2/kappa^2=O(log n)`, including that `u_0` is at least order `n^2/log n` if `theta` is chosen at that scale. The result is only conditional: the actual accepted empirical MLE has not been shown to satisfy these directional and norm mgfs, and a Fisher-norm tube does not itself imply the planted-block/cross-block operator bounds needed for bridge preservation. AI-only derivation, requires independent review.

### Leverage threshold for instantiating the adaptive maximal bound (2026-11-29)

Please check the score-leverage refinement appended to `empirical_diffusion_tradeoff_note.md`. For iid accepted observations, `Z=C^{-1/2}(phi-mu)` with covariance identity and `sup||Z||^2=L_n`, Hoeffding gives directional sample-mean proxy `sigma^2=L_n/M`. Combined with weakest ridge contraction `kappa~n^2/(M log n)`, this makes `theta~n^2/(L_n log n)` and the polynomial-horizon union contribution `L_n log^2 n/n^2`; verify the resulting sufficient threshold `L_n=O(n^2/log n)` for an `O(log n)` squared Fisher tube. Check the crude dilute residual support estimate `L_n<=d/sigma_res=O(n^4/t^2)` and its failure to meet that threshold across the candidate range. This is a diagnostic sufficient-condition calculation; the actual empirical MLE innovation is not an iid sample mean, and no sharp directional concentration has been established.

### Batch martingale flattening in the linearized matrix surrogate (2026-11-29)

Please audit the corrected bounded-martingale calculation in `empirical_diffusion_tradeoff_note.md`. The total batch innovation is a sum of `M` within-batch martingale differences, not itself deterministically bounded by `O(1/M)`. For per-sample score matrices `zeta_(t,a)` with `||zeta||_op<=cn` and conditional matrix variance `||E[zeta^2|F_(t,a-1)]||_op<=cn sigma_t`, the divided increments `xi=zeta/[M(sigma_t+2lambda_t)]` have the stated `1/M` range and the aggregate variance has the stated `1/M` factor. Flatten the batches for each terminal time, check the telescoping `1-j_t^2` variance sum, Freedman range term, and union over terminal rounds. The result remains for deterministic scalar linearized `j_t`; check separately whether the actual empirical Jacobian can be controlled as a perturbation. AI-only derivation; no independent reviewer has certified it.

### Symmetric-state score matrix concentration for the linearized bridge noise (2026-11-29)

Please verify the new accepted-score calculation in `empirical_diffusion_tradeoff_note.md`. For the pair-feature residual projection `W(Y)` in `V_res`, check that permutation symmetry gives covariance `sigma_Q I`, that `x^T E[W(Y)^2]x<= (n-1)sigma_Q` by summing row coefficient norms, and that `||W(Y)||_op<=||W(Y)||_F=O(n)` (including the usual factor `sqrt(2)` between edge norm and symmetric-matrix Frobenius norm). Confirm that fixed-verifier acceptances are conditionally iid and so the within-batch martingale decomposition is valid. This establishes the corrected per-sample Freedman assumptions at an exactly symmetric point (and, conditionally, in an ordered tube with exponentially small rejection). It does not establish covariance-module stability or scalar-Jacobian approximation after the empirical path becomes nonsymmetric. Review those limitations explicitly.

Please also check the quantitative covariance comparison appended to this item: fixed-verifier rejection `exp(-c n)` and pair-feature norm squared `Theta(n^2)` give covariance operator error `O(n^2 exp(-c n))`, which is `o(sigma_res)` when `sigma_res>=Theta(log^2(n)/n^2)`. Confirm this permits the accepted residual eigenvalue to replace the unconditional one along the symmetric ordered path, and that the text does not extend this beyond that path.

### Conditional radial-bias sign in the shell tube (2026-11-29)

Please independently check the latest note's transfer of `||grad logdet C||_(C^-1)=O(n^2/sqrt(t))` from the symmetric CW state to the perturbed law. Verify the Fisher-coordinate identity with `E[(u.Z)(||Z||^2-d)]`, the `O(eps^2 n^4)` whitening/density perturbation, and the shell-tail exponent needed to keep the error below `n^4/t`. Then check the Schur cross term `delta sqrt(a)||g_perp||_(D^-1)=o(n^2)` and coordinate normalization: `partial_beta logdet C=-2n^2+o(n^2)`, while the orthonormal canonical radial gradient is `(n/sqrt(binomial(n,2)))partial_beta logdet C=-2sqrt(2)n^2+o(n^2)`. Also check the ridge correction under `||eta||^2<=C_eta log n`. These establish only a one-step expected radial drift conditional on a stringent shell/operator tube and leading-bias expansion. They do not prove tube entrance/persistence, empirical path stability, or bridge preservation. The previous AI audit missed the `sqrt(2)` coordinate factor; the sign and order were unchanged. No independent human reviewer has certified this derivation.

Reconcile this with the earlier inverse-rotation paragraph: the `o(n^(5/2)/(log n)^2)` transverse-gradient requirement is now discharged only under the later, tighter shell tube, where `||g_perp||_(D^-1)=O(n^2/sqrt(t))` and `delta=O(eps_n)=o(1/log n)`. Check that no conclusion is accidentally transferred to the wider surrogate tube or to the actual empirical path.

### Trap-block factorization and entropy-Lyapunov bridge route (2026-11-29)

Please independently audit the latest two-block fixed-bit reduction and conditional theorem in `empirical_diffusion_tradeoff_note.md`.

1. Under a product block-diagonal exponential family with no cross-block features and a verifier depending only on the good block, verify that the trap coordinates of the first `M` accepted proposals are iid from the current trap marginal and independent of the accepted good-block data. Check that the empirical regularized objective separates exactly, and identify how adaptive penalty choice from good-block history would re-couple the *path* despite conditional sample factorization.
2. Verify the exact identity for the trap self-sampled fit,
   `Delta[D(p_theta||p0)+lambda||theta||^2] = KL(p_theta'||p_theta)+<theta,epsilon>+lambda||theta'-theta||^2-2lambda||theta||^2`, including the KL orientation and the factor `2lambda` in the score equation.
3. Under uniform covariance bounds `mI<=nabla^2 A<=LI` along the convex update tube, verify the inequality `G' <= (1-c lambda)G + <theta,epsilon>+C||epsilon||^2`. Check the conditional Bernstein mgf for the scalar noise, the Hilbert-space concentration/mgf for the squared batch-mean norm, the chosen `s0~M lambda`, the ranges `lambda d<=c` and `lambda sqrt(d log n)<=c`, and the exponential-moment recursion yielding a simultaneous `O((d+log(T/delta))/(M lambda))` bound. Confirm the initial-potential term when a stage does not start at zero and account for a change in `lambda` at a stage boundary.
4. Verify the binary data-processing bridge bound from `p0(B_delta^c)<=2exp(-delta^2 n/2)` and explain whether the covariance tube/no-exit hypotheses can actually be proved for the random trap Ising MLE. Covariance control only at the symmetric point is insufficient. This route would give bridge mass `1-O(log n/n)` for polynomial horizons if instantiated, but it currently does not establish that instantiation or the good-block escape drift.

This is an AI-derived conditional route, not a main-paper theorem or human certification. Please look for counterexamples to the uniform covariance premise and to the stopped-process argument, and keep the fixed-bit empirical bridge question open unless the Ising-specific tube is proved.

**Additional counterexample to a tempting implication:** `h=sqrt(log n)e_1`, `J=0` has bounded KL to uniform and bridge mass tending to one, but `Var(Y_1)=sech^2(sqrt(log n))->0`. Therefore bridge safety/entropy does not imply the uniform covariance lower bound in the conditional Lyapunov theorem. Please check the calculation and advise whether a coordinatewise field invariant or an active-subspace formulation can replace that premise. Do not infer covariance stability from the bridge guarantee.

### Global entropy change inequality and selected-noise obstruction (2026-11-29)

Please verify the derivation in `empirical_diffusion_tradeoff_note.md` of (E3): for current mean `mu`, empirical error `epsilon=muhat-mu`, and regularized fit `grad A(theta')+2lambda theta'=muhat`, convexity gives `KL(p_theta'||p_theta)<=<theta-theta',mu-mu'>`; substitution should yield `D(p_theta'||p0)-D(p_theta||p0)<=-2lambda||theta'||^2+<theta',epsilon>`. Confirm the KL orientation and that this requires no covariance lower bound. Then check the consequence of completing the square and the leave-one-out replacement estimate `O(d/(M lambda))` using ridge strong convexity. At the candidate schedule this generic bound is too large over the `Theta(M/n)` horizon. Assess whether a localized active-subspace stability result can control the selected-noise term at scale `d/(M m)` while allowing saturated bridge-safe coordinates. This exact one-step inequality does not close the time-uniform empirical bridge proof.

### Unconditional short-horizon bridge corollary from (E3)

Please check the pathwise sum of (E3), the conditional trace bound `E||epsilon_t||^2<=d/M`, and Markov's inequality leading to simultaneous bridge survival when `D_0+a_n T d/(M lambda)=o(n)`. Verify the candidate substitution `d=Theta(n^2)`, `lambda=Theta(n^2/(M log n))`, `a_n=sqrt(log n)`, `T=floor(n/log^2 n)` gives an `o(n)` KL bound and bridge mass `1-o(1)` with failure `O(1/sqrt(log n))`. This is an unconditional early-stage bridge guarantee, but is shorter than the `Theta(M/n)` candidate target-escape horizon and must not be presented as solving the joint problem.

### New conditional trap-bridge route: AI review only; human check needed (2026-11-29)

Source: `empirical_diffusion_tradeoff_note.md`, sections “A self-normalized bridge bound for trap-adaptive predictable schedules,” “Conditional Lyapunov bound for a monotone decreasing ridge schedule,” and “A global one-step entropy inequality without covariance lower bounds.” These are research lemmas, not main-paper theorems. Please check:

1. The bounded-difference tail for `||epsilon||`, the integrated `exp(q||epsilon||^2)` bound and its exact range; then the predictable-penalty Ville supermartingale and all-prefix threshold.
2. The identity (E1), the convexity step in (E3), and the `1/(8 lambda)` completion-of-square constant. In the decreasing-ridge extension, verify that `G_{lambda_(t+1)}(theta_(t+1))<=G_{lambda_t}(theta_(t+1))` is the only stage-switch argument and that the stated MGF ranges suffice.
3. The ghost-sample algebra for (R1): each replacement fit is independent of the replaced observation; the integrated covariance inverse is compared to `(C+2lambda I)^(-1)` under explicit premise (R); the trace effective dimension is at most `d`. Check (R2) and distinguish marginal expected bridge loss from simultaneous high-probability survival.
4. The endpoint-only stopping-time claim is limited to a good-block-measurable time independent of trap innovations in the exactly factorized good-only-verifier model. It does not yield intermediate-time bridge survival or a polynomial target-hitting time for the same M-projection rule.
5. The random-budget correction: conditional second moments alone do not justify Markov relative to an adapted random budget; check the two-step counterexample. The later Ville route uses a stronger conditional exponential moment and a deterministic lower bound on `M_t lambda_t/d`.

None of these conditional routes has been proved to apply to the actual repeated Ising fit: relative leave-one-out covariance stability, an upper Hessian bound on the path, and a time-uniform no-exit/tail bound remain open. This brief is prepared locally; no review request has been sent and no independent human review has occurred.

### Additional accepted-law moment-fit consequence (2026-11-29)

In `structured_recovery.tex`, after the exact moment-equivalence paragraph, the revised text uses `r<=60/sqrt(D_n)=O(1/n)` and the subcritical expansion at `beta=1-n^-1/4` to show `beta_eff<1-n^-1/4` eventually. It then claims every canonical ridge `lambda>=0` has a one-step full-family population fit with no larger beta, and endpoint mass at most `2(n+1)exp[-n(ln2-1/2)]`. Please check the asymptotic comparison, KKT normalization `2 lambda beta/n`, symmetry/uniqueness of the full moment fit, and central-shell partition lower bound. This is not a multiround empirical lower bound and not a novelty claim for general moment inversion.

### Warm-to-rescue bridge stitch (2026-11-29)

Please check the new conditional result in `empirical_diffusion_tradeoff_note.md`: during the high-ridge warm phase, E3 plus self-normalized noise controls `max D` without a covariance tube; the score equation yields `||theta_w||<=sqrt(d)/(2 lambda_w)`; the switch cost `lambda_s||theta_w||^2` is `O(n^4/(M log n))`; then the rescue-stage conditional Lyapunov bound starts from `o(1)`. Verify the powers of `n`, the confidence correction, the warm-stage filtration, and the stopped-process interpretation: the martingale bound controls completed updates before first exit; it cannot be conditioned on the random no-exit event. A full-horizon claim needs deterministic tube invariance or a separate exit-tail bound whose failure probability is added. It gives no good-block target progress.

### Focused check for the remaining fixed-bit stage-schedule gate (2026-11-29)

Please verify the exact pair of identities added to `empirical_diffusion_tradeoff_note.md`:

- Scalar balance: `R_{t+1}-R_t=((1-alpha_t)/alpha_t)(R_t-H_{A^c,t})-2lambda_t beta_{t+1}/n`.
- Modewise bound: `J_{t,i}<=(sigma_{t,i}/sigma_{t+1,i})/[alpha_t(1+2lambda_t/sigma_{t+1,i})]`.

The open technical step is to bound the combined log amplification over every contiguous interval for a general deterministic decreasing ridge schedule. The zero-ridge telescoping argument alone is insufficient once the ridge term can make `R_t` decrease. Also check whether the nonmonotone expanding-cycle counterexample rules out any broader schedule claim, and identify hypotheses under which a selection-dominated/ridge-dominated split is valid. This is a research target only; no success or failure theorem for general staged schedules is claimed.

### New same-bit empirical negative result: logarithmic total ridge budget (2026-11-29)

Please independently audit `cor:fixed_bit_log_ridge_budget` in `commuting_tracking.tex`. It claims polynomial-horizon empirical failure for deterministic nonincreasing penalties with polynomial floor, fixed upper bound `L`, and `sum_t lambda_t=O(log n)`. Check especially: monotonicity of `F_lambda(beta)` in both arguments; the constant lower bound on the first temperature from `H_A(0)>=c_0/n`; the inequality `1/alpha_t <= (R_{t+1}+2lambda_t beta_{t+1}/n)/R_t`; the conversion to `sum -log alpha_t=O(log n)`; and inheritance of polynomial contiguous Jacobian products. Its scope excludes the candidate `Theta(n/log n)` cumulative ridge budget, nonmonotone schedules, and efficient sampling/fitting. The result is AI-derived and needs an uninvolved researcher review.

### Quantitative verification of the leave-one-out curvature premise (2026-11-29)

Please check the new conditional lemma and its rare-event repair in `empirical_diffusion_tradeoff_note.md`, sections “A batch-size criterion that verifies relative leave-one-out curvature” and “Rare-event correction for the high-probability LOO tube.” The batch is drawn from `p_theta(.|A)`, so its covariance is `C_A`, not the unconditional `C_theta`; verify the corrected mixture inequality `C_theta>=alpha C_A` and the necessary factor `kappa_A=alpha exp(-(r+r0))` in (R). Check the sharpness example `P(X=+1)=P(X=-1)=alpha/2`, `P(X=0)=1-alpha`, `A={X!=0}`. The lemma assumes a one-step population log-density ratio at most `r0`, current covariance floor `lambda_min(C_theta)>=m`, feature norm at most `R`, and `M` iid accepted samples. Its mean-error bound is `eps=R/sqrt(M)+R sqrt(2 log((M+1)T/delta)/M)`. Check the local-ball radial-derivative argument and density-ratio covariance comparison. Then check the repaired expectation calculation: the LOO identity is used unconditionally; on the good event the relative-curvature metric bound applies, while on its complement global ridge strong convexity gives sensitivity `||theta_S-theta_(S^i)||<=R/(lambda M)` and contribution `2R^2 delta_bad/(lambda M)`. This is intended to yield (R1-hp)/(R2-hp) without conditioning an unbiased term on the good event. At `R^2~d~n^2`, `M=n^8`, `lambda~n^2/(M log n)`, and `delta_bad=exp[-(log n)^2]`, verify both that the batch concentration condition holds and that the added stationary error `O(delta_bad n^6 log^2 n)` is negligible. Also check the derived acceptance boundary: stationary expected KL `O(log n/alpha_min)`, marginal bridge loss `O(log n/(alpha_min n))`, and the sufficient condition `alpha_min n/log n -> infinity`; for `alpha_min=n^{-a}`, this covers fixed `a<1` with polynomial raw proposals but is not a sharp boundary. Confirm accepted-sample iid concentration and raw-proposal conversion. Even if valid, it gives only a marginal expected-KL recursion; uniform population premises, target progress, and simultaneous bridge/no-exit control remain open. AI-only derivation; no human researcher has reviewed it.
### Finite-n radial expansion certificate

Please independently audit `certify_finite_n_radial_expansion.py/json` and its use in `empirical_diffusion_tradeoff_note.md`. Verify that the directed-decimal enclosure of `exp(-q)` is valid after scaling, that all binomial shell weights and the strict event `S^2>n` are represented exactly, that the certified residual signs bracket the unique population root of `R_n(beta')+3 beta'/n=H_A(.85)`, and that the pair-trivial feature normalization yields `J=D Var(X|A)/(D Var(X|beta')+3)` for `D=binom(500,2)`. Recompute or independently bound the output `J>1` at `n=500`. This certifies only one finite-size population step with fixed ridge 1.5; it gives no multiround, empirical, monotone-decay, or bridge-preservation result. The interval script is AI-written and has not received independent researcher review.

### Positive-ridge rejection telescope under a score-gap premise

Please independently audit Proposition `prop:positive_ridge_rejection_telescope` in `commuting_tracking.tex`. Check the exact mixture identity for `d_t=H_A(beta_t)-R_n(beta_t)`, the implication `gamma_t<=eta d_t => R_{t+1}/R_t >= 1+(1-eta)(1-alpha_t)/alpha_t`, the two-range logarithmic inequality converting this to a cumulative rejection bound, and the start-round lower bound `R_1 >= (1-eta)H_A(0) >= c_eta/n`. Confirm that the result is conditional on the ridge-payment/score-gap premise and does not assert that the proposed warm-up schedule satisfies it. Then verify that the cumulative rejection conclusion is enough for polynomial tracking only when the separate covariance, feature-norm, common-eigenbasis and ridge-floor hypotheses of `cor:fixed_verifier_cumulative_tracking` hold. This is an exact population lemma intended to expose a useful sufficient condition; it does not certify the candidate uniform score-gap shell estimate or solve empirical escape and bridge survival.

### Corrected Schatten-p Lyapunov scale

Please verify the corrected parameter choice in `empirical_diffusion_tradeoff_note.md`, section “Predictable Schatten-p contraction criterion for the empirical bridge.” With `p=Theta(log n)`, `sigma_res=Theta(log^2(n)/n^2)`, `kappa=Theta(n^4/(M log^3(n)))`, and conservative `v_p=O(p n/(M sigma_res))`, `w_p=O(v_p^2)`, `u_0=Omega(1/v_p)`, the note now takes `theta=log^2(n)`, not `theta=n`. Check that `theta<=kappa/(64 sigma^2)` and `theta<=u_0/(4p)` follow from `M>>n^4/log^3(n)`, and that `p v_p/kappa=O(log^3(n)/n)`, `theta p^2 w_p/kappa=O(n^2 log^5(n)/M)=o(1)`, and `theta^-1 log(T/delta)=o(1)` for polynomial horizons. For the localized directional Bernstein MGF, also check `4 theta B_n<=s_*` when `s_*=Omega(M sigma_res/n)` and `B_n` is polylogarithmic. The former `theta=n` claim under only `M>>n^4/log^3(n)` was too strong; it requires `M>>n^4` from the norm-square-MGF constraint. Even with the corrected scales, this is conditional on the actual nonlinear empirical-fit MGF, transverse contraction, bias control and stopped-tube assumptions, none of which is established for the algorithm.

Also check the scalar warning example immediately following the scale caveat: for Bernoulli(1/2) data, normalized log-loss plus ridge `theta^2/M` gives `sigmoid(theta_hat)+2 theta_hat/M=K/M`; symmetry gives mean zero, while `K=M` has probability `2^-M` and `theta_hat>=.5 log M`. This disproves an automatic output-error square-MGF with `v=O(1/M)`, `w=O(1/M^2)`, `u_0=Omega(M)` from bounded scores and ridge alone. Confirm that the text correctly limits this to a generic exponential-family counterexample and does not claim it refutes the Ising-specific `u_0=Omega(M/n^3)` scale.

### Accumulating the generic local MLE Taylor remainder

Please verify the multiround accumulation calculation added after the local inverse-map expansion in `empirical_diffusion_tradeoff_note.md`. At `B=Theta(n)`, `m=Theta(log^2(n)/n^2)`, and `T=O(M/n)`, the conditional expected absolute cubic remainder per round is `O(n^19/(M^(3/2) log^10 n))`, so its stopped cumulative expectation is `O(n^18/(sqrt(M) log^10 n))`. Check that `M=n^K` with `K>36` makes this tend to zero and `K>36+2a` makes Markov's bound at a fixed error threshold `o(n^-a)`. The local-ball failure exponent is `Omega(M log^8(n)/n^16)`; verify that a polynomial global-fit bound makes its union over `O(M/n)` rounds negligible at these exponents. Keep the conclusion conditional on the Hessian floor `m` along the stopped path; it does not supply tube invariance or bridge control. In particular, check whether the main candidate should use `K>36` (or larger for a specified confidence exponent) rather than cite only the one-step `K>34` threshold.


Supplemental check: for the accumulated local-MLE remainder, verify the explicit global fit comparison ||theta_hat||^2<=log|Omega|/lambda under average-NLL plus ridge, the analogous population bound, and that these polynomial envelopes make the exceptional-event union negligible over O(M/n) rounds. Check how feature or loss rescaling changes the effective penalty and this norm bound.

### Transfer of the dilute CW covariance floor inside the spectral tube

Please audit the new note subsection “Covariance-floor transfer from shellwise likelihood ratios.” The argument uses q(y)>=(1-epsilon)p(y) only on retained endpoint shells E, P(E^c)<=delta, and ||phi(y)||<=B, then chooses b=E_Q<a,phi> to prove Var_Q(<a,phi>) >= (1-epsilon)(Var_P(<a,phi>)-4B^2 delta) uniformly over unit a. Check the variational step, that shellwise normalized probability ratios from the preceding reweighting lemma imply the pointwise lower bound, and the exponents B^2=Theta(n^2), m_P=Theta(log^2(n)/n^2), delta=n^-A, A>4. If valid, it transfers the unwhitened covariance floor to every state satisfying the tube premise and to fit segments that stay in the tube. It does not transfer whitened third cumulants or show that the actual empirical trajectory enters or stays in the tube.

### Stationary radial expansion under a tuned fixed-bit ridge

Please independently audit certify_stationary_radial_expansion.py and its exact finite-shell helper. For n=500, beta=0.85, and A={S^2>n}, the ridge is defined by lambda_*=n[H_A(beta)-R_n(beta)]/(2 beta), making beta an exact population fixed point. The interval script reports lambda_* in [1.591638051033426147,1.591638051033426148] and the all-ones pair-feature radial derivative D Var(X|A)/[D Var(X)+2lambda_*] in [1.046129927998113494582253,1.046129927998113494582254]. It also encloses the Gaussian-limit stationary ridge and derivative in [1.609477947122566478,1.609477947122566479] and [1.073983801731733488126339,1.073983801731733488126340]. Check that the directed intervals enclose the exact shell means/variances and that the derivative formula is correct at the fixed point. This is a local instability only: it does not show reachability from uniform under a monotone schedule, empirical amplification to learning, or bridge preservation.

Adversarial transfer warning: the note gives the scalar example J=(1+epsilon)sigma/(sigma+2lambda), which expands when epsilon>2lambda/sigma. Since the candidate ridge ratio is n^(4-K)/log^3 n at t=Theta(log n), ordinary relative tube closeness is far too weak to transfer contraction. Please verify this scale mismatch and assess whether the actual shared-source/output covariance has a ridge-scale cancellation.

Symmetric-path refinement: the note calculates `(Q_res-C_out,res)/lambda=O(log^2 n/n^2)` for the deterministic radial bias step at `t=Theta(log n)`. Please verify this cancellation and whether it extends to random transverse and cross-mode displacements; the latter is the remaining stability gap.

Correction: for the M-projection Jacobian, `C_out` is evaluated at the penalized population center. In the dilute radial comparison, use the deterministic ridge displacement `Delta beta_pop=-(1+o(1))c n²/(8Mt)`, not the curvature-biased empirical mean drift. Then `(Q_res-C_out,res)/lambda=-(8+o(1))t log n/n²`. Please audit this parameter-center distinction and the corrected sign.

This has been extended using the uniform dilute saddle estimates to `4<=beta<=.5 log(n/(tau log n))`: `Delta beta_pop=-(1+o(1))lambda beta/(4t)` implies `(Q_res-C_out,res)/lambda=-(16+o(1)) beta t/n²=O(1/n)` uniformly. Please verify the uniformity of the shell derivative and rejection comparison over this full segment.

The current note distinguishes static tube closeness from the shared-source Jacobian: without ridge/event conditioning, `Q_t=C_out,t` exactly; the needed bound is a one-step covariance change of `O(lambda)` on the residual module. Please assess whether the shellwise fit-segment estimates can prove this at nonsymmetric states, including the fixed-event conditioning term.

New conditional shellwise sufficient condition: a one-step log-density ratio error `omega_n` on retained endpoint shells gives `Cov_Q(psi)<= (1+O(omega_n+delta))Cov_out(psi)+O(delta n²)I`; `omega_n=o(lambda/sigma_res)` and `delta n²=o(lambda)` yield a residual-to-residual covariance comparison when the output residual covariance is Theta(sigma_res). This gives a ridge gap only for an invariant/decoupled residual block; it does not control the full coupled Jacobian. The `K<=L log n` shell proof applies only at `t=Theta(log n)`, while the separate symmetric mode formula covers the wider dilute segment. Check this scope distinction and assess whether the population-fit displacement and cross-block bounds extend to nonsymmetric directions.

Scope and tail correction: for Poisson-scale `K` with mean `tau log n`, `P(K>L log n)=n^{-c(L,tau)}`, not `exp[-Omega(n log n)]`; fixed L can be chosen large enough for a fixed polynomial batch exponent. Do not conflate this endpoint-shell tail with the separate verifier-rejection tail. The shellwise argument applies at `t=Theta(log n)` and controls only the residual compression; full contraction also needs cross-block control. The symmetric mode formula remains valid over a wider dilute range, while nonsymmetric control for typical `K=Theta(t)>>log n` is open. Please check whether a saddle-centered shell argument can control these perturbations.

### New review request: asymptotic reachable radial repeller

Please audit the new subsection “Asymptotic full-mode instability and population reachability” in `empirical_diffusion_tradeoff_note.md`, together with `certify_gaussian_repeller_schedule.py/json`, `certify_stationary_full_modes.py/json`, and `certify_finite_n_repeller_schedule.py/json`. Verify: (i) the fixed-subcritical conditional Gaussian limit for the fixed event `S^2>n`, including second/fourth moment convergence under conditioning; (ii) the limiting unregularized map `Psi(beta)=1-(1-beta)/(1+a phi(a)/barPhi(a))`; (iii) the canonical ridge coefficient in `R_n(beta')+2lambda beta'/n=H_A(beta)` and positivity of the exact third-round hit ridge; (iv) the five covariance-sector eigenvalue formulas and their limiting values; and (v) that the schedule uses only the gauge-invariant fixed-event model and does not require planted signs. The conclusion is population reachability of a one-radial-mode repeller for all sufficiently large n, with no explicit n0. It does not prove empirical noise amplification, endpoint learning, or bridge survival. The finite n=500 interval certificate uses ridge `1/n` for the first two rounds; the exact shell-sum ridge parameters may entail expensive preprocessing. This is an AI-derived proof extension, not independent certification.

### Adversarial review request: uniform-start empirical local exit

Please independently audit the subsection “Composing the local exit with a polynomial empirical warm-up” and its dependency on “Local stochastic exit from the radial repeller” in `empirical_diffusion_tradeoff_note.md`. Check the following as theorem-level claims, not just exponent arithmetic: (1) the exact accepted-batch M-projection score equation and the definitions of `lambda_hit,n` and `lambda_*,n` under the canonical pair coordinates `theta_ij=beta/n`; (2) whether the prescribed fixed-bit schedule can compute these shell quantities without target signs or an unmentioned oracle; (3) the operator Lipschitz bound `O(n^3)` and uniform accepted-batch concentration through all three warm rounds, including the effect of empirical nonsymmetric fields; (4) whether `M0=n^(K+24)` truly makes the *full parameter vector* at the start of the local phase `o(M1^-1/2)`; (5) the uniform conditional radial CLT and `O(n^5/M1)` fitted-output bias in the shrinking ball; (6) the stopped martingale argument yielding each signed exit probability `1/2-o(1)` while controlling all transverse modes; and (7) whether `K>12`, `r_n=n^(-K/4-2)`, and `O(log n)` rounds make every innovation, nonlinear remainder, and stopping-time error negligible. The current AI audit found no counterexample to the displayed scales, but has not certified the conditional-CLT/stopping argument. Even if valid, the result ends at a polynomially small neighborhood and proves no endpoint learning, saturation-barrier crossing, or bridge survival. Please report whether the theorem is valid as stated, needs additional assumptions/lemmas, or is false; this is not a request to endorse it based on the accompanying numerical certificates.

### Adversarial review request: joint local departure with bridge protection

Please audit the new subsection “Joint local exit with a protected independent bridge block” in `empirical_diffusion_tradeoff_note.md`. It claims a local same-bit result for the block-diagonal model with verifier acting on the good block only, not for the paper's richer weak-ranking protocol. Check: (1) exact factorization of the accepted law and empirical regularized objective despite using one common accepted batch; (2) the direct-sum population Jacobian at `(beta*=.85, theta_v=0)`, including the good block's single radial expansion, all good transverse modes, and trap modes `(1+2lambda_*)^-1`; (3) transfer of the one-block uniform-start warm-up and stopped CLT estimates to the full concatenated parameter vector; (4) the trap population self-fit nonexpansiveness derived from monotonicity, and the `O(n sqrt(log n/M1))` conditional fit-noise bound over `O(log n)` rounds; (5) whether the resulting `||theta_v||=O(n^(1-K/2)log^(3/2)n)` implies the claimed uniform pointwise density-ratio bound and simultaneous `p_v(B_delta)=1-o(1)`; and (6) whether the bit oracle, shell schedule, or bridge event uses hidden target signs. The conclusion is deliberately only local departure plus bridge preservation through that departure; it gives no endpoint learning or saturation crossing. This extension is AI-derived and must be marked invalid or conditional if any cited local-exit premise fails.

As a finite-size cross-check, the `n=500` good-block interval certificate gives radial eigenvalue `[1.046129927998113494582253,1.046129927998113494582254]`; combining it with the exact uniform-trap eigenvalue `(1+2lambda_*)^-1=0.239047095052111182...` gives exactly one expanding mode in the full block-diagonal Jacobian. Please verify that this direct-sum calculation uses the same canonical ridge and that the interval error in the trap value is handled if quoted beyond the displayed precision. This finite-size check does not certify the empirical exit theorem.

### Adversarial review request: first low-ridge handoff

Please audit “One-step low-ridge handoff from the local repeller” in `empirical_diffusion_tradeoff_note.md` and `certify_repeller_low_ridge_switch.py/json`. The claim is that after the local exit, one fresh batch with ridge `1/n` moves the good-block temperature from an `o(1)` neighborhood of `.85` to `0.893648...+o_P(1)` while the trap bridge remains `1-o_P(1)`. Check: (1) the canonical ridge term `2 beta/n^2`; (2) the `n^3` input-Lipschitz bound for the population map and whether it holds on the full field/pair parameter space around the exit state; (3) the accepted-score concentration and `n^2/sqrt(M)` fit error at ridge `1/n`; (4) conversion from Euclidean parameter error to the radial temperature coordinate; (5) the trap nonexpansive map and pointwise log-density tilt after one `1/n` update; and (6) whether acceptance remains bounded below in the population and empirical handoff tube. The `n=500` interval script certifies only a population root bracket `[.903,.904]`; the Gaussian limit supplies the asymptotic scalar output. This is a one-step handoff, not multi-round critical-window entry or endpoint learning.
