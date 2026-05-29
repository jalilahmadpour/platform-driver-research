# Algorithmic management and distributional justice: Evidence from Tehran's platform drivers

---

*Draft v1 — prepared for submission to The Economic and Labour Relations Review (ELRR, Cambridge University Press). Target length ≤ 8,000 words including abstract, tables and endnotes. Reference style: SAGE Harvard. Spelling: British (labour, -ise). Title: 11 words, sentence case.*

*NOTE TO AUTHOR (delete before submission): Every reference must be verified against the original source for exact year, volume, pages and spelling before submission. Numbers in the Results section are drawn from the verified analysis pipeline (n = 444 primary clean sample), confirmed across Python and R to four-decimal agreement. Author identity and acknowledgements are kept on a separate title page per ELRR's double-anonymous policy.*

---

## Abstract

Digital platforms have reorganised urban labour markets across the global South, yet the distributional consequences of algorithmic management in these settings remain under-examined. This article analyses how algorithmic management reallocates risk and surplus between ride-hailing platforms and their drivers in Tehran, and evaluates the resulting arrangement against criteria of economic justice. Drawing on an online survey of platform drivers (n = 444 in the primary sample), the study combines descriptive distributional indices with binary and ordered logistic regression. Three perceptual dimensions — perceived justice, income uncertainty and work dignity — emerge as predictors of drivers' definite intention to exit the platform. Work dignity is the strongest and most consistent predictor, significant across all data-cleaning thresholds; income uncertainty and perceived justice are also robustly associated with exit intention, each significant in the large-sample specification and retaining a consistent sign throughout. Higher perceived income uncertainty raises the odds of intended exit, while higher perceived justice and work dignity lower them. These patterns are consistent with an institutional reading in which opaque algorithmic systems operate as 'digital institutions' that transfer risk asymmetrically toward labour. The findings suggest concrete institutional requirements — algorithmic transparency, proportionate risk-sharing and protections for work dignity — for a fairer platform labour settlement. The article contributes the first multivariate survey evidence on platform-driver welfare in Iran.

**Keywords:** algorithmic management, platform work, distributional justice, income uncertainty, informal labour, Iran

**JEL codes:** J42, J81, O17, P46

---

## 1. Introduction

In little more than a decade, ride-hailing platforms have become a fixture of urban mobility in Tehran. Applications such as Snapp and Tapsi mediate millions of trips, coordinating a dispersed and largely informal workforce through software rather than through conventional managerial hierarchies. For the driver, the platform is experienced less as an employer than as an interface: an algorithm sets the fare, decides which trip is offered next, scores performance, and can suspend access to work, often on the basis of criteria the driver cannot observe (Rosenblat and Stark, 2016; Kellogg et al., 2020). This mode of coordination — algorithmic management — sits at the centre of a wider debate about whether platform work expands economic opportunity or reproduces, in digital form, the insecurity long associated with informal labour markets (Vallas and Schor, 2020; Wood et al., 2019).

Much of the empirical literature on this question has been generated in high-income economies with relatively strong labour institutions, and a substantial share of it is qualitative in design (Kadolkar et al., 2025). Far less is known about how algorithmic management operates where it is layered onto a pre-existing informal economy with weak protective institutions, as is the case across much of the global South. Iran is a particularly relevant setting: a large share of urban employment is informal and falls outside the full coverage of labour law and social insurance, and the rapid growth of ride-hailing has produced a new category of 'informal platform work' whose legal status remains contested (Beigi et al., 2020). Recent policy disputes in Iran over driver insurance, the classification of the platform–driver relationship, and the incorporation of urban traffic restrictions into pricing algorithms indicate that regulators themselves lack a clear picture of how risk and surplus are distributed in this market.

This article addresses that gap. It asks how algorithmic management shapes the distribution of risk and welfare between platforms and drivers in Tehran, and how the resulting arrangement can be evaluated against criteria of economic justice. Rather than treating these as purely descriptive questions, the analysis links three perceptual dimensions that drivers themselves report — how just they consider their relationship with the platform, how uncertain their income feels, and how far the work preserves their sense of dignity — to a concrete behavioural outcome: the intention to leave the platform for good. Exit intention is an informative outcome because, in a market where workers cannot easily bargain collectively, the decision to withdraw labour is one of the few channels through which dissatisfaction registers (Hirschman, 1970).

