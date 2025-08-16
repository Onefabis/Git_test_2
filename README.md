## Installation:
```bash
git clone --recurse-submodules https://github.com/Onefabis/PFX_docs_project

```
![Structure](img/PFX_docs_structure.png)
## Structure:
docs - raw editable Markdown files
myst-editor - handy WYSIWYG editor for MD files in 'docs' directory
sphinx - advanced documentation generator. It converts MD in 'docs' directory to the static HTML docs

## Fast usage:
1. Install latest python
2. Go to the new directory `cd PFX_docs_project/sphinx`
3. Create python env for sphinx: `python -m venv sphinx_venv`
4. Activate python env `sphinx_venv/Scripts/activate`
5. Then run `pip install -r requirements.txt`
6. After installation complete, deactivate python environment for sphinx: `deactivate`
7. Then go to the myst directory: `cd ../myst-editor`
8. Run `python -m venv myst_venv`
9. Activate it `myst_venv/Scripts/activate` (on Win OS)
10. Then run `pip install -r requirements.txt`
11. Now you can launch **launch_sphinx_editor_server.bat** if you want to use WYSIWYG editor in your default browser
12. And then you can use **build_sphinx.bat** if you want to generate HTML static docs from MD files.

## Myst-editor development:
1. Go to the `myst-editor` folder
2. Install required `npm install vite@^6.0.0`
3. Before the first build, make sure that you run the command in the PowerShell with memory increased for the vite build: `$env:NODE_OPTIONS="--max-old-space-size=8192"`
4. Then run ```npm i && npm run build``` it shoud create dist folder under `myst-editor/src/`
