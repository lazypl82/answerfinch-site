"""Approved copy changes of 2026-12-05: delivery-copy corrections (current Free and Pro recipient facts) and the
founder-approved search answer paragraphs (portfolio/research/2026-12-05-search-index-exclusions-and-copy-draft.md).
Source: business/answerfinch/marketing/2026-12-05-delivery-copy-corrections.md. The pinned-baseline guards
allow exactly these replacements and nothing else."""
DATE = "2026-12-05"
CORRECTIONS = [
    ('help/faq.html', 'To route answers to different people, make one rule for each route.',
     'On Pro, use answer-based recipient mapping to send different answers to different To addresses within one rule.'),
    ('help/faq.html', "No. You can choose one recipient per rule. You can't add CC, BCC, attachments or SMS.",
     "On Free, each rule sends to one address, and you can run one rule at a time across your Google account. On Pro, each rule can send one email to up to 10 recipients in total across To, CC and BCC. Attachments and SMS aren't supported."),
    ('help/email-notifications-multiple-people.html', "To notify people who don't edit the form, use one Google Group address with Answerfinch Free or run a rule for each address with Pro.",
     "To notify people who don't edit the form, use one Google Group address on Free or send one email to up to 10 recipients across To, CC and BCC on Pro."),
    ('help/email-notifications-multiple-people.html', "If you want to enter each address yourself, use Pro to run several rules together. Keep the same condition and message in each rule and enter one address per rule. When a response matches more than one active rule, expect one send attempt per matching rule. You can't enter several addresses on a rule or add CC or BCC.",
     'The steps above use one Google Group address on Free. On Pro, set up one rule for the same email. Under Pro delivery options, add extra To, CC or BCC addresses. The primary To address counts toward the limit of 10 recipients in total.'),
    ('help/email-notifications-multiple-people.html', 'Send the same Google Forms response notification to multiple people. See when to use personal alerts, a Google Group address or one rule per address.',
     'Send the same Google Forms response notification to multiple people. Use a Google Group address on Free or send one email to up to 10 people with To, CC and BCC on Pro.'),
    ('_meta/pages.json', 'Send the same Google Forms response notification to multiple people. See when to use personal alerts, a Google Group address or one rule per address.',
     'Send the same Google Forms response notification to multiple people. Use a Google Group address on Free or send one email to up to 10 people with To, CC and BCC on Pro.'),
    ('help/email-recipients-by-checkbox-answer.html', 'When respondents can select several answers, use a separate rule for each address you want to email. If several options should go to one address, group them in one rule. On Free you can run one rule at a time across your Google account. To run several routes at once, use Pro.',
     'On Pro, one rule can route a checkbox response to its matching To addresses, within the limit of 10 recipients in total across To, CC and BCC. The example below uses separate rules for teams that need different messages. On Free, each rule sends to one address, and you can run only one rule at a time across your Google account.'),
    ('help/email-recipients-by-checkbox-answer.html', 'On a checkbox question, <b>Is one of</b> matches when the respondent selected at least one of the options you ticked. Tick one option for its own route, or several when they should go to the same address. Picking Microphone and Projector in a single response matches the AV rule once.',
     'In this separate-rule example, <b>Is one of</b> matches when the respondent selected at least one option you ticked. Picking both Microphone and Projector matches the AV rule once. If you use answer-based recipient mapping in one Pro rule instead, all matching rows contribute their To addresses, and each To address appears only once.'),
    ('help/email-recipients-by-checkbox-answer.html', 'If a response should go to only one team, make the question multiple choice instead. If you need one email with several recipients, CC or BCC, pick an add-on that supports those fields. An Answerfinch rule has one recipient address.',
     "If respondents should pick just one option, use a multiple-choice question. In one Pro rule, answer-based recipient mapping replaces all To addresses, including extra To addresses. CC and BCC stay in place. You can choose default To addresses for responses that don't match any row. If no row matches and you haven't set any default To addresses, no email is sent, even if you added CC or BCC. The total limit is 10 recipients across To, CC and BCC."),
    ('ja/index.html', 'ルールごとに、ご自身、チームのメールアドレス、回答者本人から宛先を1つ選べます。',
     '無料プランでは、1件のルールでご自身、チームのアドレス、回答者本人のいずれか1つに送信できます。Pro では、To・CC・BCC を合わせて最大10件の宛先に送信できます。'),
    ('ja/index.html', '指定したアドレス、または回答者',
     '無料：1件の宛先。Pro：To・CC・BCC を合わせて最大10件'),
    ('ja/index.html', '宛先ごとに1件のルール',
     'Pro：1件のルールで回答ごとに To の宛先を指定'),
    ('es/index.html', 'Una dirección que elijas o quien respondió',
     'Plan gratuito: un destinatario. Pro: hasta 10 en total entre Para, CC y CCO'),
    ('es/index.html', 'Una regla por destinatario',
     'Pro: una sola regla para elegir las direcciones de Para según la respuesta'),
    ('pt/index.html', 'Um endereço que você escolher ou quem respondeu',
     'Plano gratuito: um destinatário. Pro: até 10 no total entre Para, Cc e Cco'),
    ('pt/index.html', 'Uma regra para cada destinatário',
     'Pro: uma só regra para escolher os endereços do campo Para conforme a resposta'),
    ('ko/index.html', '내가 지정한 주소 또는 응답자',
     '무료: 받는 주소 1개. Pro: 받는 사람·참조·숨은 참조를 합쳐 최대 10명'),
    ('ko/index.html', '받는 사람마다 규칙 1개',
     'Pro: 규칙 하나에서 답변에 따라 받는 주소 지정'),
    ('index.html', 'An address you choose, or the respondent',
     'Free: one recipient. Pro: up to 10 across To, CC and BCC'),
    ('index.html', 'One rule for each recipient',
     'Pro: choose To addresses by answer within one rule'),
    ('help/choose-google-forms-email-add-on.html', "One address per rule: a fixed address or the respondent's. No CC or BCC",
     "Free: one address per rule, either fixed or the respondent's. Pro: up to 10 recipients in total across To, CC and BCC, with the option to set To addresses by answer."),
    ('help/choose-google-forms-email-add-on.html', 'If one email should reach several people, or you need CC and BCC, pick an add-on that lists them. You can send each Answerfinch rule to one address.',
     'If one email should reach several people, Answerfinch Pro supports up to 10 recipients in total across To, CC and BCC in one rule. Free sends to one address per rule.'),
    ('help/conditional-email-recipes.html', "Each rule has one condition and one recipient address, with no CC or BCC. Google's daily sending limits apply. These recipes don't come with ready-made Answerfinch rules, so you create the rule in your own form.",
     "Each example uses one condition and one recipient address. On Free, you can run one rule at a time across your Google account. On Pro, one rule can send to up to 10 recipients in total across To, CC and BCC. Google's daily sending limits apply. These recipes don't come with ready-made Answerfinch rules, so you create the rule in your own form."),
    ('help/free-conditional-email-options.html', 'With Answerfinch, choose one question and one recipient for each rule. Choose a different setup if you need a condition that depends on two different questions or one email with CC or BCC.',
     'On Free, choose one question for the send condition and one recipient for each rule. On Pro, one rule can send to up to 10 recipients in total across To, CC and BCC. If the send condition itself needs to check two different questions, choose a different setup.'),
    ('help/apps-script-email-by-form-answer.html', "You choose a fixed address or the respondent's address from the form.",
     "For a single recipient, choose a fixed address or the respondent's address. On Pro, you can also add To, CC and BCC recipients or set To addresses by answer."),
    ('help/index.html', 'Send to a Google Group or make a rule for each address.',
     'Use one Google Group address on Free or add To, CC and BCC recipients to one rule on Pro.'),
    ('llms.txt', 'Send to a Google Group or make a rule for each address.',
     'Use one Google Group address on Free or send to up to 10 recipients in total across To, CC and BCC in one Pro rule.'),
    ('llms.txt', 'Group checkbox choices that should go to the same team.',
     'On Pro, combine matching To addresses in one rule, within the 10-recipient limit across To, CC and BCC.'),
    ('help/email-recipients-by-checkbox-answer.html', 'Send Google Forms checkbox answers to different people. See how to group choices for one inbox and test two routes from one response.',
     'Route Google Forms checkbox answers with one Pro rule. Combine matching To addresses within the limit of 10 recipients across To, CC and BCC.'),
    ('_meta/pages.json', 'Send Google Forms checkbox answers to different people. See how to group choices for one inbox and test two routes from one response.',
     'Route Google Forms checkbox answers with one Pro rule. Combine matching To addresses within the limit of 10 recipients across To, CC and BCC.'),
    ('help/conditional-email-notifications.html', '<p class="soft">Last updated: November 30, 2026</p>\n',
     '<p class="soft">Last updated: December 5, 2026</p>\n<p>Google Forms can notify form editors about new responses. Use Answerfinch when you want an email only if an answer matches your rule, or when you want to send it to the respondent or another inbox. Preview the message first, then turn on alerts and send yourself a test.</p>\n'),
    ('help/email-notifications-multiple-people.html', '  <p class="soft">By Lazy Labs. <time datetime="2026-11-30">November 30, 2026</time>. Steps checked against Answerfinch v10.</p>\n',
     '  <p class="soft">By Lazy Labs. <time datetime="2026-11-30">November 30, 2026</time>. Steps checked against Answerfinch v10.</p>\n  <p>Free sends to one address per rule and can run one rule at a time across your Google account. In Pro, the 10-recipient limit counts To, CC and BCC together. Answer-based routing replaces the To list and keeps CC and BCC. When no route matches, set a default To address if you still want the email sent.</p>\n'),
    ('ja/index.html', '申し込みがあるたびに、回答内容と一緒に確認できます。',
     '回答内容をメールで受け取る方法。メールに含める回答を選び、通知を有効にしてから自分にテスト送信できます。'),
    ('ko/index.html', '신청이 들어올 때마다 응답 내용과 함께 확인해요.',
     '구글 폼 응답 내용을 메일로 받는 방법이에요. 메일에 넣을 답변을 고르고, 알림을 켠 다음 내게 테스트 메일을 보내 확인할 수 있어요.'),
]


