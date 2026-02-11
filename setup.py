from setuptools import setup, find_packages

setup(
    name="iflow-mcp_ondics-ckan-mcp-server",
    version="0.0.1",
    description="MCP Server for CKAN API integration",
    author="Ondics GmbH",
    author_email="info@ondics.de",
    packages=find_packages(),
    python_requires=">=3.11",
    install_requires=[
        "mcp>=1.19.0",
        "aiohttp>=3.13.1",
        "asyncio>=3.4.3",
        "python-dotenv>=1.1.0",
        "uv>=0.8.9",
        "certifi==2025.8.3",
    ],
    entry_points={
        "console_scripts": [
            "ckan-mcp-server=mcp_ckan_server:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
    ],
)