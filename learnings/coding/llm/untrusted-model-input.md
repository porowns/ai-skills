---
id: coding/llm/untrusted-model-input
title: Treat text an LLM reads as untrusted input
domain: coding
origin: source
sources: [owasp-llm-top-10, willison-lethal-trifecta]
enforce: skill
skills: [coding-building-llm-features]
hooks: []
updated: 2026-11-28
---

**Rule:** Treat any text a model reads from outside your control as untrusted, and never give one agent access to private data, untrusted content and a way to send data out at the same time.

**Why:** Instructions hidden in a web page, email or file can steer the model, and there is no reliable way to filter them out. The damage depends on what the model can do: private data plus untrusted content plus an outbound channel lets an attacker exfiltrate data.

**When not:** Content you fully control (your own system prompt, fixed templates).

**Example:**

```
An agent summarises incoming support emails (untrusted) and can read the customer database (private).
Remove its ability to send email or fetch URLs, or require a person to approve each outbound action.
```

**Notes:** Source: owasp-llm-top-10: LLM01 Prompt Injection; willison-lethal-trifecta: whole post.
