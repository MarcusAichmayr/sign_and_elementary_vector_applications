from setuptools import setup


# Get information from separate files (README)
def readfile(filename):
    with open(filename, encoding="utf-8") as f:
        return f.read()


setup(
    name="sign_and_elementary_vector_applications",
    version="1.2",
    description="Applications of sign vectors and elementary vectors",
    long_description=readfile("README.md"),
    long_description_content_type="text/markdown",
    url="https://github.com/MarcusAichmayr/sign_and_elementary_vector_applications",
    author="Marcus S. Aichmayr",
    author_email="aichmayr@mathematik.uni-kassel.de",
    license="GPL-3.0-or-later",
    packages=[
        "applications",
    ],
    python_requires=">=3.10",
    install_requires=["elementary_vectors>=2.5", "sign_vectors>=1.5", "certlin>=1.5", "sign_crn>=2.6"],
)
