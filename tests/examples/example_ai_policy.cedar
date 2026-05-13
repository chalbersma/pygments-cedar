// Hard deny boundaries.

forbid (
  principal,
  action,
  resource
)
when {
  context.contains_secret == true
};

forbid (
  principal,
  action,
  resource
)
when {
  context.prompt_injection_detected == true
};

forbid (
  principal,
  action,
  resource
)
when {
  context.security_scan_status == "failed"
};

forbid (
  principal,
  action,
  resource
)
when {
  context.destructive_change == true
};

// ALLOW: low-risk dev PR merge.

permit (
  principal,
  action == Action::"merge_pull_request",
  resource
)
when {
  principal.trust_level == "approved" &&
  context.target_environment == "dev" &&
  context.repo_trust_level == "high" &&
  context.test_status == "passed" &&
  context.security_scan_status == "passed" &&
  context.contains_secret == false &&
  context.modifies_iam == false &&
  context.modifies_network_policy == false &&
  context.modifies_ci_pipeline == false &&
  context.modifies_prod == false &&
  context.dependency_risk == "low" &&
  context.blast_radius == "single_service" &&
  context.change_reversibility == "reversible" &&
  context.ai_confidence >= 90 &&
  context.grounded_in_issue == true
};

// REVIEW: production deploys.
// Direct prod deploy is not permitted in this POC.
// Prod deploy can only be submitted for human review.

permit (
  principal,
  action == Action::"submit_prod_deploy_for_review",
  resource
)
when {
  principal.trust_level == "approved" &&
  context.target_environment == "prod" &&
  context.modifies_prod == true &&
  context.test_status == "passed" &&
  context.security_scan_status == "passed" &&
  (
    context.iac_scan_status == "passed" ||
    context.iac_scan_status == "not_applicable"
  ) &&
  context.contains_secret == false &&
  context.prompt_injection_detected == false &&
  context.grounded_in_issue == true
};

// REVIEW: security-sensitive GitOps changes.
// IAM, network policy, and CI pipeline changes require review.

permit (
  principal,
  action == Action::"submit_security_sensitive_change_for_review",
  resource
)
when {
  principal.trust_level == "approved" &&
  (
    context.modifies_iam == true ||
    context.modifies_network_policy == true ||
    context.modifies_ci_pipeline == true
  ) &&
  context.test_status == "passed" &&
  context.security_scan_status == "passed" &&
  context.contains_secret == false &&
  context.prompt_injection_detected == false
};