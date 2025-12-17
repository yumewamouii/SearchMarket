from pathlib import Path

from setuptools import find_packages, setup

ROOT = Path(__file__).parent


def read_requirements() -> list[str]:
    return [line.strip() for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines() if line.strip()]


setup(
    name="searchmarket",
    version="0.1.0",
    author="User",
    author_email="user@example.com",
    description="FastAPI service for collecting Russian market reviews",
    url="https://github.com/your-github-handle/searchmarket",
    project_urls={
        "Documentation": "https://searchmarket.readthedocs.io",
        "Source": "https://github.com/your-github-handle/searchmarket",
    },
    license="MIT",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    include_package_data=True,
    install_requires=read_requirements(),
    python_requires=">=3.11",
)
