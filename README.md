<div align="center">

# AutoNetOps

### A practical, end-to-end DevOps starter for shipping a containerized service.

[![CI](https://github.com/mohddilshadkhan2003/DevOps_02/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/mohddilshadkhan2003/DevOps_02/actions/workflows/ci.yml)
[![License](https://img.shields.io/github/license/mohddilshadkhan2003/DevOps_02?color=success)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)

</div>

Build, test, package, and deploy a lightweight Flask service with a focused toolchain: Docker Compose for local development, GitHub Actions for CI and image publishing, Kubernetes manifests for deployment, and Terraform examples for AWS infrastructure.

## What's inside

| Capability | Tools |
| --- | --- |
| Application | Python 3.11, Flask, SQLite health checks |
| Local development | Docker, Docker Compose, Make |
| Continuous integration | GitHub Actions, unit tests, Docker build |
| Container publishing | GitHub Container Registry (GHCR) |
| Deployment and infrastructure | Kubernetes, Terraform, AWS |

## Delivery pipeline

```mermaid
flowchart LR
    dev[Developer] -->|push or pull request| ci[GitHub Actions CI]
    ci --> tests[Tests]
    tests --> image[Docker image build]
    dev -->|push to main| publish[Publish workflow]
    publish --> ghcr[GitHub Container Registry]
    ghcr --> cluster[Kubernetes]
    terraform[Terraform] --> aws[AWS infrastructure]
```

## Get started

**Prerequisites:** Git, Docker with the Compose plugin, and Make.

```bash
git clone https://github.com/mohddilshadkhan2003/DevOps_02.git
cd DevOps_02
make -f autonetops-devops/Makefile run
```

The service starts at [http://localhost:8000](http://localhost:8000). Check the readiness endpoint at [http://localhost:8000/health](http://localhost:8000/health).

Stop the service with:

```bash
make -f autonetops-devops/Makefile stop
```

## Common tasks

Run these commands from the repository root:

| Task | Command |
| --- | --- |
| Build the image | `make -f autonetops-devops/Makefile build` |
| Start the local stack | `make -f autonetops-devops/Makefile run` |
| Run tests | `make -f autonetops-devops/Makefile test` |
| View service logs | `make -f autonetops-devops/Makefile logs` |
| Initialize Terraform | `make -f autonetops-devops/Makefile tf-init` |
| Preview Terraform changes | `make -f autonetops-devops/Makefile tf-plan` |
| Apply Kubernetes manifests | `make -f autonetops-devops/Makefile k8s-apply` |

Kubernetes and Terraform tasks require a configured cluster or cloud account. Review the manifests and Terraform variables before applying infrastructure changes.

## Repository layout

```text
.
├── .github/                 # GitHub Actions, issue, and pull request templates
├── autonetops-devops/
│   ├── docker/              # Flask app, Dockerfile, Compose configuration
│   ├── k8s/                 # Kubernetes Deployment and Service
│   ├── scripts/             # Deployment and publishing helpers
│   ├── terraform/           # AWS infrastructure example
│   ├── tests/               # Application tests
│   └── Makefile             # Common development and deployment tasks
├── .env.example
└── README.md
```

## Configuration

The Compose setup accepts `APP_ENV`, `APP_PORT`, `DATASTORE_URL`, and `COMPOSE_PROJECT_NAME`; defaults are documented in [`.env.example`](.env.example). For local development, override the port like this:

```bash
APP_PORT=8080 make -f autonetops-devops/Makefile run
```

## Contributing

Issues and pull requests are welcome. See the [contribution guide](autonetops-devops/CONTRIBUTING.md) and [code of conduct](autonetops-devops/CODE_OF_CONDUCT.md) before contributing.

## License

Distributed under the [MIT License](LICENSE).