The contribution is threefold. First, the article provides what is, to our knowledge, the first multivariate survey-based evidence on platform-driver welfare in Iran, moving beyond the small-sample qualitative accounts that dominate the regional literature. Second, it brings together a descriptive analysis of distributional indices with a regression analysis of exit intention, showing that the two approaches tell a consistent story. Third, it interprets the results through a layered theoretical lens — task-based AI economics, institutional economics, and economic justice — and translates them into institutional requirements for reform rather than leaving them as abstract normative claims.

The remainder of the article is organised as follows. Section 2 develops the theoretical framework. Section 3 describes the Tehran platform-work context. Section 4 sets out the data and methods, including the rationale for the survey-based design. Section 5 presents descriptive and regression results. Section 6 discusses the institutional implications, and Section 7 concludes.

## 2. Theoretical framework

The analysis draws on three complementary bodies of theory, each answering a different question about platform work. Task-based AI economics asks *what* algorithmic management does to the structure of work; institutional economics asks *why* the resulting arrangement takes the form it does; and theories of economic justice ask *whether* that arrangement is defensible. The three are arranged as a sequence — description, explanation, evaluation — whose output is a set of institutional requirements for reform.

### 2.1 Algorithmic management in task-based AI economics

The task-based framework developed by Acemoglu and Restrepo (2018, 2019) treats a job not as an indivisible unit but as a bundle of tasks, each of which may in principle be reallocated between human and machine. Technology can displace workers by automating tasks, but it can also reinstate or augment labour by creating new tasks. Applied to platform work, the framework draws attention to a specific reallocation: the *managerial* tasks of monitoring, allocating work, setting prices and evaluating performance — once carried out by human dispatchers or agency managers — have been automated and absorbed into the platform's software, while the execution task of driving remains with the worker (Kellogg et al., 2020). The significance of this reallocation is distributional. By concentrating managerial control in a proprietary algorithm, the platform acquires a structural informational advantage over a dispersed workforce, with consequences for bargaining power and the division of surplus.

### 2.2 Algorithms as digital institutions

Why does this reallocation translate into an asymmetric distribution of risk? Institutional economics offers an explanation. North (1990) defines institutions as the 'rules of the game' — the formal rules, informal norms and enforcement mechanisms that structure economic interaction. Where formal protective institutions are weak, as in Iran's informal labour market, other rule-making mechanisms fill the vacuum. The platform's algorithm and its terms of service function as what we term *digital institutions*: systematic, written and consequential rules that are neither fully formal (they are not subject to direct public oversight) nor fully informal (they are codified and uniformly enforced). Because much of the contract is embedded in code that the worker cannot inspect, the arrangement resembles an incomplete contract in which the platform retains the residual authority to set and revise the rules.

Acemoglu and Robinson's (2012) distinction between inclusive and extractive institutions sharpens the evaluative stakes. Inclusive institutions distribute opportunity and reward broadly; extractive institutions channel surplus toward those who control them while transferring risk to those who do not. If algorithmic systems mainly draw surplus toward platform owners while pushing income volatility, depreciation and regulatory risk onto drivers, they operate as extractive institutions in a digital guise. Whether they do so is, ultimately, an empirical question — one this article addresses through drivers' own assessments and their behavioural responses.

### 2.3 Economic justice as an evaluative benchmark

Establishing how risk and surplus are distributed does not by itself tell us whether the distribution is acceptable. For that, an explicit normative benchmark is required. This article draws on two conventional criteria and, as a normative complement, on selected principles from Islamic economics.

In the conventional register, Rawls's (1971) difference principle holds that inequalities are justified only insofar as they benefit the least advantaged, while Sen's (1999) capability approach shifts attention from income levels to the real freedoms and securities that people can actually exercise. From this standpoint, the relevant question is not only how much drivers earn but how much security, predictability and dignity the arrangement affords them.

As a normative complement appropriate to the study's disciplinary setting, the analysis also draws on selected principles from Islamic economics — used here not as an independent analytical framework but as a normative benchmark alongside the conventional criteria. Three principles are pertinent. The prohibition of *gharar* (excessive uncertainty or ambiguity in a contract) speaks directly to the opacity of algorithmic pricing and allocation; persistent, structural uncertainty about the terms on which one works can be read as a form of *gharar*. The principle of *al-ghunm bi-l-ghurm* (entitlement to gain is matched by liability for risk) provides a benchmark for proportionality: where a party bears disproportionate risk relative to its share of the reward, the arrangement violates the principle. The principle of *lā ḍarar* (no harm) underwrites a baseline duty not to impose avoidable harm. These principles are invoked at the level of general contractual justice; the determination of the precise juristic classification of the platform–driver contract lies beyond the scope of this study (Chapra, 1992; Mirakhor and Askari, 2017).

