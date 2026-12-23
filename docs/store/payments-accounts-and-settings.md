---
title: Payments, accounts and store settings
description: Connect a payment gateway for WhatsApp checkout, read Store Payments and Accounts, sort out what Needs attention, and set checkout rules, refund limits, GST invoices and store messages in Store Settings.
---

# Payments, accounts and store settings

See the money from your WhatsApp orders, fix what does not add up, and set the rules every bill uses. At the end, your gateway is connected, checkout rules and refund limits are set, and your accounts match your gateway.

## Before you start

- Your store is set up. See [Set up your WhatsApp Store](set-up-whatsapp-store.md).
- Your payment gateway (Razorpay, PayU or Zaakpay) and delivery partner are connected in **Integrations** → **Payment partners** and **Delivery partners**.

## Steps

### Read Payments

1. Open **Store** in the left rail (under **More** if it is not pinned), then select **Payments**. It shows bills customers pay inside WhatsApp, and the gateway they pay through.
2. The top shows **Bills paid**, **Collected** and refunds for the last days.
3. Under **Checkout in WhatsApp**, see the flow: after the address, customers choose **Pay now** or **Cash on delivery**.
4. To connect a gateway, click **Connect a payment gateway**, then **Connect gateway**. Finish connecting in the new tab, then click **Refresh**.
5. Under **Create orders in**, pick the store each paid or cash-on-delivery order is created in.

A bill is marked paid only after Ohanvi checks the payment with Meta. A failed try keeps the bill open.

### Read Accounts

1. Open **Store**, then select **Accounts**. Orders paid in WhatsApp or placed for cash on delivery show here with their payments and refunds.
2. Read **Total sales**, **Money received**, **Paid online**, **Cash collected on delivery**, **Refunds sent** and **Cash to collect now**.
3. Under cash, see what is still with your courier or delivery team: **Cash couriers paid in**.
4. See **Credit notes** for refunds.
5. Pick dates (a year or less at a time), then click **Download these entries as a CSV file**.

An entry is never changed or deleted: a refund or a cancelled order is a new entry. Orders made in Shopify or WooCommerce keep their money in that store.

### Sort out what needs attention

1. Open **Store**, then select **Needs attention**. It lists orders where a payment, refund or parcel does not add up, checked with your gateway every night.
2. Click a row, then **Open order** to check it.
3. Fix it: for example click **Add refund** for a refund made in the gateway's dashboard.
4. Click **Mark as sorted out** and type **What was done**, for example `Refunded ₹700 from the Razorpay dashboard`.

What you mark as sorted out is kept, with who did it and why. Click **Put back on the list** to undo. When nothing is wrong, it shows **Everything adds up**.

### Change store settings

Open **Store**, then select **Settings**. It shows your store's setup, the messages Ohanvi sends customers for you, and your checkout rules.

- **Store setup** — open the setup steps again. See [Set up your WhatsApp Store](set-up-whatsapp-store.md).
- **Connections** — your **Online store**, **Payment partners** and **Delivery partner**, connected in **Integrations**. Click **Manage in Integrations**.
- **Delivery and COD rules** — **Delivery charge**, **Free delivery above**, **Cash on delivery** and its fee, and the PIN codes you deliver to. A customer outside them is asked for another address in the WhatsApp address form. Click **Set rules**, then save.
- **Bills are paid by** — WhatsApp's own payment, or a Razorpay or PayU payment link when WhatsApp can't take it.
- **Refund limit** — **A manager refunds alone up to (₹)**. Above it, an admin approves the refund first. 0 means every refund needs an admin.
- **GST invoices** — add the seller's legal name (as on your GST certificate or PAN), the GSTIN, state, **Business address** and invoice number start. Every WhatsApp order then gets a GST invoice.
- **Messages Ohanvi sends for you** — every store message, when it goes, and whether its flow is on. All go inside the customer's 24-hour WhatsApp window, as replies to them. Click **Open Flows** to turn one on or off.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Connect WhatsApp first** | No WhatsApp number is connected. | Connect your number. |
| **Connect [gateway] in Integrations → Payment partners first.** | The gateway is not connected. | Connect it in **Integrations**, then save again. |
| **These figures may be old** / **Still adding older orders** | Older orders are still being added. | Refresh in a few minutes. |
| **This list may be old** in Needs attention | The nightly check has not run yet. | Wait for the next night's check. |
| **Enter the 15-character GSTIN, like 27ABCDE1234F1Z5.** | The GSTIN is mistyped. | Type it again from your certificate. |
| **The refund limit can't be below ₹0.** | The refund limit is negative. | Use 0 to have an admin approve every refund. |

## Related

- [Manage store orders](manage-store-orders.md)
- [Automate store messages with flows](../flows/store-journeys.md)
- [Connect your store](../settings/connect-your-store.md)
