# cmpe-api-proxy
<a name="readme-top"></a>

# 📗 Table of Contents

<details>

- [📖 About the Project](#about-project)
  - [🛠 Built With](#built-with)
- [💻 Getting Started](#getting-started)
  - [Clone](#clone)
  - [Prerequisites](#prerequisites)
  - [Install](#install)
  - [Run](#run)
  - [Tests](#tests)
- [🤝 Contributing](#contributing)

</details>


# 📖 [CMPE] <a name="about-project"></a>

## About The Project

**CMPE PROXY** is a proxy used to insure communication between CMPE (platform management webservice) and Terrafom entreprise in a secure way.


## 🛠 Built With <a name="built-with"></a>

[![Docker][Docker.com]][Docker-url]
[![Python][Python.org]][Python-url]
[![FastAPI][FastAPI.org]][FastAPI-url]

<!-- MARKDOWN LINKS & IMAGES -->
<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->
[Docker.com]: https://img.shields.io/badge/Docker-1d63ed?style=for-the-badge&logo=docker&logoColor=white
[Docker-url]: https://www.docker.com/
[FastAPI.org]: https://img.shields.io/badge/FastAPI-009485?style=for-the-badge&logo=fastapi&logoColor=white
[FastAPI-url]: https://fastapi.tiangolo.com/
[Python.org]: https://img.shields.io/badge/Python-000000?style=for-the-badge&logo=python&logoColor=white
[Python-url]: https://www.python.org/

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## 💻 Getting Started <a name="getting-started"></a>

To get a local copy up and running, follow these steps.

### Prerequisites <a name="prerequisites"></a>

This project uses [PDM](https://pdm-project.org/latest/) a Python package and dependancy manager.

The project is a Euro Information project, hence the installation must use the Euro Information repositories.

```bash
$ export PIP_INDEX_URL="https://repo.cm-cic.fr/artifactory/api/pypi/all-pypi-dev/simple/"
$ export PIP_TRUSTED_HOST="repo.cm-cic.fr"
```

```bash
$ pip install pdm
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Clone <a name="clone"></a>

1. Clone the project

```bash
$ git clone https://gitlab.cm-cic.fr/cmaf/ei/3000/3p00/3p30/cmpe/cmpe-api-proxy.git
```

### Install <a name="install"></a>

0. Move into the project

```bash
$ cd cmpe-api
```

1. Create a Python 3.12 virtual environment :

```bash
$ pdm venv create --with-pip 3.12
```

2. Install the dependencies and the various python packages :

```bash
$ pdm install
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Run <a name="run"></a>

2. The project use uvicorn as a wsgi for FastAPI :

```bash
$ python.exe -m uvicorn r_cmpe.cmpe.app:app --host 0.0.0.0 --port 8080 --reload --log-level debug 
```

or, using duty :

```bash
$ pdm run duty run
```

or, using pdm scripts :

```bash
$ pdm start
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Tests <a name="tests"></a>

To run tests, run the following command:

```bash
$ pytest -n auto -k match tests
```

or, using pdm

```bash
$ pdm run pytest
```

or

```bash
$ pdm run duty tests
```

or

```bash
$ pdm test
````

<p align="right">(<a href="#readme-top">back to top</a>)</p>


## 🤝 Contributing <a name="contributing"></a>

When contributing, please update the `pdm.lock` file with the following 
commands :

1. Update the `pdm.lock` file

```bash
$ pdm lock
```

2. Update your local environment

```bash
$ pdm sync
```

And run various checkers to validate your code :

1. `mypy`

```
$ pdm run mypy src
```

or 

```
$ pdm check-types
```


<p align="right">(<a href="#readme-top">back to top</a>)</p>
