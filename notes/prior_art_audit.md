# Original-manuscript novelty audit: provisional verdict

The original manuscript is not certified novel. Several advertised contributions are applications or combinations of established tools, and several strong claims require the repairs recorded in RESEARCH_STATUS.md. A corrected theorem is not automatically a new theorem.

| Claimed component | Primary comparison | Current interpretation |
|---|---|---|
| Repeated elite selection and refitting | Goschin, Weinstein, Littman, The Cross-Entropy Method Optimizes for Quantiles, ICML 2013, https://proceedings.mlr.press/v28/goschin13.html | Classical cross-entropy mechanism; not a new loop |
| Failure when model discrimination is inadequate | Dambreville, Cross-Entropy method: convergence issues for extended implementation, 2006, https://arxiv.org/abs/math/0609461 | General phenomenon already documented; exact lower bounds need separate comparison |
| Identification from accepted discrete samples | Fotakis, Kalavasis, Tzamos, Efficient Parameter Estimation of Truncated Boolean Product Distributions, COLT 2020, https://proceedings.mlr.press/v125/fotakis20a.html | Existing truncation-learning field; unknown-base parameters differ from our unknown filter direction |
| Hidden structure from low-order correlations | Diakonikolas, Kane, Degree-d Chow Parameters Robustly Determine Degree-d PTFs (and Algorithmic Applications), 2018, https://arxiv.org/abs/1811.03491 | Positive recovery is related to established moment identification; do not claim a new general principle |
| Thresholded magnitude reveals hidden direction | Chen, Yuan, One-Bit Phase Retrieval: Optimal Rates and Efficient Algorithms, v3 2025, https://arxiv.org/abs/2405.04733 | Gaussian measurement model differs; conceptual overlap substantial |
| Ising inference from statistics and structural prior | Jayakumar, Shukla, Vuffray, Lokhov, Misra, Computationally sufficient statistics for Ising models, v2 2026, https://arxiv.org/abs/2602.12449 | Different observation law; direct theorem subsumption not yet established |
| Truncated Ising parameter estimation | Chauhan, Panageas, Learning the Inverse Temperature of Ising Models under Hard Constraints using One Sample, v2 2026, https://arxiv.org/abs/2509.20993 | Known bounded-degree graph, scalar parameter, SAT constraints differ from planted dense filter recovery |

The abstract and introduction of the restored original claim novelty too broadly: all positive precedents are described as sequential and realizable, while its own cited graph work is nonsequential. Its multi-step necessity, polynomial-sample population argument and uniform two-sided window claims cannot serve as originality evidence before their validity is repaired.

Candidate contributions for further checking are the specific canonical-coordinate, uniform-in-round regularization barrier; its fixed-verifier comparison with structured recovery; and a rigorous size-uniform bridge-preserving schedule if proved. None has received exhaustive prior-art clearance or independent human certification. The finite-n directed-rounding certificate is concrete evidence for one instance, not a general theory of self-improvement.

Next novelty gate: read closest papers' full theorem statements and hypotheses, not merely abstracts, and map each C1-C6 claim to an exact antecedent or a precise difference. The table is a triage result, not a novelty certificate.

## Stronger finding: C6 is a fixed-event EM specialization

For fixed S, observe only Z=1{Y in S}=1, with latent Y. The E-step gives p_theta(Y|S); the (penalized) M-step is exactly regularized M-projection. Hence generic potential monotonicity and the inverse-complete-curvature times conditional-curvature Jacobian belong to EM/CCCP theory. This is an exact algebraic identification, not only similarity of terminology. The paper now includes the mapping, an exact gain decomposition, and citations to Dempster--Laird--Rubin (1977) and Yuille--Rangarajan (2003). Fixed S and fixed penalty are essential; arbitrary curricula do not share a fixed observed objective. Specific finite-space examples and quantitative barriers still require individual novelty checks.

Primary sources inspected: https://cs.brown.edu/courses/csci1820/spring-2022/resources/Dempster_Laird_Rubin_1977.pdf and https://www.cs.jhu.edu/~ayuille1/pubs/ucla/A177_ayuille_NC2003.pdf .

## Spectral refinement and novelty scope

