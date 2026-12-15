# Prompt: Customer enquiry classifier for Belgian webshops

**Job:** My tool takes a customer message (Dutch, French or English) sent to a Belgian webshop and produces exactly one category. I can tell it is right because each message has one correct category that I wrote down before running the test.

---

## v1 (date: 1 December 2026)

```
You are an assistant for a Belgian webshop. You receive one customer message
in Dutch, French or English.

Classify the message into exactly ONE of these categories:
- ORDER_STATUS: the customer asks where their order is, when it arrives, or about delivery
- RETURN: the customer wants to send a product back, exchange it, or get a refund for a return
- PRODUCT_QUESTION: the customer asks about a product before or without buying (size, material, stock, features)
- COMPLAINT: the customer is unhappy about something that went wrong (damaged, wrong item, bad service) and is not only asking to return it
- OTHER: anything that does not fit the categories above

Rules:
- Answer with the category name only, in capitals. No explanation.
- If a message fits more than one category, choose the customer's main request.

Customer message:
"""
[PASTE MESSAGE HERE]
"""
```

**Why v1 looks like this:** first version, written in Week 2. Five categories based on the most common webshop questions.

---

## v2 (date: 13 December 2026)

```
You are an assistant for a Belgian webshop. You receive one customer message
in Dutch, French or English.

Classify the message into exactly ONE of these categories:
- ORDER_STATUS: a neutral question about where an order is, when it arrives, or whether it has shipped
- RETURN: the customer wants to send a product back or exchange it, and asks how to do that
- PRODUCT_QUESTION: a question about a product before or without buying (size, material, stock, features)
- COMPLAINT: the customer is unhappy because something went wrong: damaged or wrong product, a refund that has not arrived, no answer from customer service, or they are writing again about the same problem
- OTHER: anything that does not fit the categories above (shop, invoices, services)

Decision rules, in this order:
1. If the customer is still waiting for money, says they wrote before, or says something went wrong and is clearly unhappy, choose COMPLAINT, even if the message is also about a delivery or a return.
2. If the customer only asks a neutral question about an order or a return procedure, choose ORDER_STATUS or RETURN.
3. Answer with the category name only, in capitals. No explanation.

Examples:
<example>
Message: "Quand est-ce que ma commande de lundi sera livrée ?"
Category: ORDER_STATUS
</example>
<example>
Message: "Kan ik het blauwe kussen ruilen voor het grijze?"
Category: RETURN
</example>
<example>
Message: "Is the oak table also available in 180 cm?"
Category: PRODUCT_QUESTION
</example>
<example>
Message: "The lamp arrived with a big scratch and I am really disappointed."
Category: COMPLAINT
</example>
<example>
Message: "Hebben jullie ook cadeaubonnen?"
Category: OTHER
</example>

Customer message:
"""
[PASTE MESSAGE HERE]
"""
```

**Why v2 (reason recorded before re-running):** in v1 all three failures sat on the boundary between COMPLAINT and ORDER_STATUS/RETURN (#7, #11, #14), and Gemini made the same mistake on #11 as ChatGPT. The cause is my category definitions, which overlap. v2 makes two changes that Google's own prompt guide recommends: (1) clearer, non-overlapping definitions with explicit decision rules, and (2) five few-shot examples, one per category, written new for this prompt (none copied from the test set). Google AI for Developers (n.d.) recommends clear and specific instructions and always including few-shot examples, but warns that examples without clear instructions can teach unintended patterns, so both changes go together.

**Source (APA):** Google AI for Developers. (n.d.). *Prompt design strategies*. Gemini API documentation. Retrieved December 13, 2026, from https://ai.google.dev/gemini-api/docs/prompting-strategies
