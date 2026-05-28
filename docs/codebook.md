# Codebook — Tehran platform-drivers dataset

*This codebook accompanies the anonymised dataset for the article "Algorithmic management and distributional justice: Evidence from Tehran's platform drivers."*

**Important notes:**

- Each categorical variable appears as two columns: `<name>_code` (numeric code used in analysis) and `<name>_label` (English text label).
- Computed indices (prefixed `idx_`) are continuous numeric variables; see Section 4.3 of the article for their construction.
- Numeric codes are drawn from the study's verified analysis pipeline. English value labels are translations and should be read as descriptive equivalents of the original Persian response options.
- Platform names are anonymised (Platform A / Platform B) to avoid occupational or legal harm to respondents.
- The dataset has been de-identified: response identifiers and exact timestamps were removed and row order randomised.

**Number of records:** 444  
**Number of columns:** 101

---

| Variable | Label | Type | Values / coding |
|---|---|---|---|
| `age_band_code / age_band_label` | Age band | ordinal | 22.5 = Under 25; 29.5 = 25–34; 39.5 = 35–44; 49.5 = 45–54; 60.0 = 55+ |
| `platform_code / platform_label` | Platform(s) used | categorical | snapp_only = Platform A only; tapsi_only = Platform B only; both = Both |
| `experience_band_code / experience_band_label` | Experience band | ordinal | 3.0 = Under 6 months; 9.0 = 6–12 months; 18.0 = 1–2 years; 30.0 = 2–3 years; 48.0 = Over 3 years |
| `work_type_code / work_type_label` | Work type (primary/supplementary) | categorical | fulltime = شغل اصلی و تمام وقت است(بیش از ۴۰ ساعت  در هفته); fulltime = Primary, not full-time (20–40h/week); parttime = Secondary/part-time (<20h/week) |
| `gender_code / gender_label` | Gender | categorical | male = Male; female = Female |
| `income_avg_monthly_code / income_avg_monthly_label` | Income avg monthly | ordinal | 6.0 = Under 8M toman; 10.0 = 8–12M toman; 14.0 = 12–16M toman; 18.0 = 16–20M toman; 22.5 = 20–25M toman; 27.5 = 25–30M toman; 32.5 = 30–35M toman; 38.0 = Over 35M toman |
| `work_hours_daily_code / work_hours_daily_label` | Work hours daily | ordinal | 4.5 = Under 6h; 7.0 = 6–8h; 9.0 = 8–10h; 11.0 = ۱۰ تا ۱۲ ساعت; 13.0 = بیش از ۱۲ ساعت |
| `commission_rate_perceived_code / commission_rate_perceived_label` | Commission rate perceived | ordinal | 12.5 = Under 15%; 17.5 = 15–20%; 22.5 = 20–25%; 27.5 = Over 25%; None = Does not know |
| `fuel_cost_daily_code / fuel_cost_daily_label` | Fuel cost daily | ordinal | 100.0 = Under 150K toman; 200.0 = 150–250K toman; 300.0 = 250–350K toman; 400.0 = ۳۵۰ تا ۴۵۰ هزار تومان; 500.0 = بیش از ۴۵۰ هزار تومان |
| `vehicle_value_code / vehicle_value_label` | Vehicle value | ordinal | 400.0 = Under 500M toman; 650.0 = 500–800M toman; 900.0 = 800M–1B toman; 1250.0 = 1–1.5B toman; 1750.0 = Over 1.5B toman |
| `vehicle_ownership_code / vehicle_ownership_label` | Vehicle ownership status | categorical | owned_no_loan = Owned (no loan); owned_with_loan = Owned (paying loan); rented = Rented; shared_other_owner = Other-owned (shared) |
| `expected_income_initial_code / expected_income_initial_label` | Expected income initial | ordinal | 6.0 = Under 8M toman; 10.0 = 8–12M toman; 14.0 = 12–16M toman; 18.0 = 16–20M toman; 22.5 = 20–25M toman; 27.5 = 25–30M toman; 32.5 = 30–35M toman; 38.0 = Over 35M toman |
| `min_acceptable_income_code / min_acceptable_income_label` | Min acceptable income | ordinal | 6.0 = Under 8M toman; 10.0 = 8–12M toman; 14.0 = 12–16M toman; 18.0 = 16–20M toman; 22.5 = 20–25M toman; 27.5 = 25–30M toman; 32.5 = 30–35M toman; 38.0 = Over 35M toman |
| `trips_daily_code / trips_daily_label` | Trips daily | ordinal | 3.0 = Under 5 trips; 7.5 = 5–10 trips; 12.5 = 10–15 trips; 17.5 = 15–20 trips; 22.0 = بیش از ۲۰ سفر |
| `transparency_commission_code / transparency_commission_label` | Knows platform commission rate | ordinal | 3 = Knows exactly; 2 = Approximate; 1 = Does not know |
| `transparency_commission_value` | Transparency commission value | numeric | Free numeric entry. |
| `transparency_rating_code / transparency_rating_label` | Knows how rating is determined | ordinal | 3 = Knows all factors; 2 = Knows some factors; 1 = Does not know |
| `transparency_allocation_code / transparency_allocation_label` | Knows trip-allocation logic | ordinal | 3 = Knows fully; 2 = Approximate; 1 = Does not know |
| `transparency_surge_code / transparency_surge_label` | Knows surge-pricing conditions | ordinal | 3 = Knows fully; 2 = Approximate; 1 = Does not know |
| `management_perception_code / management_perception_label` | Perceived source of work management | categorical | algorithm_dominant = Mostly by algorithm/app; mixed = Mix of algorithm and own decisions; self_dominant = Mostly own decisions |
| `control_vs_traditional_code / control_vs_traditional_label` | Control vs traditional | ordinal | 1 = Much less; 2 = Less; 3 = About the same; 4 = More; 5 = Much more |
| `max_surge_experienced_code / max_surge_experienced_label` | Max surge experienced | ordinal | 1.0 = No surge experience; 1.25 = 1–1.5×; 1.75 = 1.5–2×; 2.25 = 2–2.5×; 2.75 = 2.5–3×; 3.25 = Over 3× |
| `risk_financial_code / risk_financial_label` | Perceived financial risk | likert | 1 = Very low; 2 = Low; 3 = Medium; 4 = High; 5 = Very high |
| `risk_health_code / risk_health_label` | Perceived health risk | likert | 1 = Very low; 2 = Low; 3 = Medium; 4 = High; 5 = Very high |
| `risk_job_code / risk_job_label` | Risk job | likert | 1 = Very low; 2 = Low; 3 = Medium; 4 = High; 5 = Very high |
| `return_perception_code / return_perception_label` | Return perception | likert | 1 = Much less than expected; 2 = Less; 3 = As expected; 4 = More; 5 = Much more than expected |
| `risk_distribution_code / risk_distribution_label` | Risk distribution | ordinal | 1 = Entirely on me; 2 = Mostly on me; 3 = Equal between me and platform; 4 = Mostly on platform; 5 = Entirely on platform |
| `gharar_distress_code / gharar_distress_label` | Gharar distress | likert | 1 = Not worried at all; 2 = Slightly worried; 3 = Somewhat worried; 4 = Quite worried; 5 = Very worried |
| `predictability_code / predictability_label` | Predictability | likert | 1 = Cannot at all; 2 = With difficulty; 3 = Medium; 4 = Somewhat; 5 = Fully predictable |
| `ghonm_balgorm_code / ghonm_balgorm_label` | Ghonm balgorm | likert | 1 = Completely unfair; 2 = Somewhat unfair; 3 = Neither; 4 = Somewhat; 4 = Somewhat fair; 4 = Somewhat fair; 5 = Completely fair; None = No opinion; 5 = Completely fair |
| `fair_share_code / fair_share_label` | Fair share | likert | 1 = Completely unfair; 2 = Somewhat unfair; 3 = Neither; 4 = Somewhat; 4 = Somewhat fair; 4 = Somewhat fair; 5 = Completely fair; None = No opinion; 5 = Completely fair |
| `overall_justice_code / overall_justice_label` | Overall fairness of relationship | likert | 1 = Completely unfair; 2 = Somewhat unfair; 3 = Neither; 4 = Somewhat; 4 = Somewhat fair; 4 = Somewhat fair; 5 = Completely fair; None = No opinion; 5 = Completely fair |
| `dignity_code / dignity_label` | Dignity | likert | 1 = Entirely a tool; 2 = More a tool; 3 = Neither; 4 = More a partner; 5 = Entirely a partner |
| `rating_current_code / rating_current_label` | Current rating (stars) | ordinal | 3.5 = Under 4.0; 4.2 = 4.0–4.4; 4.6 = 4.5–4.7; 4.85 = 4.8–4.9; 5.0 = 5.0 |
| `block_count_code / block_count_label` | Number of account blocks/restrictions | ordinal | 0 = Never; 1 = Once; 2.5 = 2–3 times; 4.5 = 4–5 times; 6 = Over 5 times |
| `rating_drop_experience_code / rating_drop_experience_label` | Experienced unexplained rating drop | ordinal | 0 = No; 1 = Yes, once or twice; 2 = Yes, several times |
| `support_quality_code / support_quality_label` | Platform support responsiveness | likert | 1 = Very poor; 2 = Poor; 3 = Medium; 4 = Good; 5 = Very good |
| `unjust_block_code / unjust_block_label` | Unjust block | categorical | 1 = Yes; 0 = No; None = Not sure |
| `job_satisfaction_code / job_satisfaction_label` | Job satisfaction | likert | 1 = Very dissatisfied; 2 = Dissatisfied; 3 = Neither; 4 = Satisfied; 5 = Very satisfied |
| `income_drop_tolerance_code / income_drop_tolerance_label` | Months would continue if income dropped | ordinal | 0.5 = Under 1 month; 1.5 = 1–2 months; 3.5 = 3–4 months; 5.5 = 5–6 months; 8.0 = Over 6 months |
| `exit_intent_code / exit_intent_label` | Exit intention if similar job found | likert | 1 = Definitely would not leave; 1 = Definitely not; 2 = Probably would not leave; 2 = Probably not; 3 = Not sure; 4 = Probably would leave; 4 = Probably; 5 = Definitely would leave; 5 = Definitely |
| `future_view_code / future_view_label` | Future view | categorical | stay_full = Will still be a platform driver; stay_partial = Will continue alongside another job; exit_better_job = Will find a better job; uncertain = Does not know |
| `attention_book_label` | Attention book | categorical | Free/categorical text (English label). |
| `attention_offline_label` | Attention offline | categorical | Free/categorical text (English label). |
| `attention_peak_hours_label` | Attention peak hours | categorical | Free/categorical text (English label). |
| `attention_districts_label` | Attention districts | categorical | Free/categorical text (English label). |
| `attention_low_rating_label` | Attention low rating | categorical | Free/categorical text (English label). |
| `spam_flag_label` | Spam flag | categorical | Free/categorical text (English label). |
| `idx_income_cv` | Income coefficient of variation | Computed index (numeric) | Continuous; see article Section 4.3 for construction. |
| `idx_transparency` | Perceived transparency index | Computed index (numeric) | Continuous; see article Section 4.3 for construction. |
| `idx_prr` | Perceived risk-reward ratio | Computed index (numeric) | Continuous; see article Section 4.3 for construction. |
| `idx_gharar` | Income uncertainty (gharar) index | Computed index (numeric) | Continuous; see article Section 4.3 for construction. |
| `idx_justice` | Perceived justice index | Computed index (numeric) | Continuous; see article Section 4.3 for construction. |
| `idx_dignity` | Work dignity index | Computed index (numeric) | Continuous; see article Section 4.3 for construction. |
| `idx_expectation_gap` | Expectation gap index | Computed index (numeric) | Continuous; see article Section 4.3 for construction. |
| `idx_gharar_structural` | Structural gharar index | Computed index (numeric) | Continuous; see article Section 4.3 for construction. |
| `idx_justice_extended` | Extended justice index | Computed index (numeric) | Continuous; see article Section 4.3 for construction. |
| `idx_income_gap_required` | Required income gap index | Computed index (numeric) | Continuous; see article Section 4.3 for construction. |
| `idx_wellbeing_composite` | Composite wellbeing index | Computed index (numeric) | Continuous; see article Section 4.3 for construction. |