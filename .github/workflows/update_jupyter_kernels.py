### script to update the kernel for all Jupyter notebooks to user-specified name, given as argv
### this will be run by GitHub Action to set Kernel to .venv before deploying website. Can also be run by user if their env has different name.
import glob
import json
import sys

venv_name = sys.argv[1]
### search recursively so notebooks at any depth (e.g. docs/Training/SDSA/) are included; skip build output
nbpaths = [p for p in glob.glob('**/*.ipynb', recursive=True) if '_build' not in p and '.ipynb_checkpoints' not in p]

for nbpath in nbpaths:
    ### load jupyter notebook into dict based on its json format
    with open(nbpath) as f:
        nbdict = json.load(f)
    ### update kernel metadata
    nbdict['metadata']['kernelspec']['display_name'] = venv_name
    nbdict['metadata']['kernelspec']['name'] = venv_name
    ### write updated dict to json/ipynb
    with open(nbpath, 'w') as f:
        json.dump(nbdict, f, indent=2)
