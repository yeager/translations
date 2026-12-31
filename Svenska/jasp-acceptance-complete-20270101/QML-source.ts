<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE TS>
<TS version="2.1">
<context>
    <name>AnalyzeAttributePlan</name>
    <message>
        <source>Single Sampling Plan</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Assess attribute plan</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Multiple Sampling Plan</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Assess sampling plan</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>AnalyzeVariablePlan</name>
    <message>
        <source>Lot size (N)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Sample size (n)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>k</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Standard deviation (historical) known</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Assess variable plan</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>BayesianSSMforAS</name>
    <message>
        <source>*Bayesian State-Space Sampling* performs acceptance sampling with a Bayesian state-space model for defect rates over lots.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Data Requirements</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Use one row per lot. Rows are sorted by Lot Number, and the current lot is the one with the largest number. Duplicate lot numbers are rejected. If further items from the same lot are inspected, update its existing Sample Size and Defect Count rather than appending another cumulative-inspection row.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Lot numbers determine order only. Their spacing does not change the state-transition variance: lots numbered 1, 2, 3 and lots numbered 1, 10, 100 have the same model transitions when their data are otherwise identical.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Defect Count, Sample Size and Lot Size must be finite, nonnegative whole numbers, with Defect Count ≤ Sample Size ≤ Lot Size. Fractional values are rejected rather than truncated; counts must be smaller than 2,147,483,647 to fit the implementation&apos;s integer indexing. Zero inspected items, zero observed defects, all inspected items defective, and full inspection are supported. A zero-size lot is allowed only with zero inspected items and zero observed defects; it still occupies a position in the state sequence. A single lot is supported without a predictor.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Every assigned column must be complete. A missing or non-finite value in Lot Number, Defect Count, Sample Size, Lot Size, or an assigned covariate stops the analysis with an error naming the affected field; no acceptance decision is produced. Lots are not automatically dropped, and missing values are neither imputed nor treated as zero. Unassigned columns do not affect the analysis. For a genuinely uninspected lot, enter Sample Size = 0 and Defect Count = 0; do not replace an unknown count from an inspected sample with zero.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>With covariates, at least two lots are required, and every selected covariate must contain varying, finite numeric values. Each covariate is centered at its own mean and divided by its own sample standard deviation over all supplied rows, without weighting by sample size. Appending lots can change this scaling and hence the meaning of a one-SD effect. The Model section explains the coefficients and their priors.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The analysis rejects linearly dependent covariates, such as duplicate variables or a variable that is an exact linear combination of the others after centering. Remove redundant covariates before fitting. Strongly correlated covariates can still be difficult to distinguish, and covariates that track time can be difficult to distinguish from changes in the latent baseline. For short series, use a small number of covariates with a clear substantive purpose.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Updating Data and Refitting</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Each fit uses all supplied lots jointly. To inspect more items from the current lot, update its cumulative Sample Size and Defect Count in the existing row and rerun the analysis. Append a row only for a new lot. The interface does not automatically inspect items or run an item-by-item optional-stopping loop.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Changing the supplied data, covariate assignments, priors or MCMC settings requires a new fit of the supplied series. Changing quality limits, decision thresholds or displayed outputs reuses the fitted posterior samples; it does not change the model posterior.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Output</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>- **Posterior Summary (Current Lot)**: observed defects, posterior predictive summary, and acceptance decision. A decision-specific note explains the proposal using the selected probability thresholds; the calculated probabilities remain in the table.
