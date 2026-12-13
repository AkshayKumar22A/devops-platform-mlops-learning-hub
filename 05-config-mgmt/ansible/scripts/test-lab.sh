#!/usr/bin/env bash
set -euo pipefail

vm_count="${1:-2}"
case "$vm_count" in
  2|3|4) ;;
  *)
    echo "Usage: bash scripts/test-lab.sh [2|3|4]" >&2
    exit 2
    ;;
esac

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
lab_dir="$(cd -- "$script_dir/.." && pwd)"
cd "$lab_dir"

vm_names=(default)
target_hosts="node1"
for ((index = 2; index <= vm_count; index++)); do
  vm_names+=("node${index}")
  target_hosts+=",node${index}"
done

printf 'PURPOSE: Start %s disposable VirtualBox VM(s) for the Ansible lab.\n' "$vm_count"
vagrant up "${vm_names[@]}" --provider virtualbox

printf '%s\n' 'PURPOSE: Verify Ansible SSH access to every selected VM.'
ansible "$target_hosts" -m ansible.builtin.ping

printf '%s\n' 'PURPOSE: Configure packages and an Ansible-managed file on every selected VM.'
ansible-playbook playbooks/baseline.yml --limit "$target_hosts"

printf '%s\n' 'PURPOSE: Read back the managed file to verify the configured setting on each VM.'
ansible "$target_hosts" -m ansible.builtin.command -a "cat /etc/ansible-learning.conf"

printf '%s\n' 'PURPOSE: Reapply the playbook and fail if the second run changes any VM.'
second_run_output="$(ansible-playbook playbooks/baseline.yml --limit "$target_hosts")"
printf '%s\n' "$second_run_output"
if grep -Eq 'changed=[1-9][0-9]*' <<< "$second_run_output"; then
  echo "Idempotency check failed: the second playbook run reported changes." >&2
  exit 1
fi

printf 'SUCCESS: %s VM(s) accepted SSH, were configured, and passed the idempotency check.\n' "$vm_count"
