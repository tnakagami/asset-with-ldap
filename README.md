# Asset management with LDAP

This tool manages stock and cash.

## Prerequisite
I assume that host environment is satisfied with the following conditions.

| Name | Detail | Command |
| :--- | :--- | :--- |
| Device | Raspberry Pi 3 Model B Plus Rev 1.3 | `cat /proc/cpuinfo \| sed -e "s/\s\s*/ /g" \| grep -oPi "(?<=model)(.*)" \| tr -d ':'` |
| Architecture | aarch64 (64-bit) | `uname -m` |
| OS | Debian GNU/Linux 13 (trixie) | `cat /etc/os-release \| grep -oP '(?<=PRETTY_NAME=")(.*)(?=")'` |

But because of using docker environment, you can use the other architecture such as amd64, arm64v8, i386 etc.

## Preparations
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

1. Create `.env` file in the top directory of current project. The `.env` file consists of two environment variables.

    | Environment variable | Example | Enables (option) |
    | :--- | :--- | :--- |
    | `ASSETMGMT_IP_ADDR` | 192.168.16.3 | 10.x.x.x, 172.17.x.x, 192.168.1.x, etc. |
    | `ASSETMGMT_TZ` | UTC | UTC, Asia/Tokyo, etc. |

    Please see [`env.sample`](./env.sample) for details.

1. Run the following command to create docker images.

    ```bash
    ./wrapper.sh build
    ```

1. Check [`README.md`](./backend/README.md) to initialize backend application.

## Execution
Type the following command, and then wait for a moment.

```bash
./wrapper.sh start
```