- **Predictor Coefficients** (automatically shown when covariates are included): posterior mean, median, and equal-tailed 95% credible interval (2.5th and 97.5th percentiles) for each coefficient. These describe changes in the log-odds of a defect per one SD increase in the covariate, holding the latent baseline and other covariates fixed.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Decision Rule</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>AQL and RQL are defect **proportions**, entered between 0 and 1. For example, an AQL of 0.025 corresponds to 25 defects in a lot of size 1,000. Let %1 be the total number of defects in the current lot, %2 its size, and %3 all supplied observations. The decision uses the posterior predictive probabilities</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Let a be the **Acceptance threshold** (default 0.10) and r the **Rejection threshold** (default 0.05). The result is:</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>- **Consider to Accept** if H &amp;lt; a.
- **Consider to Reject** if H &amp;gt; a and L &amp;lt; r.
- **Consider to Continue** otherwise.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The fields beside **Accept if** and **Reject if** set a and r, respectively. The rejection label also displays the current value of a, so both required conditions are visible.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>All inequalities are strict. In particular, H = a gives Continue. Counts exactly at a quality limit are excluded from its corresponding strict tail. Products within floating-point precision of an integer are treated as that integer; genuinely fractional count limits are not rounded. These probabilities concern the total defects in the finite lot, including observed and uninspected items, rather than the latent defect probability alone. The count-based expressions also apply to a zero-size lot, for which a defect proportion is undefined.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The thresholds express model-based posterior decision criteria. They do not by themselves guarantee frequentist producer&apos;s or consumer&apos;s error rates across repeated samples.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Plots</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Reading the State Trajectory</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The trajectory shows the lot-specific defect probabilities, including any covariate contributions. It conditions on all supplied observations. Estimates for earlier lots therefore use later supplied observations as well: this is **smoothing**. They can change when more lots are added and should not be read as the estimates or decisions that would have been available when each earlier lot was inspected. The current lot is the last lot in the supplied sequence; its prediction uses observations available in that dataset.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Prediction for the Current Lot</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>For current lot %1, with %2 total items, %3 inspected and %4 observed defects, the model predicts the remaining defects %5 and total %6 as</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The posterior predictive distribution averages this conditional distribution over the posterior uncertainty in %1. It combines uncertainty about the defect probability with binomial variability among the uninspected items.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The predictive plot displays approximately the central 99.8% range (0.1st–99.9th percentiles), expanded to include AQL/RQL count limits and rounded axis limits. Very small tails may fall outside the displayed range. The bins contain equal numbers of whole defect counts, with one bar per count for short ranges. Bars show the probability mass in each bin and are **not renormalized** after selecting the display range. The summary probabilities and decision always use the full predictive distribution, including any undisplayed tails.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Valid predictions range from the observed defect count to that count plus the number of uninspected items; a fully inspected lot has probability one at its observed total. If predictive draws are missing, non-finite, noninteger or outside this range, or their probabilities do not sum to one, the analysis reports an error instead of an acceptance decision. A divergent transition alone does not make a predictive draw invalid; these draws are retained and their computational warnings should be investigated.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Predictor Coefficient Plots</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The coefficient density plots use all posterior draws and extend beyond the sampled range so that the tails approach zero. The default axes also include zero as a reference. Adjusting the axes changes the display, not the posterior draws or coefficient summaries. With weakly identified effects, Cauchy tails can make coefficient means and SDs unstable or undefined. Inspect the computational diagnostics and assess prior sensitivity before interpreting such summaries.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Model</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>For lot %1, let %2 be its observed defects, %3 its inspected items and %4 its latent defect probability. The observation model is</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Let %1 denote the initial baseline probability (the %2 prior controls in the interface) and %3 the baseline log odds. Across lots,</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>with innovations</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The second argument of %1 is its variance. The regular component has SD %2, the **baseline innovation scale** estimated from the data. The broad component has SD %3 and accommodates larger changes. Both are centered at zero, allowing quality to improve or deteriorate. The baseline scale is not the SD of the entire mixture.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The mixture weight %1 and additional spread %2 are fixed model settings; %2 is on the logit scale. Conditional on the shared baseline scale, innovations are independent draws from this mixture. A particular transition can receive stronger posterior support for the broad component, but the shared prior weight stays at 0.05. The model does not estimate probabilities of switching between persistent regimes.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Without predictors, %1. With %2 numeric covariates,</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>where %1 is covariate %2&apos;s sample SD over the supplied lots and each coefficient %3 is shared across lots. Equivalently, the vector of log odds is %4, where %5 contains the standardized covariate columns. No additional intercept is included because the latent baseline already supplies it.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>A one-SD increase in covariate %1 changes the log odds by %2, holding the other covariates and the baseline fixed; it multiplies the odds by %3. In this mode, %4 is the first lot&apos;s baseline probability when all covariates are at their means, and its actual defect probability also includes the combined covariate contribution.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Priors</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The following priors are independent. Their hyperparameters are adjustable in the Model section.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>| Parameter | Prior | Default settings |
|---|---|---|
| Initial baseline probability %1 | Beta | Shape parameters 1 and 1 (uniform) |
| Baseline innovation scale %2 | Half-normal | Scale 1 |
| Each predictor coefficient %3 | Independent Cauchy, centered at zero | Common scale 0.707 |</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Adding covariates can broaden the prior on their combined contribution to the log odds even when the individual coefficient scale stays unchanged. The model does not automatically increase shrinkage as more covariates are added. Choose covariates and priors using relevant process knowledge and assess sensitivity when the series is short or effects are weakly identified.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>MCMC Diagnostics</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Check computational diagnostics before interpreting the results. Select **MCMC Diagnostics → Diagnostic report** to see the full report. The checks run even when this option is off, and any warnings remain visible alongside the results. All retained post-warmup draws are used, including those associated with divergent transitions. Warnings qualify the posterior summaries and decisions; they do not remove draws or suppress these outputs.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The checks assess all sampled parameters: the initial baseline log odds (`mu1`), baseline innovation scale, variables used to construct the innovations (`z_raw`), and every predictor coefficient when present. They report divergences, maximum-treedepth hits, rank-normalized split R-hat (the maximum of its folded and unfolded versions), bulk ESS, tail ESS, and per-chain E-BFMI. RStan&apos;s `Rhat()`, `ess_bulk()` and `ess_tail()` functions calculate the mixing diagnostics from iteration-ordered chains. E-BFMI is `mean(diff(energy)^2) / var(energy)`, calculated separately for each chain.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Warnings flag any retained divergence or treedepth hit, R-hat at or above 1.01, bulk or tail ESS below 100 times the number of chains, and E-BFMI below 0.3. These are screening thresholds, not guarantees of convergence. Divergences and poor mixing can compromise estimates; treedepth saturation can reduce efficiency. See [Stan&apos;s diagnostic guidance](https://mc-stan.org/learn-stan/diagnostics-warnings.html) for investigation and remedies.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>A single chain cannot establish between-chain agreement, so the rank-normalized split R-hat check is unavailable. At least six retained draws per chain are required before computing the mixing diagnostics; this is only a computational minimum. Constant or non-finite sampled-parameter chains and missing diagnostics trigger explicit qualifications. Constant generated quantities, such as a known total after complete inspection, do not by themselves indicate sampler failure. Unavailable checks should not be interpreted as evidence of convergence.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Defect Count</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Observed defects in each sampled lot.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Sample Size (Tested Items)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Number of tested items per lot.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Lot Size (Total Items)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Total items per lot.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Lot Number</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Unique numeric sequence/order index for each lot, with measurement type **Scale** or **Ordinal**. Ordinal columns must have numeric labels; their numeric values determine the order, regardless of category-level order. Ordered text labels are not supported.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Unique numeric index giving the order of the lots (Scale, or Ordinal with numeric labels).</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Covariates (Optional)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Assign one or more numeric covariates to include their additive effects in the model. Leave this field empty to fit the model without predictors. Adding or removing a covariate refits the model. The common coefficient prior scale can be set under Model before assigning covariates; coefficient plots and diagnostic controls are shown when covariates are assigned. Categorical predictors and interaction terms are not supported.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Optional numeric covariates with additive effects in the model; leave empty to fit without predictors.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Quality levels and thresholds on posterior predictive probabilities that determine the decision: Consider to Accept, Consider to Reject or Consider to Continue.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Quality Levels</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Acceptable quality level (AQL)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Acceptable quality level (AQL), expressed as a proportion defective between 0 and 1.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Rejectable quality level (RQL or LTPD)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Rejectable quality level (RQL), also called the lot tolerance percent defective (LTPD). Enter a proportion between 0 and 1 (for example, 0.10 means 10%).</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Accept if P(above RQL) &lt;</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Acceptance threshold a (default 0.10). Consider to Accept when H &amp;lt; a, where H is the posterior predictive probability that the total defects in the current lot exceed RQL times its size.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Acceptance threshold a (default 0.10): Consider to Accept when P(above RQL) is below a.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Reject if P(above RQL) &gt; %1 and P(below AQL) &lt;</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Rejection threshold r (default 0.05). Consider to Reject when H &amp;gt; a and L &amp;lt; r, where H is the posterior predictive probability that total defects exceed RQL times the lot size and L is the probability that they are below AQL times the lot size. Equality to the acceptance threshold gives Continue.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Rejection threshold r (default 0.05): Consider to Reject when P(above RQL) exceeds the acceptance threshold a and P(below AQL) is below r.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Continue sampling if neither rule is satisfied.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Plot the defect-rate trajectory, the prediction for the current lot and posterior distributions.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Latent state trajectory</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Defect-rate state trajectory over lots: posterior means with pointwise 95% credible intervals.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Posterior predictive for current lot</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Posterior predictive distribution of total defects in the current lot: observed defects plus predicted defects among its uninspected items. It cannot contain fewer defects than already observed; after inspecting the entire lot, its total defect count is known.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Posterior predictive distribution of total defects in the current lot, including its uninspected items.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Posterior for latest defect rate</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Posterior distribution of latest defect rate.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Posteriors for predictor coefficients</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Posterior distributions of predictor coefficients, labeled by covariate.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Priors for the initial baseline probability, the baseline innovation scale and the predictor coefficients.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Initial Baseline Probability</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Beta prior for the first lot&apos;s defect probability without predictors, or its baseline probability when all covariates are at their means.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>θ₁ alpha</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>First shape parameter of the beta prior for the initial baseline probability. The default shape parameters are 1 and 1, giving a uniform prior.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>θ₁ beta</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Second shape parameter of the beta prior for the initial baseline probability. The default shape parameters are 1 and 1, giving a uniform prior.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Baseline Innovation Scale</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Half-normal prior scale</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The **Half-normal prior scale** is the SD of the underlying zero-centered normal distribution before restricting it to positive values; it is not the SD of the resulting half-normal distribution. This control sets the width of the prior for %1, which is estimated from the data. The half-normal prior favors smaller baseline scales while allowing larger values.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Scale of the half-normal prior on the baseline innovation scale (SD of the underlying normal before truncation).</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Predictor Coefficients</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Cauchy scale</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Common scale of the independent zero-centered Cauchy priors for the predictor coefficients. You can set this before assigning covariates. Each coefficient is the change in log odds per one standard deviation increase in that covariate, holding the other covariates and baseline fixed.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The **Cauchy scale** control applies separately to every coefficient; the coefficients are not constrained to be equal. Each prior is expressed per one SD of its covariate. In original covariate units, the coefficient is %1, and its prior scale is the chosen Cauchy scale divided by %2. Because covariates are standardized over the supplied dataset at each fit, appending lots can change these original-unit priors.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Common scale of the zero-centered Cauchy priors on the predictor coefficients, per one SD of each covariate.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Computational diagnostics for the sampler; warnings are shown even when these outputs are off.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Diagnostic report</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Show sampler and convergence checks for all sampled parameters.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Under **MCMC Diagnostics**, **Diagnostic report** displays the full computational diagnostic report and is off by default. The checks always run, and warnings about problems or unavailable checks are shown regardless of this option. **Overview table** separately displays posterior summaries and traditional MCMC diagnostics for the selected parameters.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Overview table</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Show the mean, SD, ESS, and R-hat for the selected parameters.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>The **Overview table** summarizes the parameters selected below it. **Sigma (state noise)** refers to the baseline innovation scale %1. This table&apos;s ESS (`n_eff`) and R-hat columns use RStan&apos;s traditional raw-draw ESS and unranked split R-hat, which differ from the rank-based diagnostics in the full computational report. Undefined diagnostics for constant generated quantities should not be read as successful convergence checks.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Selected Parameters</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Theta[t]</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Include the defect probability for every lot in the overview table.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Sigma (state noise)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Include the baseline innovation scale %1 in the overview table.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>y_pred (prediction)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Include the prediction for the total defects in the current lot in the overview table.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Beta (predictor coefficients)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Include the predictor coefficients in the overview table.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Advanced</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>MCMC</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Burnin</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Warmup iterations per chain.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Samples</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Post-warmup iterations per chain, before thinning.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Chains</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Number of parallel chains.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Thinning</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Thinning interval.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>With Thinning greater than 1, divergence and treedepth counts cover only retained transitions; events in omitted iterations cannot be counted. E-BFMI is unavailable because saved energies are not consecutive. Use Thinning = 1 for complete sampler checks.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Thinning interval; use 1 for complete sampler checks.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Seed</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Random seed.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Adapt delta</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Target acceptance probability for HMC adaptation (default 0.97). A higher value generally produces smaller integration steps and may help resolve divergences, at the cost of longer computation.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Max tree depth</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Limit on the depth of HMC&apos;s trajectory construction (default 15). Reaching this limit can reduce sampling efficiency; increasing it permits longer trajectories and can increase computation time.</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>BayesianSampling</name>
    <message>
        <source>Bayesian Sampling supports Bayesian planning and inference for acceptance sampling with a Beta prior on the lot proportion defective. The procedure text describes the hypotheses and workflow. Planning finds candidate sampling plans; inference updates the selected prior using the observed sample and predicts defects in the lot.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Numerical Details</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Bayes factors are calculated from log probabilities without clipping the hypothesis-region probabilities. Planning, acceptance numbers and evidence labels use these log-scale values. Differences within a small floating-point round-off allowance are treated as ties, so a numerical tie meets the selected target. Very large or small Bayes factors are displayed in scientific notation; displayed region probabilities may round to 0 or 1 without affecting the Bayes-factor calculation.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>For the two-region impartial prior, calibration checks the returned Beta parameters: the selected shape must hold strictly, and the location and probability below RQL must match their requested values within an absolute error of 1e-8. A failure is reported rather than using an approximate prior outside that tolerance.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>For the three-region impartial prior, two nested root searches match the cumulative probabilities at AQL and RQL to 1/3 and 2/3. All three resulting region probabilities must be within an absolute error of 1e-8 of 1/3. This is a numerical accuracy check, not a statistical uncertainty interval. The search has no fixed upper bound on the Beta parameters; very close quality limits can imply a highly concentrated prior. If numerical accuracy cannot be verified, an explicit calibration error is shown. Shape boundaries at alpha = 1 or beta = 1 are allowed only when the resulting prior also passes the same probability checks.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Beta-binomial count probabilities are evaluated using adjacent-count ratios and normalized over their full support. This avoids loss of precision for highly concentrated priors without changing the posterior predictive model.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>1. Planning</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>In the standard two-hypothesis workflow, planning targets evidence about whether the lot proportion defective is below the RQL.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>2. Inference</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Invalid sample counts, lot sizes or Bayes-factor targets produce an explanatory error; correcting the inputs restores the results.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Choose the quality limits, prior distribution, maximum sample size and minimum Bayes-factor target.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Quality Levels</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Acceptable quality level (AQL)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Acceptable quality level (AQL), expressed as a proportion defective between 0 and 1.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>For the default unimodal two-hypothesis impartial prior, AQL sets the mode (peak) unless a custom mode is specified. The prior assigns 50% probability below RQL and 50% above it. For a U-shaped impartial prior, AQL instead sets the interior minimum unless a custom minimum is specified. In the three-hypothesis workflow, AQL separates the Good and Middle regions.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Rejectable quality level (RQL or LTPD)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Proportion-defective threshold for unacceptable quality and the main threshold used in two-hypothesis planning and inference.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Also called the lot tolerance percent defective (LTPD). Enter a proportion between 0 and 1 (for example, 0.10 means 10%).</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Beta Prior</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Select a Beta prior for the lot proportion defective. The selected prior is used for both planning and inference.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Impartial (two-region)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Assigns 50% prior probability below RQL and 50% above it. Choose a unimodal prior with an interior peak or a U-shaped prior with an interior minimum between the endpoint peaks. The location defaults to AQL. Incompatible combinations produce an error; the analysis does not automatically change the shape, location or probability split.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Assigns 50% prior probability below RQL and 50% above it.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Two-region prior shape</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Both shapes assign half of the prior probability below RQL. For Unimodal (the default), the location is the peak and RQL must lie strictly between that mode and 0.5. For U-shaped, the location is the interior minimum and the minimum and RQL must lie on opposite sides of 0.5. Both the location and RQL must be strictly between 0 and 1.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>A location and RQL both equal to 0.5 leave infinitely many priors of either shape possible. Choose Custom to specify the desired parameters.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Unimodal places the prior peak at the location; U-shaped places an interior minimum there.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Unimodal</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>U-shaped</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Custom minimum</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Custom mode</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Two-region custom location</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>When unchecked, AQL is used as the location. Changing shape retains the location; incompatible combinations show an error.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Prior location</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>(default: AQL)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Location of the interior peak for Unimodal or the interior minimum for U-shaped, between 0 and 1. Switching shape retains this value.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Impartial (three-region)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Assigns one third of the prior probability to each of Good (below AQL), Middle (between AQL and RQL), and Bad (above RQL). The limits must satisfy 0 &lt; AQL &lt; RQL &lt; 1.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Three-region shape constraint</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Any shape (the default) applies no additional shape restriction. Alternatively, exclude U-shapes (alpha &gt;= 1 or beta &gt;= 1), or require both parameters to be at least 1. The equal-thirds prior must satisfy the selected constraint. Incompatible quality limits and shape constraints produce an error. Change the limits or constraint; the probability split is not changed.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Uses the equal-thirds Beta prior without additional shape restrictions.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Requires at least one of alpha or beta to be at least 1, allowing monotone priors but excluding U-shaped priors.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Requires both alpha and beta to be at least 1, also excluding monotone priors that have either parameter below 1.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Any shape</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Exclude U-shaped</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>α ≥ 1 and β ≥ 1</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Uniform</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Uses a Beta(1, 1) prior.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Custom</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Specify the two positive shape parameters of the Beta prior.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>α</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>First shape parameter (alpha) of the custom Beta prior.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>β</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Second shape parameter (beta) of the custom Beta prior.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Planning Criteria</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>(Max) sample size (n)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Maximum sample size searched when finding candidate sampling plans.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Bayes factor (min)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Minimum target Bayes factor in favor of a proportion defective below the RQL. This target is used for planning and for the acceptance number and target status reported under Inference. Equality meets the target; not reaching it does not by itself imply rejection. A target at or below 1 can be reached without evidence favoring a proportion defective below the RQL.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Minimum target Bayes factor in favor of a proportion defective below the RQL.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Output Options</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Plan table</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Show candidate sampling plans meeting the selected minimum Bayes-factor target within the maximum sample size.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Prior plot</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Plot the selected Beta prior. The plot remains available even if the sample-size limit and Bayes-factor target yield no feasible plan. Adaptive grids resolve narrow peaks and both tails. If the density diverges at 0 or 1, its curve continues beyond the finite vertical display range; this affects only the display, not probabilities or Bayes factors.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Plot the selected Beta prior.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Three-hypothesis BF table</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Show Bayes-factor comparisons for the Good, Middle and Bad regions defined by AQL and RQL.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Use the selected prior and observed sample to compute the posterior distribution, Bayes-factor evidence and posterior predictive lot-quality probabilities.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Posterior distribution</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Update the selected Beta prior using the sample size n and observed defectives d. Counts must satisfy 0 &lt;= d &lt;= n &lt;= N. The input fields retain inconsistent counts so that the analysis can explain the problem. If d exceeds n or n exceeds N, correct whichever entry was mistaken; dependent inference results return after the inputs are valid.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Update the selected Beta prior using the sample size n and observed defectives d.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Sample size (n)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Number of inspected items in the sample. This must not exceed the lot size.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Observed number of defectives (d)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Number of defective items observed in the inspected sample. This must not exceed the sample size.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Lot size (N)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Total number of items in the lot, including inspected and uninspected items.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Inference decision table</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Show posterior Bayes-factor evidence and target status. Evidence labels describe support for a proportion defective below versus at or above the RQL; whether the selected target is reached is reported separately. Both use the unrounded Bayes factor. The acceptance number c is the largest observed defect count at the specified inference sample size that meets the target. &quot;Not available&quot; means that no count meets it at that sample size.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Show posterior Bayes-factor evidence, target status and the acceptance number c.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Posterior plot</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Plot the updated Beta posterior and its Bayes-factor evidence and target status. Adaptive grids resolve narrow peaks and both tails. If the density diverges at 0 or 1, its curve continues beyond the finite vertical display range; this affects only the display, not probabilities or Bayes factors.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Plot the updated Beta posterior and its Bayes-factor evidence and target status.</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Posterior predictive distribution plot</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Plot the posterior predictive distribution of lot-level defectives, conditional on the observed sample data.</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>CreateAttributePlan</name>
    <message>
        <source>Lot size (N)</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>CreateVariablePlan</name>
    <message>
        <source>Lot size (N)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Standard deviation (historical) known</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>DecideVariableLots</name>
    <message>
        <source>Measurement</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Specify sample statistics directly (used if dataset is not available)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Sample size (n)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Sample mean</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Sample standard deviation</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>k                        </source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Specification Limits</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Lower specification limit (LSL)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Upper specification limit (USL)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Standard deviation (historical)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Quality Constraints</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Acceptable quality level (AQL)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Rejectable quality level (RQL / LTPD)</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>Description</name>
    <message>
        <source>Acceptance Sampling</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Sampling for acceptance</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Attribute Sampling</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Create Attribute Plan</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Analyze Attribute Plan</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Variable Sampling</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Create Variable Plan</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Analyze Variable Plan</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Accept/Reject Lots</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Accept/Reject Lots (k-method)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Bayesian Sampling</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Bayesian State-Space Sampling</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>Distribution</name>
    <message>
        <source>Distribution</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Binomial</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Hypergeometric</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Poisson</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>OutputOptions</name>
    <message>
        <source>Output Options</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Summary table</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>OC curve</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>AOQ curve (plan with rectification)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>ATI curve (plan with rectification)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>ASN curve</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>PlanMultiple</name>
    <message>
        <source>Lot size (N)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Number of stages</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Stage</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Sample size (n)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Acceptance number (c)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Rejection number (r)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>n %1</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>c %1</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>r %1</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>PlanSingle</name>
    <message>
        <source>Lot size (N)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Sample size (n)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Acceptance number (c)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Rejection number (r)</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>ProbDefect</name>
    <message>
        <source>Proportion Non-Conforming Items</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>From</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>To</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Step size</source>
        <translation type="unfinished"></translation>
    </message>
</context>
<context>
    <name>RiskPoints</name>
    <message>
        <source>Quality Constraints</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Acceptable quality level (AQL)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Rejectable quality level (RQL / LTPD)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Producer&apos;s risk (α)</source>
        <translation type="unfinished"></translation>
    </message>
    <message>
        <source>Consumer&apos;s risk (β)</source>
        <translation type="unfinished"></translation>
    </message>
</context>
</TS>