# Later approved corrections, each with its own date: (YYYY-MM-DD, path, old, new). Applied after CORRECTIONS,
# in order. Source documents are named in the comment above each group.
DATED = [
    # 2026-12-06 visible date for the EN conditional guide after the AF-AUD-03 step change (Shaula, #41)
    ('2026-12-06', 'help/conditional-email-notifications.html', '<p class="soft">Last updated: December 5, 2026</p>', '<p class="soft">Last updated: December 6, 2026</p>'),
    # 2026-12-06 AF-AUD-03 save and test steps (business/answerfinch/marketing/2026-12-06-aud03-save-step-corrections.md v3, Acrux PASS)
    ('2026-12-06', 'help/email-notifications-with-responses.html', 'choose <b>Send to my email</b> if you see it when setting up your first rule.', 'choose <b>Save a rule for my email</b> if you see it when setting up your first rule.'),
    ('2026-12-06', 'help/email-notifications-with-responses.html', 'In <b>Rules</b>, choose <b>Send to my email</b> if you see it.', 'In <b>Rules</b>, choose <b>Save a rule for my email</b> if you see it.'),
    ('2026-12-06', 'help/email-notifications-with-responses.html', 'Use Send to my email for your first rule or choose which answers to include.', 'Use Save a rule for my email for your first rule or choose which answers to include.'),
    ('2026-12-06', '_meta/pages.json', 'Use Send to my email for your first rule or choose which answers to include.', 'Use Save a rule for my email for your first rule or choose which answers to include.'),
    ('2026-12-06', 'help/conditional-email-notifications.html', 'choose <b>Send to my email</b> if you see it. After saving, choose <b>Preview and test</b> and check the email before you choose <b>Turn on alerts and send test</b>.', 'choose <b>Save a rule for my email</b> if you see it. It saves the rule without turning on alerts. Then choose <b>Preview and test</b> if you see it, and check the email before you choose <b>Turn on alerts and send test</b>.'),
    ('2026-12-06', 'help/ja/email-notifications-with-responses.html', '<b>自分にメールを送る</b>', '<b>自分宛てのルールを保存</b>'),
    ('2026-12-06', 'help/es/email-notifications-with-responses.html', '<b>Enviar a mi correo</b>', '<b>Guardar regla para mi correo</b>'),
    ('2026-12-06', 'help/pt/email-notifications-with-responses.html', '<b>Enviar para meu e-mail</b>', '<b>Salvar regra para meu e-mail</b>'),
    ('2026-12-06', 'help/ko/email-notifications-with-responses.html', '<b>내 메일로 받기</b>', '<b>내 메일로 받을 규칙 저장</b>'),
    ('2026-12-06', 'help/conditional-email-notifications.html', "When it looks right, choose Save, check the summary, and choose Save rule. Saving a rule doesn't turn on alerts for the form. That's the next step.", 'When it looks right, choose Save and review the summary. If you see Save and start, choose it to turn on alerts for new matching responses, or choose Save only to save without turning alerts on. Otherwise, choose Save rule. None of these options sends a test email.'),
    ('2026-12-06', 'help/email-notifications-multiple-people.html', 'Choose <b>Save</b>, then <b>Save rule</b>.', 'Choose <b>Save</b> and review the summary. If you see <b>Save and start</b>, choose it to turn on alerts for new matching responses, or choose <b>Save only</b> to save without turning alerts on. Otherwise, choose <b>Save rule</b>. None of these options sends a test email.'),
    ('2026-12-06', 'help/email-alert-for-urgent-responses.html', 'Choose <b>Save</b>, then <b>Save rule</b>.', 'Choose <b>Save</b> and review the summary. If you see <b>Save and start</b>, choose it to turn on alerts for new matching responses, or choose <b>Save only</b> to save without turning alerts on. Otherwise, choose <b>Save rule</b>. None of these options sends a test email.'),
    ('2026-12-06', 'help/different-confirmation-emails-by-answer.html', 'Choose <b>Save</b>, then <b>Save rule</b>.', 'Choose <b>Save</b> and review the summary. If you see <b>Save and start</b>, choose it to turn on alerts for new matching responses, or choose <b>Save only</b> to save without turning alerts on. Otherwise, choose <b>Save rule</b>. None of these options sends a test email.'),
    ('2026-12-06', 'help/email-recipients-by-checkbox-answer.html', 'Choose <b>Save</b>, then <b>Save rule</b>.', 'Choose <b>Save</b> and review the summary. If you see <b>Save and start</b>, choose it to turn on alerts for new matching responses, or choose <b>Save only</b> to save without turning alerts on. Otherwise, choose <b>Save rule</b>. None of these options sends a test email.'),
    ('2026-12-06', 'help/email-notifications-with-responses.html', 'Use <b>Refresh</b> to load it again. Choose <b>Save</b>, then <b>Save rule</b>.', 'Use <b>Refresh</b> to load it again. Choose <b>Save</b> and review the summary. If you see <b>Save and start</b>, choose it to turn on alerts for new matching responses, or choose <b>Save only</b> to save without turning alerts on. Otherwise, choose <b>Save rule</b>. None of these options sends a test email.'),
    ('2026-12-06', 'help/email-when-optional-question-answered.html', 'then choose <b>Save</b> and <b>Save rule</b>.', 'then choose <b>Save</b> and review the summary. If you see <b>Save and start</b>, choose it to turn on alerts for new matching responses, or choose <b>Save only</b> to save without turning alerts on. Otherwise, choose <b>Save rule</b>. None of these options sends a test email.'),
    ('2026-12-06', 'help/follow-up-email-when-requested.html', 'then choose <b>Save</b> and <b>Save rule</b>.', 'then choose <b>Save</b> and review the summary. If you see <b>Save and start</b>, choose it to turn on alerts for new matching responses, or choose <b>Save only</b> to save without turning alerts on. Otherwise, choose <b>Save rule</b>. None of these options sends a test email.'),
    ('2026-12-06', 'help/email-alert-for-urgent-responses.html', "<p>Saving a rule doesn't turn on alerts for the form. If you see <b>Preview and test</b> in <b>Rule actions</b> (⋮), choose it, check the email and choose <b>Turn on alerts and send test</b>. Otherwise, turn on the switch beside the rule. On Free, if Answerfinch asks to run this rule instead of another one, choose <b>Switch rule</b>. Then open <b>Rule actions</b> (⋮), choose <b>Send me a test</b> and choose <b>Send test to myself</b>. A test always goes to you, not to the rule's recipient.</p>", "<p>If this rule isn’t running and you see <b>Preview and test</b> in <b>Rule actions</b> (⋮), review the email and choose <b>Turn on alerts and send test</b>. For all other cases, turn the rule on only if it isn’t already running, and confirm <b>Switch rule</b> if prompted. Then open <b>Rule actions</b> (⋮), choose <b>Send me a test</b>, review the email and confirm <b>Send test to myself</b>. A test always goes to you, not to the rule's recipient.</p>"),
    ('2026-12-06', 'help/email-when-optional-question-answered.html', "<p>Saving a rule doesn't turn on alerts for the form. If you see <b>Preview and test</b> in <b>Rule actions</b> (⋮), choose it, check the email and choose <b>Turn on alerts and send test</b>. Otherwise, turn on the switch beside the rule. On Free, if Answerfinch asks to run this rule instead of another one, choose <b>Switch rule</b>. Then open <b>Rule actions</b> (⋮), choose <b>Send me a test</b> and choose <b>Send test to myself</b>. A test always goes to you, not to the rule's recipient.</p>", "<p>If this rule isn’t running and you see <b>Preview and test</b> in <b>Rule actions</b> (⋮), review the email and choose <b>Turn on alerts and send test</b>. For all other cases, turn the rule on only if it isn’t already running, and confirm <b>Switch rule</b> if prompted. Then open <b>Rule actions</b> (⋮), choose <b>Send me a test</b>, review the email and confirm <b>Send test to myself</b>. A test always goes to you, not to the rule's recipient.</p>"),
    ('2026-12-06', 'help/follow-up-email-when-requested.html', "<p>Saving a rule doesn't turn on alerts for the form. If you see <b>Preview and test</b> in <b>Rule actions</b> (⋮), choose it, check the email and choose <b>Turn on alerts and send test</b>. Otherwise, turn on the switch beside the rule. On Free, if Answerfinch asks to run this rule instead of another one, choose <b>Switch rule</b>. Then open <b>Rule actions</b> (⋮), choose <b>Send me a test</b> and choose <b>Send test to myself</b>. A test always goes to you, not to the rule's recipient.</p>", "<p>If this rule isn’t running and you see <b>Preview and test</b> in <b>Rule actions</b> (⋮), review the email and choose <b>Turn on alerts and send test</b>. For all other cases, turn the rule on only if it isn’t already running, and confirm <b>Switch rule</b> if prompted. Then open <b>Rule actions</b> (⋮), choose <b>Send me a test</b>, review the email and confirm <b>Send test to myself</b>. A test always goes to you, not to the rule's recipient.</p>"),
    ('2026-12-06', 'help/conditional-email-notifications.html', "<p>If you see Preview and test on the rule, choose it to check the test email. Confirm with Turn on alerts and send test.</p>\n<p>If you don't see it, turn on the switch beside the rule. On Free, if Answerfinch asks to run this rule instead, choose <b>Switch rule</b>. This becomes the one rule that runs, and the rule that was running turns off, on this form or another one.</p>\n<p>If you turned alerts on with the switch, choose Send me a test on the rule. Answerfinch shows the email it will send, built from the latest matching response. If it asks you to Select a response, pick one first. The test goes only to you. Choose Send test to myself, or Cancel to close without sending.</p>", '<p>If this rule isn’t running and you see Preview and test on the rule, review the test email and choose Turn on alerts and send test.</p>\n<p>For all other cases, turn the rule on only if it isn’t already running. On Free, if Answerfinch asks to run this rule instead, choose <b>Switch rule</b>. This becomes the one rule that runs, and the rule that was running turns off, on this form or another one.</p>\n<p>Then choose Send me a test on the rule. Answerfinch shows the email it will send, built from the latest matching response. If it asks you to Select a response, pick one first. The test goes only to you. Choose Send test to myself, or Cancel to close without sending.</p>'),
    ('2026-12-06', 'help/personalized-confirmation-email.html', "<p>If you see Preview and test on the rule, choose it to check the test email. Confirm with Turn on alerts and send test.</p>\n<p>If you don't see it, turn on the switch beside the rule. On Free, if Answerfinch asks to run this rule instead, choose <b>Switch rule</b>. This becomes the one rule that runs, and the rule that was running turns off, on this form or another one.</p>\n<p>If you turned alerts on with the switch, choose Send me a test on the rule. Answerfinch shows the email built from the latest matching response, and you can pick another response from the list. If it asks you to Select a response, pick one first. The test goes only to you, even though the real rule emails the respondent. Choose Send test to myself, or Cancel.</p>", '<p>If this rule isn’t running and you see Preview and test on the rule, review the test email and choose Turn on alerts and send test.</p>\n<p>For all other cases, turn the rule on only if it isn’t already running. On Free, if Answerfinch asks to run this rule instead, choose <b>Switch rule</b>. This becomes the one rule that runs, and the rule that was running turns off, on this form or another one.</p>\n<p>Then choose Send me a test on the rule. Answerfinch shows the email built from the latest matching response, and you can pick another response from the list. If it asks you to Select a response, pick one first. The test goes only to you, even though the real rule emails the respondent. Choose Send test to myself, or Cancel.</p>'),
    ('2026-12-06', 'help/email-notifications-with-responses.html', '    <p>If you see <b>Preview and test</b> in the <b>Rule actions</b> menu (⋮), select it. Check the message and choose <b>Turn on alerts and send test</b>.</p>\n    <p>Otherwise, turn on the switch beside the rule. If you see a prompt naming the rule you want to run, choose <b>Switch rule</b>. The previous Free rule stops running. In <b>Rule actions</b> (⋮), choose <b>Send me a test</b>. Check the answers and choose <b>Send test to myself</b>.</p>', '    <p>If this rule isn’t running and you see <b>Preview and test</b> in the <b>Rule actions</b> menu (⋮), select it. Check the message and choose <b>Turn on alerts and send test</b>.</p>\n    <p>For all other cases, turn the rule on only if it isn’t already running. If you see a prompt naming the rule you want to run, choose <b>Switch rule</b>. The previous Free rule stops running. Then, in <b>Rule actions</b> (⋮), choose <b>Send me a test</b>. Check the answers and choose <b>Send test to myself</b>.</p>'),
]


def corrected(path, text):
    for name, old, new in CORRECTIONS:
        if name == path:
            text = text.replace(old, new)
    for _, name, old, new in DATED:
        if name == path:
            text = text.replace(old, new)
    return text


def corrected_pages():
    """Each corrected page with the date of its latest approved correction (its sitemap lastmod)."""
    pages = {p: DATE for p, _, _ in CORRECTIONS}
    for day, p, _, _ in DATED:
        pages[p] = max(pages.get(p, day), day)
    return pages
