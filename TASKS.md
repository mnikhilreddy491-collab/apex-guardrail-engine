# 20 Performable SWE-bench Developer Tasks in Aegis Guardrail Engine

This document contains 20 distinct coding, debugging, and audit rule tasks that can be performed in this repository. These tasks cover core linearization logic, CLI features, template parsing extensions, and specific compliance plugins.

---

### Core Engine Tasks

#### Task 1: Weighted Method Resolution Order (MRO) Merge Strategy
- **Module**: `src/aegis_guardrail_engine/core/linearizer.py`
- **Description**: Add support for weight-based tie-breakers in C3 linearization where policies can declare a `"weight"` property, preferring heavier weights over lexicographical order.
- **Verification**: `tests/test_linearizer.py`

#### Task 2: LRU Caching for Template AST Nodes
- **Module**: `src/aegis_guardrail_engine/core/template.py`
- **Description**: Implement a thread-safe custom LRU cache for template rendering, allowing users to configure cache TTL dynamically via context.
- **Verification**: `tests/test_template.py`

#### Task 3: Template Filter for Regex Matching and Replacement
- **Module**: `src/aegis_guardrail_engine/core/template.py`
- **Description**: Introduce a `regex_replace(pattern, replacement)` template filter to execute sub-string replacements during interpolation.
- **Verification**: `tests/test_template.py`

#### Task 4: Cytoscape.js Format Color Styling
- **Module**: `src/aegis_guardrail_engine/core/visualizer.py`
- **Description**: Extend Cytoscape.js JSON output to attach color nodes based on policy depth or rule count in the inheritance tree.
- **Verification**: `tests/test_visualizer.py`

#### Task 5: Dynamic Secret Decryption Hook
- **Module**: `src/aegis_guardrail_engine/core/reconciler.py`
- **Description**: Enable the reconciler to accept a custom decryption callback to unseal secrets on-the-fly rather than relying only on the secure vault wrapper.
- **Verification**: `tests/test_reconciler.py`

---

### CLI Tasks

#### Task 6: CLI Compliance Remediation Auto-Fix Flag
- **Module**: `src/aegis_guardrail_engine/cli.py`
- **Description**: Add a `--fix` option to `audit` command that writes suggested remediations directly to the target configuration files.
- **Verification**: `tests/test_cli.py`

#### Task 7: JSON Schema Export Command
- **Module**: `src/aegis_guardrail_engine/cli.py`
- **Description**: Implement an `export-schema` subcommand that prints the formal JSON schema of Aegis policies to stdout.
- **Verification**: `tests/test_cli.py`

---

### Compliance Plugin Tasks

#### Task 8: AWS IAM - Enforce MFA for Administrative Actions
- **Module**: `src/aegis_guardrail_engine/plugins/aws_iam.py`
- **Description**: Flag administrative actions like `iam:CreateAccessKey` when no condition block checking `aws:MultiFactorAuthPresent == true` is defined.
- **Verification**: `tests/test_plugin_aws_iam.py`

#### Task 9: GCP IAM - Service Account Key Expiry
- **Module**: `src/aegis_guardrail_engine/plugins/gcp_iam.py`
- **Description**: Audit service account configurations to verify key rotation limit does not exceed 90 days.
- **Verification**: `tests/test_plugin_gcp_iam.py`

#### Task 10: Azure RBAC - Subscription-Level Wildcards
- **Module**: `src/aegis_guardrail_engine/plugins/azure_rbac.py`
- **Description**: Scan role definitions to reject wildcard actions (`*`) assigned at subscription level scope.
- **Verification**: `tests/test_plugin_azure_rbac.py`

#### Task 11: Kubernetes RBAC - Privileged HostPath Volume Mounts
- **Module**: `src/aegis_guardrail_engine/plugins/k8s_rbac.py`
- **Description**: Flag cluster roles or bindings allowing write access to pods mounting the host filesystem (`hostPath`).
- **Verification**: `tests/test_plugin_k8s_rbac.py`

#### Task 12: GitHub Actions - Untrusted external forks checkout
- **Module**: `src/aegis_guardrail_engine/plugins/github_actions.py`
- **Description**: Flag checkout steps in workflows triggered by `pull_request_target` that do not verify fork commits.
- **Verification**: `tests/test_plugin_github_actions.py`

#### Task 13: Nginx Ingress - Reject TLS protocols under 1.2
- **Module**: `src/aegis_guardrail_engine/plugins/nginx_ingress.py`
- **Description**: Raise high severity alerts if server annotations list TLSv1.0 or TLSv1.1 protocols.
- **Verification**: `tests/test_plugin_nginx_ingress.py`

#### Task 14: Okta Auth - Require Network Zone for Authentication
- **Module**: `src/aegis_guardrail_engine/plugins/okta_auth.py`
- **Description**: Flag policies where `session_max_lifetime_hours` is greater than 12 and `network_zone_required` is false.
- **Verification**: `tests/test_plugin_okta_auth.py`

#### Task 15: PostgreSQL DB - Revoke Default Public Schema Create Grants
- **Module**: `src/aegis_guardrail_engine/plugins/postgres_db.py`
- **Description**: Audit database permissions to flag standard users with CREATE privilege on the `public` schema.
- **Verification**: `tests/test_plugin_postgres_db.py`

#### Task 16: Slack Notify - Public Channel Secrets Leak Prevention
- **Module**: `src/aegis_guardrail_engine/plugins/slack_notify.py`
- **Description**: Scan channel config bindings to flag routing of high-severity alerts to general public channels.
- **Verification**: `tests/test_plugin_slack_notify.py`

#### Task 17: HashiCorp Vault - Token Max TTL Limits
- **Module**: `src/aegis_guardrail_engine/plugins/vault_secrets.py`
- **Description**: Flag token policies defining default or maximum client token TTL greater than 24 hours.
- **Verification**: `tests/test_plugin_vault_secrets.py`

#### Task 18: Cloudflare WAF - Enforce Authenticated Origin Pulls
- **Module**: `src/aegis_guardrail_engine/plugins/cloudflare_waf.py`
- **Description**: Verify zones to ensure certificate-based origin pulls are enforced.
- **Verification**: `tests/test_plugin_cloudflare_waf.py`

#### Task 19: Docker Security - Block socket mount to container
- **Module**: `src/aegis_guardrail_engine/plugins/docker_security.py`
- **Description**: Block containers mapping `/var/run/docker.sock` to prevent docker-in-docker privilege escalation.
- **Verification**: `tests/test_plugin_docker_security.py`

#### Task 20: Snowflake policies - ACCOUNTADMIN Role Restrictions
- **Module**: `src/aegis_guardrail_engine/plugins/snowflake_policies.py`
- **Description**: Flag analytic tables where columns containing dynamic tags lack query-masking functions.
- **Verification**: `tests/test_plugin_snowflake_policies.py`
