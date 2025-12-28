"""
Setup script for Compliance Auditor
"""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="compliance-auditor",
    version="1.0.0",
    author="Compliance Team",
    author_email="compliance@company.com",
    description="Professional compliance auditor for SOC2, GDPR, and HIPAA policy analysis",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/company/compliance-auditor",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Legal Industry",
        "Intended Audience :: Information Technology",
        "Topic :: Security",
        "Topic :: Office/Business :: Financial :: Accounting",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "api": ["fastapi", "uvicorn", "python-multipart"],
        "test": ["pytest", "pytest-asyncio"],
        "dev": ["black", "flake8", "mypy"],
    },
    entry_points={
        "console_scripts": [
            "compliance-auditor=cli:main",
            "compliance-api=api:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["samples/*.txt", "*.md"],
    },
)