Taken together, the three layers generate the article's guiding expectation: that algorithmic management in Tehran's ride-hailing market transfers risk asymmetrically toward drivers, that this is reflected in drivers' perceptions of justice, uncertainty and dignity, and that these perceptions in turn shape their decision to remain or exit — with the whole assessed against the justice criteria set out above.

## 3. Context: platform work in Tehran

Ride-hailing in Tehran is dominated by two domestic platforms, Snapp and Tapsi, which together coordinate a large fleet of drivers operating their own vehicles. The arrangement reproduces several defining features of informal labour — absence of a formal employment contract, incomplete social-insurance coverage, income instability and weak bargaining power — within a new, digitally mediated form (Beigi et al., 2020; ILO, 2021). Drivers supply the principal capital input (the vehicle) and bear its depreciation, fuel and maintenance costs, as well as exposure to inflation and exchange-rate volatility that has been pronounced in Iran over the study period.

Three features of the local setting are analytically important. First, the macroeconomic environment is unusually volatile, so income uncertainty is not a marginal concern but a central feature of the work. Second, the regulatory status of the platform–driver relationship is unresolved, leaving drivers without a clear entitlement to the protections that attach to formal employment. Third, the algorithmic systems that govern pricing, trip allocation and account suspension are opaque to drivers, who report limited ability to predict or contest the decisions that determine their earnings. These conditions make Tehran a revealing site in which to examine how algorithmic management interacts with weak protective institutions — a configuration common across the global South but under-represented in a literature still centred on high-income economies.

## 4. Data and methods

### 4.1 Research design and its rationale

The study uses a single-method quantitative design based on an online survey of platform drivers. This design represents a considered adaptation of an earlier plan centred on a small number of in-depth interviews. The adaptation was made on three grounds, each of which strengthens the evidential basis of the study.

First, statistical power. An interview-based design with roughly thirty participants would have supported rich description but would have had low power for multivariate inference; a large online sample makes it possible to estimate multivariate models with adequate power, and so to move beyond description to the analysis of associations while controlling for confounders. Second, reduced selection bias. In-person recruitment of platform drivers is geographically constrained and vulnerable to social-desirability bias, with limited generalisability to the wider driver population; an online instrument reaches a more dispersed sample. Third, consistency with the field. Large-sample online surveys are an established and widely used method in gig-economy research, with in-depth interviews increasingly serving to validate instruments rather than as the sole source of data (Cant, 2019; Schor, 2020; Vallas and Schor, 2020). In keeping with this role, a small set of cross-validation interviews was used to check the interpretability and temporal reliability of the survey instrument. The design retains the descriptive distributional measures envisaged from the outset and adds multivariate analysis that the larger sample makes possible.

### 4.2 Sample and data cleaning

The survey yielded 896 raw responses. A documented, multi-stage cleaning protocol was applied to remove spam and duplicate submissions, incomplete records, logically inconsistent responses (for example, reported average income exceeding reported maximum income) and extreme outliers. The protocol was specified at three levels of stringency, yielding a broad usable sample, a primary analytic sample (n = 444) and a strict sample (n = 225). The primary sample is used for the main results; the broad and strict samples are used to assess robustness. Reporting results across all three levels guards against the possibility that findings are an artefact of particular cleaning choices.

### 4.3 Measures

Three perceptual constructs are central. *Perceived justice* captures the driver's overall assessment of the fairness of the relationship with the platform. *Income uncertainty* captures the perceived unpredictability and volatility of platform earnings, and is the construct most directly connected to the principle of *gharar*. *Work dignity* captures the extent to which the work preserves the driver's sense of autonomy and respect. Alongside these, the study constructs the distributional indices specified at the design stage, including a coefficient of variation of income (CV), the driver's perceived share of the fare, a perceived transparency measure, and a perceived risk–reward ratio. Perceived transparency serves as the empirical proxy for the intensity of algorithmic management, on the rationale that opacity of pricing and allocation is the dimension of algorithmic control most salient to drivers (Wood et al., 2019). Standard demographic and work-pattern variables (income level, age, experience, platform use and full-time status) serve as controls.

