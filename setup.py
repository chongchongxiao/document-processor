from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="document-processor",
    version="0.1.0",
    author="lichong",
    author_email="linus.lc@alibaba-inc.com",
    description="A comprehensive document processing tool for PDF, Word, and PowerPoint files",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/document-processor",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
    python_requires=">=3.8",
    install_requires=[
        "python-docx>=0.8.11",
        "python-pptx>=0.6.21",
        "PyPDF2>=3.0.1",
        "pdfplumber>=0.9.0",
        "lxml>=4.9.1",
        "beautifulsoup4>=4.11.1",
    ],
    entry_points={
        "console_scripts": [
            "doc-processor=document_processor.cli:main",
        ],
    },
)