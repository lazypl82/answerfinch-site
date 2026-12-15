"""Pages added after the pinned baselines (visual rhythm 94562f5, experience 9cbd721).

A new page has no baseline text to compare, so the copy guard can't pin it. Register each new page here
with its publish date; the guards then:
- skip the baseline copy comparison for that page only (its copy is checked by fact review and render),
- require its sitemap entry to exist once with this lastmod, and keep every other sitemap line pinned.
An unregistered new page under help/ still fails the guards.
"""

# path (repo-relative) -> lastmod (YYYY-MM-DD)
NEW_PAGES = {
<<<<<<< HEAD
    'help/es/conditional-email-notifications.html': '2026-12-14',
    'help/pt/conditional-email-notifications.html': '2026-12-14',
    'help/ja/conditional-email-notifications.html': '2026-12-14',
    'help/ko/conditional-email-notifications.html': '2026-12-14',
    'help/es/email-notifications-multiple-people.html': '2026-12-14',
    'help/pt/email-notifications-multiple-people.html': '2026-12-14',
    'help/ja/email-notifications-multiple-people.html': '2026-12-14',
    'help/ko/email-notifications-multiple-people.html': '2026-12-14',
    'help/es/personalized-confirmation-email.html': '2026-12-14',
    'help/pt/personalized-confirmation-email.html': '2026-12-14',
    'help/ja/personalized-confirmation-email.html': '2026-12-14',
    'help/ko/personalized-confirmation-email.html': '2026-12-14',
    'help/fix/namedvalues-undefined.html': '2026-12-14',
    'help/fix/works-on-run-not-on-submit.html': '2026-12-14',
    'help/fix/unverified-app-warning-trigger.html': '2026-12-14',
    'help/fix/daily-email-limit-reached.html': '2026-12-14',
    'help/fix/edit-response-link-in-email.html': '2026-12-15',
=======
    'help/es/conditional-email-notifications.html': '2026-12-15',  # #54 nav
    'help/pt/conditional-email-notifications.html': '2026-12-15',  # #54 nav
    'help/ja/conditional-email-notifications.html': '2026-12-15',  # #54 nav
    'help/ko/conditional-email-notifications.html': '2026-12-15',  # #54 nav
    'help/es/email-notifications-multiple-people.html': '2026-12-15',  # #54 nav
    'help/pt/email-notifications-multiple-people.html': '2026-12-15',  # #54 nav
    'help/ja/email-notifications-multiple-people.html': '2026-12-15',  # #54 nav
    'help/ko/email-notifications-multiple-people.html': '2026-12-15',  # #54 nav
    'help/es/personalized-confirmation-email.html': '2026-12-15',  # #54 nav
    'help/pt/personalized-confirmation-email.html': '2026-12-15',  # #54 nav
    'help/ja/personalized-confirmation-email.html': '2026-12-15',  # #54 nav
    'help/ko/personalized-confirmation-email.html': '2026-12-15',  # #54 nav
    'help/fix/namedvalues-undefined.html': '2026-12-15',  # #54 nav
    'help/fix/works-on-run-not-on-submit.html': '2026-12-15',  # #54 nav
    'help/fix/unverified-app-warning-trigger.html': '2026-12-15',  # #54 nav
    'help/fix/daily-email-limit-reached.html': '2026-12-15',  # #54 nav
>>>>>>> origin/main
}


def is_new(path):
    return path in NEW_PAGES


def sitemap_url(path):
    return 'https://answerfinch.com/' + path.removesuffix('index.html')