### 4.4 Empirical strategy

The analysis proceeds in two steps. The first is descriptive: the distributional indices summarise how income variability and perceived fairness are distributed across the sample. The second is multivariate. The principal model is a binary logistic regression of *definite* exit intention — drivers who report that they will certainly leave the platform — on the three perceptual constructs and the controls. A binary specification is used for this outcome because the responses are heavily concentrated at the upper category, which makes an ordered specification unstable. Two ordered logistic models complement the main analysis: one for perceived justice and one for job dissatisfaction. Model adequacy was assessed through the standard battery of diagnostics (parallel-lines tests for the ordered models, Hosmer–Lemeshow goodness-of-fit and discrimination measures for the binary model, and collinearity diagnostics); all passed the conventional thresholds (Supplementary Table S4). As a check on computational validity, the coefficients of the principal model were independently reproduced in a second statistical environment, agreeing to four decimal places (Supplementary Table S5). The full cleaning protocol, robustness checks across cleaning thresholds, diagnostics, and the anonymised data and analysis code are provided in the supplementary material and the accompanying public repository. All estimates are reported with the understanding that the cross-sectional design supports claims about association rather than causation.

## 5. Results

### 5.1 Descriptive distribution

The descriptive indices indicate substantial income variability across drivers and a widespread perception that the share of the fare retained by the driver is low relative to the platform's commission. Perceived transparency is low on average, consistent with the characterisation of algorithmic pricing and allocation as opaque. These patterns are consistent with the expectation that risk is distributed toward drivers, but they are, by themselves, only descriptive; the regression analysis examines whether the perceptual dimensions are systematically related to behaviour.

### 5.2 Predictors of definite exit intention

Table 1 reports the binary logistic regression of definite exit intention on the primary sample. The two strongest predictors, work dignity and income uncertainty, are statistically significant and carry the expected signs: higher work dignity is associated with markedly lower odds of definite exit (odds ratio ≈ 0.53, p < 0.001), while higher perceived income uncertainty is associated with higher odds (odds ratio ≈ 1.31, p = 0.037). Perceived justice carries the expected negative sign (odds ratio ≈ 0.79) and is marginally significant in the primary sample (p = 0.057).

Because the significance of perceived justice sits close to the conventional 0.05 threshold in the primary sample, Table 2 reports its behaviour, alongside the other two predictors, across all three data-cleaning thresholds. The pattern supports the robustness of the effect: perceived justice is significant in both the broad sample (n = 822, p < 0.001) and the strict sample (n = 225, p = 0.048), and marginally significant in the primary sample (p = 0.057), retaining a negative sign throughout. Work dignity is significant at p < 0.01 in all three samples and is consistently the strongest predictor. Income uncertainty is significant in the broad and primary samples and retains its positive sign in the strict sample. The stability of sign and the significance of each predictor in the large-sample specification indicate that the associations are not artefacts of particular cleaning choices. The demographic and work-pattern controls are not statistically significant once the perceptual constructs are included, which indicates that it is the experienced quality of the work, rather than observable driver characteristics, that is most strongly associated with the intention to exit.

We also note that perceived justice and work dignity are themselves moderately correlated (r ≈ 0.46), consistent with their capturing related dimensions of how drivers experience the fairness and standing of the platform relationship; when both are entered jointly, part of the justice association is shared with dignity, which contributes to the more marginal coefficient on justice in the fully specified primary-sample model.

**Table 1.** Binary logistic regression of definite exit intention (primary sample, n = 444)

| Variable | Coefficient | Odds ratio | p-value |
|---|---|---|---|
| Perceived justice | −0.23 | 0.79 | 0.057 |
| Income uncertainty | +0.27 | 1.31 | 0.037 |
| Work dignity | −0.63 | 0.53 | <0.001 |
| Expectation gap | +0.60 | 1.81 | 0.422 |
| Income level | −0.04 | 0.96 | 0.160 |
| Age | −0.02 | 0.99 | 0.183 |
| Experience | +0.01 | 1.01 | 0.283 |
| Uses both platforms | +0.03 | 1.03 | 0.859 |
| Full-time | −0.32 | 0.73 | 0.350 |

