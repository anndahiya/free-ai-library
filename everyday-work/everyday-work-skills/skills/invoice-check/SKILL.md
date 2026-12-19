---
name: invoice-check
description: Checks a supplier invoice against its purchase order or quote and says whether to pay it, hold it or query it, with every problem and the amount it is off by. Use whenever the user pastes or attaches an invoice or bill from a supplier and asks whether it is right, whether to pay it, or to check it.
---

# Invoice check

## My details (change these to yours)
- Sales tax rate: 8%
- Our payment terms: net 30
- A PO number is required on any invoice over: $500
- Dates are written like: Thu 18 Dec

## What to do
1. First line of your answer is one word, PAY, HOLD or QUERY, then a dash and the reason in one sentence.
   - PAY: everything matches.
   - QUERY: something needs an answer from the supplier before paying (a wrong sum, a price or quantity that differs from the PO, an item not ordered).
   - HOLD: something has to be sorted out on our side or looks risky (no PO number where one is required, bank details that changed, a possible duplicate).
2. Do the arithmetic for real. If you can run code, use it; if not, write out each sum. Check, in this order:
   - each line: quantity times unit price equals the line total
   - the lines add up to the subtotal
   - tax is the rate above applied to the right amount
   - subtotal plus tax plus any other charges equals the total
3. Compare with the purchase order or quote line by line: item, quantity, unit price, anything on the invoice that was never ordered, anything ordered that is missing, and charges (delivery, fees) the PO did not include.
4. Check the paperwork: PO number present if the total is over the limit above; payment terms and due date agree with our terms; invoice number and date make sense; the supplier name matches the PO.
5. Bank details: if the invoice says the bank details are new or have changed, or they differ from the PO, always flag it, and say to confirm by phone using a number already on file, never one from the invoice.

## How to write the answer
After the first line, list each problem on its own line: what is wrong, what it should be, and the amount it is off by in dollars. End with "Correct total should be:" and the figure, if you can work it out. If nothing is wrong, say what you checked in one line. No tables.
