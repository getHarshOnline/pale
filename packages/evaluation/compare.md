+++
description = "Compare changes separately and together under matched conditions, with independent acceptance evidence."

[guide]

+++

# Compare changes separately and together

What decision would a difference change? Agree with its owner on the starting version, proposed changes and fixed inputs. Before seeing results, record in the study protocol the eligible cases, primary measures, failures that rule out acceptance, how to assess uncertainty, the budget and when to stop. Check that the protected evidence suits the comparison and that you may use it.

For one change, vary only that component. For two, run matched cases with neither, each alone and both together. Identify the versions and settings. Keep the cases, budget, measurements and environment comparable. Report both single differences and the joint difference. Where subtraction makes sense, compare the joint difference with the sum of the two single differences and give the uncertainty. Show missing or invalid combinations. With only the original and joint results, the contribution of either change and their interaction remain open.

Who proposed the candidates, scored them and judged them suitable? Identify shared models, data, prompts and reviewers. If a generator or reward scorer supplies acceptance evidence, require a separate, tested check on protected evidence. Repeating or relabelling its judgment on tuned cases adds no independence. Keep generation scores, independent observations, unresolved criteria and the owner’s decision separate. Even a high aggregate leaves every required check and blocking failure in force.

| If you want to know… | Start here |
| --- | --- |
| Did one provider do better, and which answer did we use? | [Compare providers](#compare-providers-without-changing-which-answer-controls-the-work) |
| Does the pattern extend beyond a simulated setting? | [Identify what the simulation measured](#say-what-a-simulation-comparison-can-show) |
| Did the revised prediction improve? | [Match both forecasts to the outcome](#match-forecasts-to-eligible-observations) |
| Did the work improve or did the judge change? | [Score the same result under both rules](#compare-results-when-the-evaluator-changes) |
| Was the test case really new? | [Trace earlier exposure](#check-what-the-candidate-saw-before-calling-a-score-held-out) |
| Did our action cause the difference? | [Check the intervention](#check-an-intervention-claim) |

Before retiring a check because the average improved, trace the gain to individual cases. Could the difficult cases have stopped arriving? Compare the same cases under the earlier check and look for a failure that only it could see.

## Compare providers without changing which answer controls the work

Declare the comparison mode, assignment unit, experiment identity and input revision before making calls. Keep the production answer separate from answers collected only for comparison. These three modes answer different questions:

| Mode | Calls | Answer allowed to continue the work |
| --- | --- | --- |
| Fixed | The chosen provider | Its valid answer |
| Split | One provider assigned to each case | That assigned provider's valid answer |
| Paired | The assigned provider and an alternate on the same frozen input | The assigned answer; retain the alternate independently for comparison |

For a reproducible split, one option is a stable hash of the experiment, job and case identity, mapped to $u \in [0,1)$. Assign A when $u < p$, where $p$ is the declared fraction assigned to A. Keep the assignment stable across retries. A fifty-fifty rule does not guarantee half of a small sample, and repeated cases from the same conversation or subject are not independent merely because they have different IDs. Define grouping and the analysis unit for the claim.

A clean pair requires two valid answers to the same question on the same evidence, with the assigned answer used as declared. Neither provider receives the other's answer. Keep failed or missing pairs and availability fallbacks visible outside the clean-pair comparison, and report their rates against all assigned work. Agreement is not accuracy: check each answer against the same independent reference. Do not average their probabilities, choose the larger number or quietly let the shadow take over when the assigned answer is inconvenient.

Compare one job at a time to isolate a provider difference. Pairing two decision providers after one shared extraction tests that decision on the extractor's output; it does not compare two independent complete workflows. To compare the complete paths, regenerate their upstream stages under the declared configurations. If paired calls run sequentially, preserve order and cache or schema warm-up in the latency analysis. Their extra usage belongs in comparison cost even though only one answer controls the work.

## Say what a simulation comparison can show

Before running a set of simulations, state the quantity and unit being estimated. Identify the simulator, provider or model revision, scenario, origins of parameters, sampling and seed schedule, and execution and replay mode. Keep cached replays distinct from fresh draws. Say which runs share a scenario, seed, model or input, and account for that dependence or pairing in the comparison.

Separate three claims. Conditional variation describes reruns of the selected scenario and simulator. Sensitivity describes the observed response to specified input changes. An empirical claim needs observations from the stated population or environment, a justified sampling or validation design and an applicable uncertainty measure. More seeds can improve coverage of that simulator under those settings. Claims about a population, prediction or cause each need independent evidence for their particular target.

For sensitivity, fix the baseline, perturbations, method, budget for valid runs and observed coverage. Use actual runs to claim how the selected simulator responds. Label a surrogate's result as a separate estimate and check it against matched actual runs. Changing one factor at a time tests only those contrasts. Test matched joint changes when interaction matters to the decision. Report missing or failed configurations, the observed range and the uncertainty method, including its resampling unit and assumptions. Keep the owner's decision separate from the comparison.

## Match forecasts to eligible observations

A forecaster raised the chance of an on-time delivery from 40% to 70%. The two dated forecasts tell us when the prediction changed. Did it improve? Agree on which delivery, what counts as on time and how to score it. If it arrived on time, squared error for that event fell from 0.36 to 0.09. If it arrived late, the same revision raised the error from 0.16 to 0.49. One event says little about the forecaster’s general skill.

Fix the issued forecast, subject and population, target quantity and unit, forecast origin and information cutoff, time basis, target window or deadline, and model, policy and input revisions. In historical replay, reconstruct only information available at each forecast origin, including reporting delays and later revisions. Give the benchmark the same information and target. Distinguish fitted residuals, issued forecasts and retrospective reconstructions.

Before scoring, specify the observation source, eligibility, interval endpoints and rule for selecting a revision. Distinguish when an event happened from when it was reported, captured or revised. Check both endpoints and what is counted. Equal-length intervals with different origins can describe different outcomes. State tolerances, whether time means civil or elapsed time, and how partial windows are handled. Show shifted, shorter or longer windows as diagnostics. Rescaling needs a separately defined and validated target or transformation.

Keep pending, censored, revised, conflicting and missing outcomes distinct from observed zero. Preserve valid negative net changes. For time-to-event and probability forecasts, define the observation horizon and censoring rule before treating an event as absent. Score the same eligible cases for every candidate and baseline. Report coverage by horizon and relevant group, with reasons for exclusions and dependence caused by repeated subjects or overlapping windows.

Choose a score suited to the target, forecast form and units. For point forecasts, show the sign convention for error and the absolute or squared errors. Percentage error needs a meaningful nonzero denominator. With no eligible cases, error is undefined. Test a matching interval, a shifted interval of equal length, a late input unavailable when the forecast was issued, a revised observation and a valid zero. Report forecast accuracy separately from the effect of a decision made using it.

For point scores, probabilistic scores and rolling-origin evaluation, see [Forecasting: Principles and Practice](https://otexts.com/fpp3/toolbox.html).

## Compare results when the evaluator changes

Keep each historical observation with its evaluator, rubric, metric, schema, cases and available evidence. Establish a separate comparison for a shared question. Match cases by identity and revision; fix the candidate outputs, independent references and scoring policies. Check whether units, criterion meanings, thresholds and rules for missing cases permit the comparison. The same score label or numeric range does not establish the same measure.

Hold the evaluator and rubric fixed to compare candidate outputs. Hold outputs fixed to compare evaluators against an independent reference. If both change and their interaction matters, score both candidates with both evaluators and compare within each fixed configuration. Compute a joint difference only on a justified common measure. Retain each evaluator's own scores and findings beside the comparison.

Test a changed rubric with the same score label, changed case coverage and an unavailable historical output. Keep the original denominator and disclose incomplete pairs. Limit a matched-subset result to that subset. If the common measure, coverage or replay inputs are not settled, keep each original finding as it stands and make no broader comparison.

## Check what the candidate saw before calling a score held out

Fix the protected case set and decide which related cases must stay together to prevent leakage for this claim. Group repeated captures and derived variants by source, subject, time or other shared origin as needed. A new row identity, digest or seed does not make a related case independent. Keep the owner's membership and rights evidence with the declared split.

Before calling a score held out, compare that set with what the candidate, its selector and its evaluator actually saw. Inspect the inputs used in execution: training and tuning data, prompt examples, retrieval indexes and caches, rubric calibration, threshold and checkpoint selection, and results used to make further changes. Include earlier attempts whose feedback influenced the selected candidate. A declared split without this inspection leaves actual exposure unknown.

Test the leakage check with a disguised duplicate, a transformed descendant and a protected result reused for selection. If feedback influenced selection, describe that result as tuning evidence and use a separate protected set for an independent claim. If upstream exposure is unknown, limit the claim to the inspected pipeline and name the gap. In the comparison result, identify the split, overlaps, unresolved exposure paths and evidence needed for an independent comparison. The owner controls data permissions and acceptance for later use.

## Check an intervention claim

Distinguish a proxy signal, a measured difference between intervention and control, and an identified causal effect. State the intervention and control, assignment and analysis units, outcome, target population or environment, and the effect being estimated. Fix the task, data and split, artifact versions, policy, configuration, intervention timing, seed schedule, repeat count and budget. Preserve the signed difference and uncertainty before converting results into scores or credit.

**Could a participant earn the score without responding to the intervention?** Before the first trial, try the same action on cases that call for different decisions. If you are introducing or changing a scorer, test it on known cases first. Use the task in [Check whether an evaluation method can support the decision](instrument.md#run-the-method-on-known-cases-before-trusting-its-scores).

Suppose two dispatch policies draw on the same drivers. Assigning individual orders can leave one policy with fewer drivers because of the other. Can you randomise independent depots instead? If using time blocks, randomise their order, allow for work spilling into later blocks and check that the assignment separated the policies. Measure outcomes by original assignment, including overrides and their reasons. Account for clustering and time dependence in uncertainty. Set stopping rules and any non-inferiority margin in advance. Apply mandatory limits to every arm.

Explain what allows the design to identify the effect, including relevant assumptions about confounding, assignment, measurement and interference. Show how the baseline and counterfactual were constructed, what stayed fixed and how leakage and contamination were checked. Exercise a sham or negative control and plausible rival explanations where the design permits. Name the uncertainty method and its independent or paired unit. Before interpreting multiple tests, declare the family of comparisons, error criterion and any correction. Show missing configurations and failed controls beside the estimate.

Test a bare difference after removing a component, a proxy, a significant result with an unresolved identification assumption, and a result whose sign changes under a plausible alternative specification. Label each with the strength of evidence it actually provides. Evidence of an effect from A to B and from B to C leaves the effect of A on C to be shown on its own. A calculation that chains or ranks such effects must show its assumptions, and show the links it inferred separately from the ones observed directly.

Return the measured differences, supported claim and scope, findings about controls and assumptions, uncertainty, limitations and exact evidence needed for a stronger claim. The study owner defines the protocol, acceptance thresholds, formal meaning and permitted downstream uses.

## Before handing off

- [ ] Are cases, information, resources and comparison rules fixed and matched?
- [ ] Were protected evidence, relevant controls, uncertainty and missing results checked?
- [ ] Does the conclusion distinguish the measured contrast from attribution, causality and the owner’s decision?
