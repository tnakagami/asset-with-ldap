# Asset management with LDAP

This tool manages stock and cash.

## Assumption
I assume that host environment is satisfied with the following conditions.

| Name | Detail | Command |
| :--- | :--- | :--- |
| Device | Raspberry Pi 3 Model B Plus Rev 1.3 | `cat /proc/cpuinfo | sed -e "s/\s\s*/ /g" | grep -oPi "(?<=model)(.*)" | tr -d ':'` |
| Architecture | aarch64 (64-bit) | `uname -m` |
| OS | Debian GNU/Linux 13 (trixie) | `cat /etc/os-release | grep -oP '(?<=PRETTY_NAME=")(.*)(?=")'` |

But because of using docker environment, you can use the other architecture such as amd64, arm64v8, i386 etc.

## Prerequisite
1. Install `git` and `docker` to your pc and enable each service.
1. Run the following command and change current directory to this project.

    ```bash
    git clone https://github.com/tnakagami/asset-with-ldap.git
    ```

1. Create `.env` files by following markdown files.

    | Target | Path | Detail |
    | :--- | :--- | :--- |
    | postgres | `./env_files/postgres/.env` | [`README.md`](./env_files/postgres/README.md) |
    | backend | `./env_files/backend/.env` | [`README.md`](./env_files/backend/README.md) |