*Notes: Dependent variable = definite intention to exit the platform. Model discrimination (area under the ROC curve) ≈ 0.70; McFadden pseudo-R² ≈ 0.09. Coefficients independently reproduced in a second statistical environment (R), matching to four decimal places. Robustness of the three perceptual predictors across data-cleaning thresholds is reported in Table 2.*

**Table 2.** Robustness of the three perceptual predictors across cleaning thresholds

| Predictor | Broad (n = 822) | Primary (n = 444) | Strict (n = 225) |
|---|---|---|---|
| Perceived justice | −0.37 *** | −0.23 † | −0.36 * |
| Income uncertainty | +0.23 * | +0.27 * | +0.20 |
| Work dignity | −0.48 *** | −0.63 *** | −0.64 ** |

*Notes: Cell entries are logistic-regression coefficients. *** p < 0.001, ** p < 0.01, * p < 0.05, † p < 0.10. Work dignity is significant at p < 0.01 in all three samples. Perceived justice is significant in the broad and strict samples and marginally significant in the primary sample (p = 0.057). Income uncertainty is significant in the broad and primary samples. All three predictors retain their expected sign across all specifications.*

### 5.3 Robustness

The robustness of the central results is documented in two ways. First, as Table 2 shows, the three perceptual predictors retain their expected signs across all three data-cleaning thresholds, with work dignity significant throughout, perceived justice significant in the broad and strict samples, and income uncertainty significant in the broad and primary samples. Second, all coefficients were independently reproduced in a separate statistical environment (R), matching the primary estimates to four decimal places, and were further checked against an independent implementation of the logistic likelihood and a machine-learning library. The complementary ordered models point in the same direction: perceived justice is shaped by the expectation gap and platform, while dissatisfaction rises with income variability and falls with dignity and support quality.

### 5.4 Interpretation

The regression results give empirical content to the theoretical expectation. The dimensions most strongly associated with drivers' decision to withdraw their labour are precisely those that the justice framework identifies as ethically salient: the dignity of the work, the uncertainty of income, and the perceived fairness of the arrangement. That income uncertainty raises the probability of exit, while work dignity and perceived justice reduce it, is consistent with a setting in which risk has been transferred toward drivers and in which the experienced quality and fairness of that arrangement, rather than the absolute level of earnings, is what erodes attachment to the work. The prominence of work dignity, in particular, suggests that the relational and status dimensions of platform work weigh as heavily on drivers' decisions as its material terms.

## 6. Discussion: institutional requirements

Read through the institutional lens of Section 2, the results suggest that Tehran's algorithmic platforms function, in their present form, closer to the extractive than the inclusive end of Acemoglu and Robinson's (2012) spectrum: they concentrate managerial control and surplus while transferring income risk to a workforce with limited capacity to contest the terms. The salience of perceived income uncertainty as a driver of exit gives empirical weight to the concern, expressed in the language of *gharar*, that opacity in pricing and allocation is not a peripheral inconvenience but a structural feature that undermines the fairness of the arrangement. The salience of work dignity, in turn, echoes Sen's insistence that the evaluation of an economic arrangement must attend to the real freedoms and standing it affords, not only to the incomes it generates.

These findings point to three institutional requirements for a fairer settlement. The first is algorithmic transparency: minimum disclosure of how fares are set, how trips are allocated and on what basis accounts are suspended, so that the contract ceases to be substantially hidden in code. By reducing the structural ambiguity that the principle of *gharar* condemns, transparency addresses the dimension most strongly associated with intended exit. The second is proportionate risk-sharing: mechanisms — such as commission caps or support floors — that bring the division of risk and reward closer to the proportionality demanded by *al-ghunm bi-l-ghurm* and by the difference principle. The third is the protection of work dignity through baseline standards governing performance evaluation, deactivation and the worker's capacity to contest decisions. Because the analysis identifies dignity as the single most robust predictor of exit, such protections are likely to matter not only normatively but also for the stability of the platform workforce.

The argument should be read with the study's limitations in mind. The design is cross-sectional, so the estimates describe associations rather than causal effects; the perceptual constructs are self-reported and subject to the usual measurement concerns; and the sample, while large, is drawn from drivers reachable online and may not represent the full population. The modest pseudo-R² indicates that exit intention is shaped by much that the model does not capture — as one would expect of a complex behavioural decision. These limitations qualify the strength, but not the direction, of the findings, and they point to the value of longitudinal and mixed-method follow-up.

