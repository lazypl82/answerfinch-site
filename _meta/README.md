# Site metadata and indexing

Edit `pages.json` and run `python3 _meta/build.py` from the site root. Commit the generated metadata and sitemap together with the source so a rebuild does not undo any page descriptions.

Run `python3 _meta/test_trust.py` to check the trust pages, registered URLs and navigation links.

`indexnow-urls.txt` is a pending URL batch for the changelog, revised home metadata and the privacy page. The data-permissions section is indexed under the policy’s canonical URL. It does not submit anything on its own. After approved deployment, confirm each canonical URL returns HTTP 200 before submitting the batch with the existing site key. A submission is not confirmation of indexing.
