---
title: Manage store orders
description: Work through Store orders by what needs doing next - ship, track, change the address, cancel, refund, take returns, send invoices - and handle parcels and failed deliveries in Shipping.
---

# Manage store orders

**Store** → **Orders** shows every store's orders in one place: orders customers place in WhatsApp, from your catalog or a cart, and orders from your connected online stores. At the end of a task, the order is shipped, changed, cancelled or refunded, and the customer is told in the chat.

## Before you start

- Your store is set up. See [Set up your WhatsApp Store](set-up-whatsapp-store.md).
- Your role can see **Orders**. Refunds above your refund limit need an admin.

## Steps

### Find an order

1. Open **Store** in the left rail (under **More** if it is not pinned), then select **Orders**.
2. Pick a store, or **All stores**.
3. In **Search order number, name or e-mail**, type to narrow the list.
4. Read the **Payment** and **Delivery** columns to see what each order needs next, for example **Payment pending**, **Cash on delivery**, **Not shipped**, **Shipped**, **Out for delivery**, **Delivered** or **Refunded**.
5. Click an order. Its details open beside the list: **Items**, **Payment**, **Deliver to**, **History** and its invoice and credit notes. Click **Open as a page** for a full page, or **Open chat** to go to the customer's chat.

Orders get numbers like **#O1024**. Click **Export** for a CSV of the list.

![Store Orders with the store picker, the search box, the order list with Payment and Delivery, and Export](../assets/screenshots/store-orders-1-list.png)

| Callout | What it shows |
| --- | --- |
| 2 | **All stores**, to pick one store. |
| 3 | **Search order number, name or e-mail**. |
| 4 | An order, with its **Payment** and **Delivery** status. Click it to open it. |
| 5 | **Export**, for a CSV of the list. |

### Ship an order

1. Open an order that shows **Not shipped** and is paid or cash on delivery.
2. Click **Ship**.
3. With a delivery partner, the courier is booked for you and the order shows **Courier booked**. With your own delivery or a courier entered by hand, type the **Courier**, the **Tracking number (AWB)** and the **Tracking link**.
4. Click **Mark as shipped**. The customer gets the shipping update with the tracking link.

For an order made in Shopify or WooCommerce, the order is marked shipped in that store. Tick **Also send [store]'s shipping e-mail** if you want the store's own e-mail too.

### Change the delivery address

1. Open the order and click **Change address**.
2. Type the new address, or click **Ask the customer** to send the WhatsApp address form. What they send becomes the order's address, as long as its parcel is not booked yet.
3. Click **Save**. Tick **Tell the customer** to send the new address to check.

The order's history keeps the old address.

### Cancel an order

1. Open the order and click **Cancel order**.
2. Pick a **Reason**.
3. Confirm. Its items go back into stock and the customer is told in the chat. A paid order is refunded through the gateway. This cannot be undone.

To keep it, click **Keep the order**.

### Refund an order

1. Open the order and click **Refund**.
2. Type how much to give back. You can give back part of it for one item or a delay.
3. Pick **How it goes back**: **Through the gateway**, or record money you already paid back yourself by UPI, bank or cash. For your own payment, type the UTR or transaction id.
4. Say why, so your accounts show it.
5. Click **Refund [amount]**.

A manager refunds alone up to the refund limit set in **Store** → **Settings**. Above it, the refund waits for an admin of the store to approve it. No money moves until then. An admin can **Turn down** a refund, with a reason.

Ohanvi never refunds by itself: every refund is started by a person.

### Take a return

1. Open the order and click **Return**.
2. When the parcel comes back, check it. The ticked items go back into stock; untick one that came back damaged.
3. Click **Return received**. Then refund the money as above.

### Send the invoice

Click **Send invoice** to send the GST invoice PDF in the chat. Invoices need your seller details in **Store** → **Settings**. A refund issues a **Credit note**.

### Handle parcels in Shipping

1. Open **Store**, then select **Shipping**. Parcels are listed with their courier, status and expected delivery.
2. When a delivery fails, the parcel shows **Delivery failed**. With **Ask customers in WhatsApp when a delivery fails** on, the customer gets three buttons: deliver tomorrow, change address, call us. The answer goes straight to the courier.
3. To ask by hand, click **Ask on WhatsApp**. To set a new day, use **Deliver again on**.
4. To cancel a parcel, click **Cancel parcel**. It is cancelled in Ohanvi only; tell your rider or courier yourself.

Tracking is checked every two hours.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Only an admin refunds above [limit]** | The refund is above your refund limit. | Ask an admin to approve it, or refund less. |
| **Not booked: [reason]** | The courier refused the booking. | Fix the reason, for example the address or pickup location, then ship again. |
| **No pickup location yet** | Shiprocket has no pickup address. | Add one in Shiprocket (**Settings** → **Pickup Addresses**), then try again. |
| **Payment pending** on an order paid online | The payment is not done at the gateway. | Click **Check with gateway**. |
| An order is missing from the list | A store is picked, or the search has text. | Pick **All stores** and clear the search. |

## Related

- [Set up your WhatsApp Store](set-up-whatsapp-store.md)
- [Payments, accounts and store settings](payments-accounts-and-settings.md)
- [Handle store orders in the inbox](../whatsapp/handle-orders-in-the-inbox.md)