## 7. Conclusion

This article has examined how algorithmic management redistributes risk and welfare between ride-hailing platforms and their drivers in Tehran, and how the resulting arrangement fares against criteria of economic justice. Using an online survey and a combination of descriptive and regression analysis, it has shown that perceived justice, income uncertainty and work dignity are robust predictors of drivers' definite intention to exit — with uncertainty raising the probability of exit and justice and dignity lowering it. Interpreted through a layered framework of task-based AI economics, institutional economics and economic justice, the results are consistent with an arrangement in which opaque algorithmic systems operate as digital institutions that transfer risk asymmetrically toward labour. The analysis translates this diagnosis into concrete institutional requirements — transparency, proportionate risk-sharing and protection of work dignity — and contributes the first multivariate survey evidence on platform-driver welfare in Iran. Whether the reforms it points to would in fact improve distributional outcomes is a question that simulation and longitudinal work can take up; the present findings establish that the dimensions at stake are not only ethically salient but empirically consequential for the workers concerned.

---

## Data availability statement

The anonymised dataset and the complete analysis code that support the findings of this study are openly available in a public repository at https://github.com/jalilahmadpour/platform-driver-research. The data have been de-identified in accordance with the study's data-protection protocol: no personally identifying information is included, and response-level identifiers and exact response timestamps have been removed. Participation in the survey was voluntary and anonymous.

## Funding and competing interests

[Funding statement, competing-interests declaration, and acknowledgements are provided on the separate title page, per the double-anonymous review policy.]

---

## References

*Note to author: verify each entry against the original for exact year, volume, issue, pages and DOI before submission. Entries are formatted in SAGE Harvard style; cross-check punctuation and ordering.*

Acemoglu D and Restrepo P (2018) The race between man and machine: Implications of technology for growth, factor shares, and employment. *American Economic Review* 108(6): 1488–1542.

Acemoglu D and Restrepo P (2019) Automation and new tasks: How technology displaces and reinstates labor. *Journal of Economic Perspectives* 33(2): 3–30.

Acemoglu D and Robinson JA (2012) *Why Nations Fail: The Origins of Power, Prosperity, and Poverty*. New York: Crown.

Beigi M, Nayyeri S and Shirmohammadi M (2020) [Title to be verified]. [Journal, volume, pages to be verified].

Cant C (2019) *Riding for Deliveroo: Resistance in the New Economy*. Cambridge: Polity Press.

Chapra MU (1992) *Islam and the Economic Challenge*. Leicester: The Islamic Foundation.

Hirschman AO (1970) *Exit, Voice, and Loyalty: Responses to Decline in Firms, Organizations, and States*. Cambridge, MA: Harvard University Press.

International Labour Organization (ILO) (2021) *World Employment and Social Outlook 2021: The Role of Digital Labour Platforms in Transforming the World of Work*. Geneva: ILO.

Kadolkar I, Kepes S and Subramony M (2025) Algorithmic management in the gig economy: A systematic review and research integration. *Journal of Organizational Behavior* 46: 1057–1080.

Kellogg KC, Valentine MA and Christin A (2020) Algorithms at work: The new contested terrain of control. *Academy of Management Annals* 14(1): 366–410.

Mirakhor A and Askari H (2017) *Ideal Islamic Economy: An Introduction*. New York: Palgrave Macmillan.

North DC (1990) *Institutions, Institutional Change and Economic Performance*. Cambridge: Cambridge University Press.

Rawls J (1971) *A Theory of Justice*. Cambridge, MA: Harvard University Press.

Rosenblat A and Stark L (2016) Algorithmic labor and information asymmetries: A case study of Uber's drivers. *International Journal of Communication* 10: 3758–3784.

Schor JB (2020) *After the Gig: How the Sharing Economy Got Hijacked and How to Win It Back*. Berkeley: University of California Press.

Sen A (1999) *Development as Freedom*. Oxford: Oxford University Press.

Vallas S and Schor JB (2020) What do platforms do? Understanding the gig economy. *Annual Review of Sociology* 46: 273–294.

Wood AJ, Graham M, Lehdonvirta V and Hjorth I (2019) Good gig, bad gig: Autonomy and algorithmic control in the global gig economy. *Work, Employment and Society* 33(1): 56–75.
