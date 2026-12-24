"""Guides cut or rewritten as a whole after the pinned baseline (lazylabs-ops#112, 2026-12-24 content audit).

Listing hundreds of old/new sentence pairs would hide the change instead of guarding it, so a page here is pinned by the
SHA-256 of its whole <main>: any later edit fails the guard until the hash is approved again. Everything outside <main>
(head, header, footer) is still compared with the pinned baseline. The date is the page's lastmod and dateModified; None
means the page keeps its date (only repetition or trivia was removed). Print current hashes: python3 _meta/rewritten.py
MOVED pages hold only the redirect that _meta/build.py writes from pages.json "moved"."""
import hashlib
import json
import re
from pathlib import Path

REWRITTEN = {
    'help/conditional-email-notifications.html': ('2026-12-24', '8f8092db7cf69a36e7561093daa53e9f26d4dbc1cff259401f38a60a24d385ff'),
    'help/email-notifications-with-responses.html': ('2026-12-24', '48f3d3bda3d1c50ad1ab99f76e3daa01fc7861cb8a8ffa1d86ed1d9490264ff1'),
    'help/email-notifications-multiple-people.html': ('2026-12-24', '4a167fdb6a9dfc583a76dba739c9f58e6e0d78866f914b7aae82a7cd12b1ddda'),
    'help/email-recipients-by-checkbox-answer.html': ('2026-12-24', '112e51a2ba5907f8636bd24b269775bf0577687a56d591d87c01dade683f5022'),
    'help/different-confirmation-emails-by-answer.html': ('2026-12-24', '1db5ce032264761c02497d15dbb50d96cb84d03a7a53b3586ce48f73b610f732'),
    'help/personalized-confirmation-email.html': ('2026-12-24', '7dd84a5a49f96add6a275702a470215f96ada53d8cebcd4b13e42dc4093fe0b3'),
    'help/email-alert-for-urgent-responses.html': ('2026-12-24', '282e8ced61fc1c397ff89ca2c85656c94a47dbc18ade1cc96eb67cabcea6a499'),
    'help/email-when-optional-question-answered.html': ('2026-12-24', '47e91401b9cd354142007dffb994b58a374248d45954fbed463b23ae899e3734'),
    'help/follow-up-email-when-requested.html': ('2026-12-24', '1643f29b47c5980f0cf00ba3768ad257a285194b5e11940b7fb46154e322a790'),
    'help/email-notifications-not-working.html': ('2026-12-24', '966b2876cbeef9d95b6574f7c55d0559b9fa6028ec3127239ea61d8f365b229c'),
    'help/faq.html': ('2026-12-24', '7336d7ab99dcd48ce863992e95b1471b9cc029c7b556785b9f65f7ff28b3fbf8'),
    'help/free-conditional-email-options.html': (None, 'e9f72a16327fa47446aab48fb7c8904068c0c83a4805249bd113d6818659e24d'),
    'help/choose-google-forms-email-add-on.html': (None, 'c776117cb1adf5e1798852ee1c0e995dc03846bf0f7a074be0da96d4c2048fbb'),
    'help/apps-script-email-by-form-answer.html': (None, 'b56ba680a9204f97e7a6c25677f61314c0e737808f19f06453d5563ebd361681'),
    'help/es/email-notifications-with-responses.html': ('2026-12-24', '8456cffe7b34c60e2ecf4f55ed9cdf455fc4321984547ed54dc5663fde2a844c'),
    'help/pt/email-notifications-with-responses.html': ('2026-12-24', 'f7f3661bc6d25775ef91f5bab4cec47803e52c47c5183a27e8f100daa381aa34'),
    'help/ja/email-notifications-with-responses.html': ('2026-12-24', '6afcbf5655da57158ba17c93a12aad1e127702148da143cd9e59307b4febe132'),
    'help/ko/email-notifications-with-responses.html': ('2026-12-24', 'a1f2696772a9498de0f11f82232c0452c7e79c5a92585e54e985055ad845c200'),
    'help/index.html': (None, 'bf73d5e79f3faf7ced6cd7db3b23b85225d537fdfe9ddae7c811fb705422ab35'),
}
MOVED = json.loads(Path('_meta/pages.json').read_text())['moved']


def main_sha(text):
    return hashlib.sha256(re.search(r'<main.*?</main>', text, re.S)[0].encode()).hexdigest()


def outside(text):
    """The page without <main>, the modified date that REWRITTEN sets and the FAQ data that build.py copies from <main>."""
    text = re.sub(r'<main.*?</main>', '', text, flags=re.S)
    return re.sub(r'"dateModified": "[^"]*"|"mainEntity": \[.*?\}\}\]', '', text)


if __name__ == '__main__':
    for path in REWRITTEN:
        print(path, main_sha(Path(path).read_text()))
