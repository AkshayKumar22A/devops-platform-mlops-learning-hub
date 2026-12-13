# Ansible learning lab

What is in this folder?

| Path                                                  | Purpose                                                                                              |
| ----------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| [`Vagrantfile`](./Vagrantfile)                       | Defines four VMs, their Ubuntu ARM64 box, resources, names, and localhost SSH ports.                 |
| [`ansible.cfg`](./ansible.cfg)                       | Selects this folder's inventory and lab-specific Ansible settings.                                   |
| [`inventory.ini`](./inventory.ini)                   | Maps Ansible node names to their localhost SSH ports and Vagrant-generated keys.                     |
| [`playbooks/baseline.yml`](./playbooks/baseline.yml) | Installs `curl`, `git`, and `htop`, then writes `/etc/ansible-learning.conf` on each target. |
| `roles/`                                            | Place reusable Ansible roles here as you progress through the exercises.                             |
| [`scripts/test-lab.sh`](./scripts/test-lab.sh)       | Starts and tests 2, 3, or 4 VMs, then verifies SSH, configuration, and idempotence.                  |
| `.vagrant/`                                         | Local Vagrant state and private SSH keys; ignored by Git.                                            |

## 1. Check prerequisites

Run commands from this folder so Ansible automatically loads `ansible.cfg`:

```sh
vagrant --version       # Vagrant CLI for creating and managing VMs
VBoxManage --version    # VirtualBox provider used by Vagrant
ansible --version       # Ansible controller installed on the Mac
vagrant validate        # Check the Vagrantfile before starting VMs
```

## 2. Create and configure the lab

From the repository root, enter this folder:

```sh
cd 05-config-mgmt/ansible
```

Run the test script with the number of nodes you want:

```sh
bash scripts/test-lab.sh 2  # Start 2 VMs and test SSH/configuration
bash scripts/test-lab.sh 3  # Start 3 VMs and test SSH/configuration
bash scripts/test-lab.sh 4  # Start 4 VMs and test SSH/configuration
```

The first run downloads the pinned Ubuntu box. The script starts the selected VMs, checks SSH with Ansible's `ping` module, applies the baseline playbook, reads back the managed configuration file, and reapplies the playbook to confirm the second run makes no changes. It leaves the VMs running.

You can also manage VMs manually. Vagrant calls the first VM `default` to preserve its existing state; in this lab it is **node 1**. The others are named `node2`, `node3`, and `node4`.

```sh
vagrant up default node2 --provider virtualbox  # Create/start nodes 1 and 2
vagrant up node3                                # Add/start node 3
vagrant up node4                                # Add/start node 4
vagrant status                                  # Show each VM's state
```

## 3. SSH into a node from the Local

Use Vagrant's SSH command from this folder; it selects the correct key and port:

```sh
vagrant ssh default  # Connect to node 1
vagrant ssh node2    # Connect to node 2
vagrant ssh node3    # Connect to node 3
vagrant ssh node4    # Connect to node 4
```

Type `exit` to leave the VM shell. If using plain `ssh`, specify the port with `-p` and the username before the host.

| Node | Vagrant name |  SSH port | Private key path                                     |
| ---- | ------------ | --------: | ---------------------------------------------------- |
| 1    | `default`  | `25422` | `.vagrant/machines/default/virtualbox/private_key` |
| 2    | `node2`    | `25423` | `.vagrant/machines/node2/virtualbox/private_key`   |
| 3    | `node3`    | `25424` | `.vagrant/machines/node3/virtualbox/private_key`   |
| 4    | `node4`    | `25425` | `.vagrant/machines/node4/virtualbox/private_key`   |

For example, connect to node 1 directly:

```sh
ssh -i .vagrant/machines/default/virtualbox/private_key \
  -p 25422 vagrant@127.0.0.1
```

## 4. Use Ansible to learn

Ansible commands run on the Mac, in this folder. Start the target VMs first; only target nodes that are running.

```sh
ansible-inventory --graph
ansible all -m ansible.builtin.ping
ansible-playbook playbooks/baseline.yml --limit node1,node2
```

- `ansible-inventory --graph` shows the hosts Ansible reads from [`inventory.ini`](./inventory.ini).
- `ansible all -m ansible.builtin.ping` checks SSH and Python on every inventory host; run it when all four nodes are up.
- `--limit node1,node2` applies a playbook only to the listed nodes.
- `ansible-playbook --check --diff playbooks/baseline.yml --limit node1,node2` previews the changes without applying them.
- `ansible node1 -m ansible.builtin.command -a "cat /etc/ansible-learning.conf"` inspects the configuration file on node 1.

## 5. Stop or remove the lab

```sh
vagrant halt                    # Shut down all VMs but keep their disks
vagrant up default node2        # Start selected VMs again
vagrant destroy default node2  # Remove only nodes 1 and 2; Vagrant asks to confirm
```

`vagrant destroy` deletes the selected VMs and their local data. Keep this lab limited to disposable hosts; do not point it at production systems.
