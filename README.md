# COMP 6710 Fall 2026 SQA Project

**Team name** ManifestCheck  
**Team member** Robbie (rag0062)

This project applies fuzzing, forensic logging, and continuous integration to
the course provided SLI KUBE Kubernetes manifest scanner.

## Run the SQA checks

Use Python 3.12 and install the dependencies in a virtual environment.

```sh
python -m pip install -r requirementsSqa.txt
python -m unittest testParsing
python -c "from pathlib import Path; Path('runLogs').mkdir(exist_ok=True)"
python fuzz.py --seed 6710 --trials 200 --forensics runLogs/forensics.log
```

See [SQA-REPO.md](SQA-REPO.md) for the results, the parser defect, and the
verification status.



[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT) 

[![forthebadge made-with-python](http://ForTheBadge.com/images/badges/made-with-python.svg)](https://www.python.org/)

[![SLI KUBE quality checks](https://github.com/robbiegaf/ManifestCheck-FALL2026-SQA/actions/workflows/quality.yml/badge.svg)](https://github.com/robbiegaf/ManifestCheck-FALL2026-SQA/actions/workflows/quality.yml)


# Taintube: Taint Tracking for Security Analysis of Kubernetes Manifests 

## Development Environment
We use Conda to manage the virtual environment for KubeSec. To see the content of the environment, see [environment.yml](./environment.yml).

To use the environment, use the following commands.

```bash
#Create
conda env create -f environment.yml

#Activate
conda activate KUBESEC

#Deactivate
conda deactivate

#Export (if you modify the environment)
conda env export --from-history > environment.yml
```

## Running the tool

The inherited Docker environment needs the dependencies in `requirementsSqa.txt`
and Mike Farah's `yq` executable. Docker execution remains unverified.
Use the Python commands above to reproduce the SQA checks.

The tool is available as a Docker image: https://hub.docker.com/repository/docker/akondrahman/sli-kube 

### Instruction to run the tool from Docker Hub:

* docker rm $(docker ps -a -f status=exited -f status=created -q)
* docker rmi -f $(docker images -a -q)
* `docker pull akondrahman/sli-kube`
* docker images -a
* `docker run --rm -it akondrahman/sli-kube bash`
* `cd SLI-KUBE-WORK/KubeSec-master/`
* `python3 main.py /path/to/manifests`

### Build and run locally
You can also build the docker container locally.

After running the tool, you will find a CSV file called 'slikube_results.csv' in the scanned directory.

```bash
#Build the image
docker build -t slikube .

#Run the container 
#Replace '/Users/phu/Desktop/tf-open-source/aws-eks-base' with your local path
docker run --rm -v /Users/phu/Desktop/tf-open-source/aws-eks-base:/iac --name slikube slikube /iac
```

## Upstream contributors 

Akond Rahman (Lead), Rahul Pandita, and Shazibul Islam Shamim 


