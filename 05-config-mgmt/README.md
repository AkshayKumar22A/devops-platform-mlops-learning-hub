# Configuration management and infrastructure as code

Make infrastructure and host configuration reviewable, repeatable, and safe to tear down. Follow [Phase 7](../Roadmap.md#phase-7---configuration-management-and-infrastructure-as-code).

- `ansible/playbooks/` and `ansible/roles/` - host configuration and reusable tasks.
- `ansible/` - a local Vagrant + VirtualBox lab for practicing Ansible safely; see its [setup guide](ansible/README.md).
- `terraform/modules/` and `terraform/environments/` - reusable infrastructure definitions and environment composition.

Run cloud exercises only with cost controls and least-privilege credentials. Terraform state and secrets must not be committed.
