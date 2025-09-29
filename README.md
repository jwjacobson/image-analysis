# Image analysis script - Google Vision

This script lets you generate analyses of images on the command line using the Google Vision API. 

## Prerequisites
1. [git](https://git-scm.com/downloads) (to clone the repo)
2. [uv](https://docs.astral.sh/uv/getting-started/installation/) (to manage dependencies and Python versions)

## Installation
[Clone this repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) and navigate to the image-generation directory:
```bash
git clone git@github.com:jwjacobson/image-analysis.git && cd image-analysis
```

Switch to the google-vision branch:
```bash
git switch google-vision
```

## Running the script
Type
```bash
uv run main.py
```
then type the path to your image. If the image is in the same folder as the script, the path is the same as the filename.

The analysis will be printed to standard output.

A sample image, `bucharest.jpg`, is provided for convenience, but feel free to use your own images.

### License
This script is [free software](https://www.fsf.org/about/what-is-free-software), released under version 3.0 of the GPL. Everyone has the right to use, modify, and distribute it subject to the [stipulations](https://github.com/jwjacobson/image-analysis/blob/google-vision/LICENSE) of that license.