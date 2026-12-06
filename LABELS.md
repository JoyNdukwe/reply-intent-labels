# Buying-intent labels for Q3 2026 email replies

Each of the 840 replies to last quarter's outbound emails gets exactly **one of the team's five labels**, a **do_not_contact** flag (true/false), and a one-sentence reason. The five label names are fixed because the next stage (account ranking) joins on them. Labels are listed from most to least ready to buy.

I read every reply before writing this. The 840 replies fall into 38 distinct reply patterns, and every pattern fits one label.

## The five labels

| Label | What it means | Example replies | What a rep should do |
|---|---|---|---|
| `ready_to_buy` | The sender asks for something only a buyer needs: a quote, an order form, a contract, seat pricing for a team, a volume discount, or the steps to upgrade the whole team. | "Please send an order form for Business, roughly 40 seats. We'd like to start next month." "Our finance lead needs a quote for 60 seats before month end." "Is there a volume discount above 100 seats? We're comparing your quote to Confluence's." "We have 80 people in the workspace already. What's the process to upgrade everyone and get SSO?" | Call today. |
| `evaluating` | The sender is actively assessing Notion for a team: security, SSO, permissions, data residency, integrations, migration, or comparing against a competitor. No purchase request yet. | "Does Business include SAML SSO and audit logs, or is that Enterprise only?" "How does Notion compare to Confluence for engineering docs? We're looking at both." "Can Notion sync with Jira and Slack? That would decide it for us." "We're trialling a few tools for our 41-person team." | Answer fast and offer a demo. |
| `wrong_contact` | The sender is not the decision maker and points to, or forwards to, someone else (IT lead, head of engineering, procurement, ops or office manager). | "Forwarding to our head of engineering, who owns tooling decisions." "Wrong person, sorry. Procurement decides on anything with more than 131 users." "I'm an intern here, so I can't make this call. Try our office manager." "I just use it for my own notes. You'd want to talk to our ops manager." | Reach the right person, mentioning the referral. |
| `not_now` | No rejection, but timing blocks it: budget freeze, reorg, planning cycle, "not this quarter", happy on the free plan for now. **Automatic out-of-office replies also go here**: no answer yet, so try again later. | "Interesting, but budgets are frozen until next year. Check back in Q1?" "Good timing in theory, but we're mid-reorg." "Love the product, happy on free for the moment." "I'm out of the office with limited email access." "This mailbox is not monitored." | Nurture; follow up later. |
| `not_interested` | A clear no: they chose a competitor, will not pay, or asked to be removed. **Individual or student pricing questions also go here**, because they are not a team purchase (Stage 1: school and personal workspaces converted 0 of 534). | "Not interested, thanks." "We just signed with Confluence for the whole company." "We're consolidating on Microsoft Loop." "Unsubscribe." "Please remove me from this list." "Is there a student discount?" "How much is the Education plan per student? I'm asking for our study group." | No rep time. |

## do_not_contact flag

`do_not_contact = true` when the sender asks to be removed, unsubscribed, or to stop being emailed ("Unsubscribe.", "Please remove me from this list.", "We don't plan to pay for a docs tool. Please stop emailing."). These replies are always labeled `not_interested`. Reps must never call or email them. Every other reply is `false`.

## Tie-break rules

1. Any request to stop emailing or be removed: label `not_interested` and `do_not_contact = true`, whatever else the reply says.
2. A request for price, quote, contract, order form or upgrade steps for a team is `ready_to_buy`, even if it also asks a product question.
3. A redirect to another person is `wrong_contact`, even if the sender mentions their own light use.
4. "Happy on free" or "free plan works for now" is `not_now`, not `not_interested`, because it is not a rejection.
5. Out-of-office and unmonitored-mailbox auto-replies are `not_now`.
6. Pricing questions about an individual, a student, a class, a study group or a club are `not_interested`.
