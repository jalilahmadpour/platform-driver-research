# ============================================================================
# Independent Verification in R — Environment-Compatible Version
# تأیید مستقل نتایج Python با R (نسخه سازگار با محیط بدون pROC/readxl)
# ============================================================================

rm(list = ls())
suppressPackageStartupMessages(library(MASS))  # polr() for Ordered Logit

cat("====================================================================\n")
cat("INDEPENDENT VERIFICATION — R 4.3.3\n")
cat("Method: MASS::polr (Ordered) + glm (Binary), base R only\n")
cat("====================================================================\n\n")

# خواندن داده (CSV چون readxl نصب نیست)
df <- read.csv("outputs/data/clean_for_R.csv", stringsAsFactors = FALSE)
cat("Loaded n =", nrow(df), "rows\n\n")

# تابع محاسبه AUC دستی (چون pROC نصب نیست)
compute_auc <- function(y_true, y_score) {
  pos <- y_score[y_true == 1]
  neg <- y_score[y_true == 0]
  n_pos <- length(pos); n_neg <- length(neg)
  # Mann-Whitney U
  ranks <- rank(c(pos, neg))
  auc <- (sum(ranks[1:n_pos]) - n_pos*(n_pos+1)/2) / (n_pos * n_neg)
  return(auc)
}

# ============================================================================
# MODEL M1: Ordered Logit — Perceived Justice
# ============================================================================
cat("====================================================================\n")
cat("M1: Perceived Justice (Ordered Logit)\n")
cat("====================================================================\n")

m1_data <- df[, c("justice","transparency","income","expectation_gap",
                  "age","experience","platform_both","fulltime","female")]
m1_data <- na.omit(m1_data)
m1_data$justice <- factor(m1_data$justice, ordered = TRUE)
cat("n =", nrow(m1_data), "\n\n")

m1 <- polr(justice ~ transparency + income + expectation_gap + age +
                     experience + platform_both + fulltime + female,
           data = m1_data, Hess = TRUE, method = "logistic")

ct1 <- coef(summary(m1))
p1 <- pnorm(abs(ct1[, "t value"]), lower.tail = FALSE) * 2
ct1 <- cbind(ct1, "p value" = round(p1, 4))
cat("Coefficients:\n")
print(round(ct1[1:8, ], 4))

ll1 <- logLik(m1); ll1_null <- logLik(update(m1, . ~ 1))
cat("\nMcFadden Pseudo R2:", round(1 - as.numeric(ll1/ll1_null), 4), "\n")
cat("\n>>> Python M1 (clean, n=444), پس از اصلاحات:\n")
cat(">>>   expectation_gap=1.437(p=.014), platform=0.302(p=.039),\n")
cat(">>>   gender=-1.081(p=.011), R2=0.021\n\n")

# ============================================================================
# MODEL M2: Binary Logit — Definite Exit Intent
# ============================================================================
cat("====================================================================\n")
cat("M2: Definite Exit Intent (Binary Logit)\n")
cat("====================================================================\n")

m2_data <- df[, c("exit_definite","expectation_gap","justice","gharar",
                  "dignity","income","age","experience","platform_both","fulltime")]
m2_data <- na.omit(m2_data)
cat("n =", nrow(m2_data), "\n")
cat("n_positive (=5):", sum(m2_data$exit_definite),
    "(", round(100*mean(m2_data$exit_definite),1), "%)\n\n")

m2 <- glm(exit_definite ~ expectation_gap + justice + gharar + dignity +
                          income + age + experience + platform_both + fulltime,
          data = m2_data, family = binomial(link = "logit"))

cat("Coefficients:\n")
print(round(coef(summary(m2)), 4))

cat("\nOdds Ratios:\n")
print(round(exp(coef(m2)), 3))

ll2 <- logLik(m2); ll2_null <- logLik(update(m2, . ~ 1))
cat("\nMcFadden Pseudo R2:", round(1 - as.numeric(ll2/ll2_null), 4), "\n")

auc2 <- compute_auc(m2_data$exit_definite, predict(m2, type = "response"))
cat("AUC:", round(auc2, 4), "\n")

cat("\n>>> Python M2 (clean, n=444), پس از اصلاحات schema:\n")
cat(">>>   justice=-0.230(OR=0.79,p=.057), gharar=0.268(OR=1.31,p=.037),\n")
cat(">>>   dignity=-0.626(OR=0.53,p<.001), R2=0.090, AUC=0.695\n\n")

# ============================================================================
# MODEL M3: Ordered Logit — Job Dissatisfaction
# ============================================================================
cat("====================================================================\n")
cat("M3: Job Dissatisfaction (Ordered Logit)\n")
cat("====================================================================\n")

m3_data <- df[, c("satisfaction","income_cv","transparency","dignity","support_quality",
                  "age","experience","platform_both","fulltime")]
m3_data <- na.omit(m3_data)
m3_data$satisfaction <- factor(m3_data$satisfaction, ordered = TRUE)
cat("n =", nrow(m3_data), "\n\n")

m3 <- polr(satisfaction ~ income_cv + transparency + dignity + support_quality + age +
                    experience + platform_both + fulltime,
           data = m3_data, Hess = TRUE, method = "logistic")

ct3 <- coef(summary(m3))
p3 <- pnorm(abs(ct3[, "t value"]), lower.tail = FALSE) * 2
ct3 <- cbind(ct3, "p value" = round(p3, 4))
cat("Coefficients:\n")
print(round(ct3[1:8, ], 4))

ll3 <- logLik(m3); ll3_null <- logLik(update(m3, . ~ 1))
cat("\nMcFadden Pseudo R2:", round(1 - as.numeric(ll3/ll3_null), 4), "\n")
cat("\n>>> Python M3 (clean, n=444): DV=satisfaction, با support_quality\n")
cat(">>>   income_cv=0.957(p=.042), dignity=1.013(p<.001),\n")
cat(">>>   support_quality=0.559(p<.001), work_type=0.616(p=.022), R2=0.133\n\n")

cat("====================================================================\n")
cat("VERIFICATION COMPLETE\n")
cat("If R coefficients match Python within ~2%, results are CONFIRMED.\n")
cat("====================================================================\n")
