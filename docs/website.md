# Documentation website

The dependency-free `docs/index.html` is the existing GitHub Pages landing page.
It has been preserved and updated. The optional MkDocs build provides navigable
documentation with a responsive theme:

```sh
python -m pip install -r requirements-docs.txt
python -m mkdocs build
# Optional local preview:
python -m mkdocs serve
```

Generated `site/` is ignored. Review the output locally before publishing. GitHub
Pages can host the generated files, but changing the live Pages settings and
deploying needs owner approval. The current source changes do not deploy a site.
The build hook resolves repository-relative links leaving `docs/` to the review
branch on GitHub. Update that source branch after merge. The dependency-free
landing page is excluded from the MkDocs build to avoid two competing homepages.
Check build warnings before public deployment.
