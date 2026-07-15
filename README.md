# Aegis Guardrail & Compliance Engine

Aegis is a next-generation security posture management and configuration auditing policy graph engine. It models access control rules, interpolates vault/env secrets, linearizes inheritance using a C3 Method Resolution Order (MRO) algorithm, and audits system configurations across cloud environments, containers, databases, and CI/CD pipelines.

## Features
- **Hierarchical Inheritance**: Linearizes complex multi-inheritance policy groups with C3 MRO and customizable tie-breakers.
- **Lexical Scoping**: Resolves and interpolates templated secrets with recursion limit checks, cycle verification, and loop-parent scope tracking.
- **Specific Wildcard Matching**: Evaluates hierarchical string paths matching wildcard rules with specific prioritization logic.
- **25 Compliance Plugins**: Pre-built security audits for AWS, GCP, Azure, Kubernetes RBAC, Docker, Jenkins, Slack, Nginx, PostgreSQL, Snowflake Data Masking, Terraform Security Groups, and more.
- **Visualization Layouts**: Formats the policy graph structure into Cytoscape.js, Graphviz DOT, and ASCII tree layouts.
- **Concurrent Engine**: Validates resources using parallel workers.

## Installation
```bash
pip install -r requirements.txt
pip install -e .
```

## CLI Usage
```bash
# Reconcile a service policy group
aegis reconcile --dir examples/ --policy production_app

# Audit config files using standard compliance plugins
aegis audit --plugin aws_iam --file iam_policy.json
```
