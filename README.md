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
2. Go to the new directory **PFX_docs_project**
3. Run `python -m venv venv` at the current git directory
4. Activate it `venv/Scripts/activate` (on Win OS)
5. Then run `pip install -r requirements.txt`
6. Now you can launch **launch_sphinx_editor_server.bat** if you want to use WYSIWYG editor in your default browser
7. And then you can use **build_sphinx.bat** if you want to generate HTML static docs from MD files.

## Myst-editor development:
1. Go to the `myst-editor` folder
2. Install required `npm install vite@^6.0.0`
3. Then run ```npm i && npm run build``` it shoud create dist folder under `myst-editor/src/`