The positive construction now also has a standard spectral sample-splitting refinement with O(n log(n/delta)) proposals. This strengthens the explicit same-oracle comparison, but is not asserted to introduce spectral initialization or moment recovery. Its proposal rate is within a logarithmic factor of the elementary linear binary-feedback identification bound. Source for the concentration tool: Joel A. Tropp, User-Friendly Tail Bounds for Sums of Random Matrices, Foundations of Computational Mathematics 12:389-434 (2012), https://tropp.caltech.edu/papers/Tro11-User-Friendly-preprint.pdf .


Ordered-strip gain refinement: treat the local Gaussian Laplace limit and Gaussian upper-tail mean as classical tools. The new lemma supplies their self-contained uniform application to this iteration; no standalone novelty claim is made for the CLT or quantile functional.


## Birth identities, convex ordering, and older Markov-field EDAs

Primary sources checked: [Daly, Lefevre, Utev (2012)](https://arxiv.org/pdf/0912.1448), Sections 1 and 3.1, gives the birth-death stationarity operator and sign-change criteria for convex ordering. Treat those proof ingredients as classical. The manuscript gives its own specialized lower-tail covariance bound with a folded-shell error term; this search does not certify that bound is new. Publisher metadata: AAP44(2):343-372, doi10.1239/aap/1339878715.

[Shakya's 2006 DEUM thesis](https://www.sidshakya.com/Publications/thesis.pdf), abstract and Chapter7, develops Markov-field estimation-of-distribution algorithms, applies them to Ising optimization, and controls temperature. Thus global Ising configurations, graphical-model updates, and annealing are established ideas. The exact regularized quantile theorem here requires comparison at the theorem/assumption level; no first general EDA/Ising claim is justified.

Search also surfaced a 2026 Nature paper titled Discrete distributions are learnable from metastable samples. The official page could not be retrieved; this remains a lead, not verified evidence or an integrated citation.

## IGO theorem-level comparison (2026-11-28)

- Akimoto and Ollivier, [Objective Improvement in Information-Geometric Optimization](https://arxiv.org/html/1211.3831), Theorem 6 / Corollary 7: unique ideal IGO-ML maximizer and truncation selection, step in (0,1], give quantile nonworsening. Discrete level-set mass permits equality. Proposition 11 adds one-step high-probability improvement as population tends to infinity, assuming a nonstationary ideal update and finite second moments of score derivatives. Required population can depend on the current parameter and objective. Thus unpenalized full-step refitting and generic one-step consistency are prior art; this statement supplies no dimension-uniform polynomial budget.
- Ollivier, Arnold, Auger, Hansen, [JMLR 18(18):1--65 (2017)](https://www.jmlr.org/papers/v18/14-467.html): the established IGO framework includes cross-entropy/IGO-ML and discrete graphical families. Global coupled sampling alone is not a novelty claim. Metadata verified at the journal.
- Guilmeau, Chouzenoux, Elvira, [arXiv:2402.01277v3](https://arxiv.org/html/2402.01277v3), Corollary 1: positive divergence decrease implies quantile nonworsening under its stated weighting conditions; strictness needs extra assumptions excluding atoms. Section 3.1.4 discusses noise absorbed into the divergence margin. Our discrete scores have atoms, so continuous-CDF strictness/rate claims cannot be imported. Generic divergence-to-progress reasoning belongs to prior art.

Mapping boundary: our canonical Euclidean penalty is not IGO smoothing. A penalized optimizer need not improve the unpenalized divergence, so quantile monotonicity cannot simply be applied at positive penalty. Conversely, our theorem must not be advertised as inventing quantile projection or finite-population consistency. Candidate added content remains the particular regularization barrier, same-verifier update comparison, and uniform polynomial-proposal target/bridge theorem. None is yet certified original. The new bibliography and introduction now reflect these antecedents.

## Requested 2026 comparators: exact assumptions and cost units

[Huang et al., 2602.14872v3](https://arxiv.org/html/2602.14872v3): Assumption 3.4 fixes a pretrained one-step MLP; equations (11), (14) study population policy gradients. Theorems 5.1/5.2 distinguish delayed versus relay learning through horizon ratios. These are already positive/negative training-dynamics results. Different objects here are canonical moment-projection barriers and empirical quantile stability. Our informative intermediate feedback is an additional assumption, not a general advantage over their terminal-reward setting.

[Rajaraman et al., 2606.27721v1](https://arxiv.org/html/2606.27721v1): Section 2.1.2 assumes the true transition lies in the class and an exact next-token fitting oracle. Theorem 4.2 uses short-block reference coverage to learn long semiautomaton computations. Its sample count measures prompts; query and generated-state budgets are separate, and update arithmetic is excluded (Remark 2.10). Our count measures raw configuration proposals. These rates cannot be ranked without matching units and oracle costs. Our known planted class and exact fitting oracle are also substantial structural assumptions.

The earlier source-check pass recorded the titles and author lists as matching the arXiv records. A fresh local cross-reference has found that the manuscript abbreviates the Foster coauthor differently across these two entries (`D. J. Foster` in 2603.18325, `D. Foster` in 2606.27721). No local primary-paper copies or metadata records are available to resolve whether that difference reflects the arXiv author strings or a bibliography inconsistency. Treat exact author-list verification for these two entries as open until checked against the primary records; do not silently normalize the initials. This comparison establishes differences, not superiority or novelty clearance. Neither result directly states our canonical-floor or target/bridge theorem; absence of a direct statement is not proof that their methods or other literature cannot imply it.

## Learning from satisfying assignments

[De, Diakonikolas, Servedio (SODA 2015)](https://www.cs.columbia.edu/~rocco/Public/soda15-full.pdf), Section 1.2 and Corollary 69: learning a sampler close in total variation to an unknown quadratic-threshold conditional law is cryptographically hard for the general class. Our endpoint recovery uses a known rank-one sign subclass, constant acceptance, and membership feedback, so this hardness theorem is not a lower bound for our algorithm. It prevents extrapolating our example into a general quadratic-verifier learning principle. Metadata verified against the authors' paper and institutional published-version record; added to the introduction and bibliography.

The continuous-background lead is now closed at theorem level: [Canonne, De, Servedio, arXiv:1907.01619v1](https://arxiv.org/html/1907.01619v1), Theorem 6 (restated as Theorem 24), learns in TV a degree-2 PTF satisfying-assignment law under a known standard-normal background, provided the satisfying mass is at least `2^{-n}` (and with its stated approximation/algorithmic assumptions). It uses conditional samples from that law. Our Boolean construction instead uses uniform Rademacher proposals, a specific rank-one sign verifier, a supplied membership bit, and a recovery objective whose output concentrates on a target pair that has exponentially small mass under the accepted law. The Gaussian theorem therefore neither directly states nor directly subsumes this Boolean result; it is nevertheless close prior art on learning quadratic-threshold truncations and must be cited. This comparison does not establish originality. Searches for Rademacher one-bit phase retrieval likewise have not established direct theorem subsumption; missing search hits are not originality evidence.

## Classical CE limiting behaviour

[Costa, Jones, Kroese (2007)](https://people.smp.uq.edu.au/DirkKroese/ps/CEconv.pdf), Algorithm1 and Theorems1--3, analyze smoothed Bernoulli-product elite updates. They distinguish eventual optimal-candidate generation from limiting concentration. Their smoothing sequence is not our canonical L2 penalty or acceptance fraction. Theorems1/2 give infinite-horizon conditions; they do not directly supply the growing-n target/bridge guarantee here. Our balanced-endpoint rare-event paragraph is now explicitly attributed as an illustration of an established distinction, with its model-specific fitted exponent derived separately. Publisher metadata verified: ORL35(5):573--580, doi10.1016/j.orl.2006.11.005.

Further lead: Sanokowski, Sun, Khadiv, A Novel Family of Zero-Order Optimization Algorithms derived by the Bayesian Learning Rule (OpenReview workshop PDF). Its abstract includes Gaussian L2-regularized CEM variants. No theorem-level comparison completed yet; do not claim regularized CE updates themselves are new.

Follow-up: direct retrieval of this OpenReview PDF returned a browser-verification page; search-index text confirms the abstract but is insufficient to identify the exact penalized variable/objective. Comparison remains open, with no claimed subsumption or exclusion. For any future comparison, match KL direction, penalized variable, feature coordinates, averaged versus summed data loss, and dimension normalization before comparing numerical regularization thresholds.

New comparison target: critical_rescue_scale.tex derives a model-specific endpoint exponent kappa^2/(16s_alpha^2) at canonical penalty kappa/sqrt(log n), with equality excluded. The Gaussian tail mean and drift/barrier reasoning are classical tools. Whether the specific endpoint separation is already implied by CE/EDA analyses remains unchecked; no first-result or novelty certification is attached to it.

## Stronger inverse-Ising overlap: exact moment equivalence

Derived directly from the manuscript's symmetry: for n>=5, accepted q has zero fields and pair moments r s_i s_j, 0<r<1. There is a unique finite beta_eff with R_n(beta_eff)=r. Thus q and a gauged CW model have identical full linear/pair statistics, and unregularized M-projection returns that model. Hard zeros in q do not distinguish the recovery problem at the estimator's statistical level. The positive recovery construction should be treated as a standard structured inverse-moment tool, not a new general learning principle.

Read [Jayakumar et al. v2](https://arxiv.org/html/2602.12449v2), Introduction and Section2.4 / Theorem4. Their known-graph result uses neighbourhood moments up to degree D+1; on a complete graph this is not a dimension-independent low-order table. Their general method can require higher moments that need not match between q and p_beta_eff. Consequently no direct substitution of our accepted samples into their full estimator is justified by pair-moment equivalence alone. This narrows the exact comparison; it does not certify our recovery theorem as original.

Scope clarification from the primary v2 text: this paper already solves a substantial neighboring inverse-learning problem. It learns parameters of a correctly specified quadratic Ising/Gibbs model from an approximate table of moments, using a moment-based approximate-gradient interaction-screening algorithm; the generic theorem requires order O(gamma+log(1/epsilon)) moments, while the known D-regular graph theorem restricts the table to local moments of order D+1. It does not analyze an unknown verifier-selected truncation of a uniform proposal, iterative self-generated data, or a fixed population M-projection feedback loop. Therefore the manuscript must not present moment recovery, in general, as new. Its remaining candidate distinction is the exact verifier/proposal/update geometry and the paired obstruction/recovery bounds under stated access assumptions; priority and reduction checks remain open.

## Answer to the broad self-improvement question

The broad question is not an untouched problem, and no universal answer follows from this manuscript. Prior work already gives model-specific positive and negative training-dynamics results: Huang et al. analyze RLVR on compositional tasks with a specified pretrained one-step MLP and population policy gradients, deriving relay learning and grokking-type plateaus across difficulty spectra; Rajaraman et al. give compositional coverage-expansion guarantees for semiautomata under a realizability and exact-fitting setup. Ising work separately studies recovery from metastable samples and from limited moment tables. These results cover important slices of “self-generated attempts, verification, and updating,” but their state spaces, data access, update rules, and structural assumptions differ.

Accordingly, the defensible status is: parts of the question are already solved under specialized assumptions; the universal condition sought in the user's formulation remains open. This paper's current candidate results are theorem-specific statements about a planted Ising/Boolean-filter model and supplied feedback. They do not establish necessary-and-sufficient conditions for general models, neural reasoning systems, or arbitrary self-training loops. The contribution should be judged by whether the exact finite-size barriers, rescue schedule, and access-matched comparison survive independent proof review and a complete prior-art search, not by claiming the umbrella problem has been solved.

## Direct coverage-collapse / reset antecedent

Primary-source audit of Huang, Jiang, Kakade, Malladi, Krishnamurthy and Foster, [arXiv:2611.14467v1](https://arxiv.org/html/2611.14467), Sections 2–4 and Theorems APMD / PPO-NoClip confirms a very close umbrella-level antecedent. Their Section 2.1 constructs a tabular-softmax REINFORCE lower bound with fixed-base KL (including zero regularization): the base response coverage is at most 6, yet an epsilon-optimal iterate requires exponentially many gradient steps in `1/sqrt(epsilon)` after coverage has collapsed. Their APMD result then resets the KL reference to the current policy at each outer step and proves coverage preservation under an inner-KL-accuracy condition; for softmax-linear policies with reward linear in the same features, the PPO-NoClip corollary gives sample/step costs polynomial in the base coverage and accuracy. They also prove corresponding results for squared-loss Kimi/Rebel-style updates.

This is prior art for the broad principle “fixed-reference regularization can lose useful coverage; local updates with a moving reference can restore progress.” It materially narrows any novelty claim about coverage collapse, regularization, or reset-based recovery. It does not directly subsume the manuscript's canonical Ising quantile-filter (M)-projection theorems: the update, objective, feature assumptions, and success metric differ. In particular, for the uniform planted endpoint problem here, the APMD coverage parameter is `C_base=1/p_0(G)=2^{n-1}`, so a bound polynomial in `C_base` is exponential in `n`; it does not provide the manuscript's polynomial-proposal recovery from a constant-probability intermediate verifier. Conversely, the paper's reset guarantee is not an impossibility theorem for our M-projection or a matching finite-size two-block bridge theorem. This is a precise non-subsumption argument, not novelty clearance.

## Direct narrative antecedent: metastable Ising learning

[Jayakumar, Lokhov, Misra, Vuffray, 2410.13800v4](https://arxiv.org/html/2410.13800v4), Conditions1/2, Theorems1/3 and SectionIV.2, was retrieved after the publisher route failed. It assumes iid samples from a strongly metastable distribution of a reversible chain. Coupling recovery has a bias depending on eta/omega_P and interaction width. Its CW illustration compares global MLE with conditional learning. The broad same-data/different-fitting narrative therefore predates our paper. We have not verified its metastability hypotheses for our accepted laws, and it does not justify arbitrary biased samplers in our quantile loop. Exact quantitative subsumption remains unresolved.

Follow-up direct calculation now in structured_recovery.tex: for q=uniform conditioned on |S|>sqrt(n), matched to its finite CW model, every kernel satisfying the spin-flip lower bound has eta(P,q)/omega_P >= c sqrt(n). A boundary shell has q-mass Omega(n^-1/2), at least n/2 outward flips, and bounded-away-from-zero target conditional flip probabilities. Thus the cited theorem's coupling-bias upper bound is vacuous in this direct identification. This is not a lower bound on actual pseudo-likelihood error or an exclusion of all other reductions. Narrative overlap remains; specific theorem subsumption is not established.


## 2026-11-28: fixed-verifier slowdown antecedents

Primary-source comparison: Daskalakis, Tzamos and Zampetakis (AISTATS 2018), Section 6, gives numerical slow examples for binary naive Bayes; its Power EM results give theoretical acceleration guarantees. Do not recast the Section 6 plots as an exponential-in-dimension lower-bound theorem. Official metadata: https://proceedings.mlr.press/v84/daskalakis18a.html .

Ma, Chen, Jin, Flammarion and Jordan (PNAS 2019), Section 3 and Supplement D.2, analyzes constructed Gaussian-mixture EM complexity with particular data, variances, initialization and accuracy. General exponential EM difficulty therefore predates this manuscript. Primary text: https://arxiv.org/html/1811.08413 ; DOI 10.1073/pnas.1820003116.

Current fixed-verifier proposition instead uses monotone scalar inversion and an exponentially small rejection probability on a compact ordered strip, uniformly over nonnegative penalty schedules, to bound endpoint mass from uniform initialization. These differences prevent a direct theorem substitution; they do not establish novelty. The fixed-event conditioning protocol differs from fixed-fraction quantile selection. The new proposition remains a written proof requiring independent review; no empirical-update lower bound follows.


## 2026-11-28: continuous truncation theorem comparison

Closed the earlier abstract-only lead: Canonne--De--Servedio, arXiv1907.01619v1, Theorem6/24, uses conditional Gaussian samples to learn a quadratic-threshold truncated law in TV; event mass is at least2^-n. Primary theorem: https://arxiv.org/html/1907.01619v1 . Its background and objective do not directly subsume the Boolean endpoint construction. Metadata matches the arXiv record.

Added an elementary objective separation to structured_recovery.tex: initial accepted q has q(G)<=60*2^(1-n); the recovery output with endpoint mass>=1-epsilon therefore has TV(output,q)>=1-epsilon-60*2^(1-n). Conversely TV(p',q)<=eta gives only p'(G)<=eta+60*2^(1-n). These inequalities distinguish output objectives, without excluding adaptation of prior estimation methods or claiming new recovery principles. No novelty clearance is inferred.


## 2026-11-28: verified-demonstration entropy regularization

Added Dhanakshirur--Ousherovitch--Tewari, arXiv2609.30572v1, Theorem4.5 comparison; see manuscript for hypotheses and the non-subsumption argument. Primary source: https://arxiv.org/html/2609.30572v1 . Authors/title match the arXiv record. Broad CE/verifier-risk mismatch is prior art, not our novelty claim.

Sanokowski--Sun--Khadiv BLR/regularized-CEM full-PDF comparison remains incomplete: direct OpenReview access returned a browser-verification page; indexed primary text confirms the general topic but not the exact penalty equations or theorem scope. Do not assert its L2 objective equals or excludes our canonical ridge. This is an access-limited literature lead, not a completed novelty check.


## 2026-11-28: theorem-level comparison with BLR-regularized CEM

Read the primary OpenReview workshop PDF, lines/sections II and III (OpenReview PDF text extraction): https://openreview.net/pdf/f160816ba7c919be957473d16e1e391a23eb1df4.pdf . It defines a tempered cost target times a Gaussian prior, with prior covariance tildeSigma_p=alpha Sigma_p, and objective beta E C + KL(p_theta||p_prior)-H(p_theta). Replacing costs by normalized elite utilities recovers CEM; diagonal-Gaussian equations give mean pull toward prior mean and a modified variance, with optional momentum. Therefore regularized CEM/Gaussian-prior elite refitting is prior art. Metadata title and three authors agree with the PDF; cited as OpenReview workshop manuscript, not represented as a journal theorem.

Our canonical-coordinate objective lambda||theta||^2 for an Ising exponential family is a different stated penalty and the manuscript's theorem contributions are model-specific barrier/bridge bounds. However, do not claim universal mathematical inequivalence: fixed-covariance Gaussian coordinate maps may turn quadratic penalties into Gaussian priors, and no exhaustive equivalence classification was done. Revised literature paragraph explicitly limits the distinction to formulations/analyzed guarantees and disclaims novelty of regularized CEM itself.

This reduces novelty risk but does not clear priority for the fixed-verifier exponent or full empirical bridge theorem. Exact BLR source text shows modified mean/diagonal variance updates, not a theorem matching these asymptotic Ising results.


## 2026-11-28: normalization check after Gaussian-prior CEM comparison

Rechecked the manuscript's canonical normalization against the new prior-art comparison. Multiplying features by s_n changes the ridge coefficient to lambda'/s_n^2; a summed weighted NLL with coefficient lambda_sum becomes lambda_sum/W; dimension-averaged lambda_avg||theta||^2/d becomes lambda_avg/d. Thus a nominal constant software coefficient cannot be compared to BLR's prior precision or our lambda without converting conventions. Current comparison avoids claiming a direct threshold transfer and points to these transformations. The BLR paper's parameterization includes Gaussian mean/covariance and a prior; no exact universal map to the full Ising canonical coefficient has been established.


## 2026-11-28: clarify Gaussian location overlap

The related-work text now explicitly recognizes that, in a fixed-covariance Gaussian location family, a quadratic natural-parameter penalty and a Gaussian prior both yield shrinkage of the fitted mean. This common special case is not claimed as novel. Our stated theorem scope is the complete Ising sufficient-statistic family with pair interactions and its trajectory/bridge guarantees. No universal non-equivalence claim is made.


## Matched one-step empirical comparison: novelty boundary

The new same-proposal one-step proposition is a direct composition of three standard ingredients: concentration of a bounded sufficient-statistic vector, strong-convexity/Lipschitz stability of a ridge-regularized exponential-family fit, and the previously stated rank-one sign estimator. The manuscript should not claim any of those as a new general method. Its narrower statement is a same-stream separation for this planted Boolean verifier: the generic full-feature ridge fit of the accepted empirical law remains exponentially diffuse at a fixed canonical penalty floor, even with a larger accepted batch, while an explicit rank-one extrapolation succeeds from the prefix. A literature-priority check for this exact combination remains open; no browser or external search was used in this update.
