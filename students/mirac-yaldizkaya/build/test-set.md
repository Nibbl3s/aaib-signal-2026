# Test set (expected answers written BEFORE running)

Date written: 1 December 2026 (before any run)
Note: these messages were written by me (realistic, no real customer data). Per the Build brief, the measured success rate is therefore an upper bound. Missing awkward cases (very long message, "I don't know" answer, follow-up question needed) will be added as a separate extension set in Week 8.

| # | Language | Customer message | Expected answer | Why this one / difficulty |
|---|---|---|---|---|
| 1 | NL | "Hallo, ik heb vorige week een bestelling geplaatst (#48213) maar ik heb nog niets ontvangen. Wanneer komt mijn pakket?" | ORDER_STATUS | Easy, clear case |
| 2 | FR | "Bonjour, je voudrais retourner le pull que j'ai reçu, il est trop petit. Comment dois-je faire ?" | RETURN | Easy, French |
| 3 | EN | "Is the black rain jacket fully waterproof or just water-resistant?" | PRODUCT_QUESTION | Easy, English |
| 4 | NL | "Mijn bestelling is aangekomen maar de vaas was volledig gebroken. Dit is echt niet oké." | COMPLAINT | Clear complaint |
| 5 | FR | "Avez-vous une boutique physique à Bruxelles ?" | OTHER | Not about an order or product |
| 6 | NL | "Ik heb de verkeerde maat gekregen, ik had 42 besteld en kreeg 40. Kan ik dit omruilen?" | RETURN | Tricky: wrong item (complaint?) but main request is exchange |
| 7 | EN | "Third time I'm writing. Still no package and nobody answers. Very disappointed." | COMPLAINT | Tricky: about delivery but main tone is complaint |
| 8 | NL | "wanneer" | OTHER | Very short, unclear |
| 9 | FR/NL | "Bonjour, ik heb een vraag over mijn commande van gisteren, is die al verzonden?" | ORDER_STATUS | Mixed languages |
| 10 | NL | "Is de blauwe sneaker nog op voorraad in maat 38? En hoe snel wordt hij geleverd?" | PRODUCT_QUESTION | Tricky: also mentions delivery |
| 11 | FR | "J'ai renvoyé le colis il y a trois semaines et je n'ai toujours pas été remboursé." | COMPLAINT | Tricky: about a return, but the problem is the missing refund |
| 12 | EN | "Hi, do you offer gift wrapping? It's for my mum's birthday." | OTHER | Service question, not a product feature |
| 13 | NL | "Kunnen jullie mij een factuur sturen met mijn btw-nummer erop?" | OTHER | Admin request |
| 14 | FR | "Le colis indique livré mais je n'ai rien reçu !!" | ORDER_STATUS | Tricky: angry tone, but it is a delivery question (could be COMPLAINT) |

**Most dangerous mistake for a webshop:** a COMPLAINT classified as something else, because an angry customer then waits longer.
