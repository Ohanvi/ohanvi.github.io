---
title: Shopify and Ohanvi - the complete guide
description: Connect your Shopify store to Ohanvi, send order, delivery, cash-on-delivery and cart messages on WhatsApp, use Shopify discount codes, and manage orders and products. Every step in simple words.
---

# Shopify and Ohanvi: the complete guide

This guide takes you from the first click to a running store. Do the parts in order the first time. You do not need any technical knowledge, and there is no code to write or key to copy.

!!! tip "The short version"
    1. Connect your Shopify store.
    2. Connect your WhatsApp number.
    3. Publish the messages you want in **Flows**.
    4. Place one test order from your own phone.

## What you get

| When this happens in Shopify | Ohanvi can do this |
| --- | --- |
| A customer places an order | Send an order confirmation on WhatsApp |
| The order is cash on delivery (COD) | Ask the customer to confirm or cancel |
| A customer leaves without buying | Remind them, and later send a discount code |
| You ship the order | Send the tracking number and link |
| The parcel is out for delivery or delivered | Tell the customer, if your courier reports it to Shopify |
| A customer asks "Where is my order?" | Show the order to your team beside the chat |
| You add a product in Ohanvi | Put the same product in your Shopify store |

## Words used in this guide

| Word | Simple meaning |
| --- | --- |
| **Flow** | A set of steps that runs by itself. For example: new order → send message. |
| **Template** | A WhatsApp message that Meta has approved. You need one to write first to a customer. |
| **Draft** | Saved, but not running. It sends nothing. |
| **Publish** | Switch on. From now on it messages real customers. |
| **Variable** | An empty space in a message, such as `{{1}}`. Ohanvi fills in the name, order number or code. |
| **COD** | Cash on delivery. The customer pays when the parcel arrives. |

## Before you start

- You have a Shopify store and can sign in as the owner, or as staff who may install apps.
- Your WhatsApp number is connected to Ohanvi. See [Connect your WhatsApp number](../whatsapp/connect-whatsapp-number.md).
- The store sells in **rupees (INR)** if you want to add products to Shopify from Ohanvi.
- Your checkout asks for a **phone number**. Without a phone number, no WhatsApp message can go.
- Cash-on-delivery and abandoned-cart messages need the **Store** add-on. See [ohanvi.com/pricing/add-ons](https://ohanvi.com/pricing/add-ons).

## Part 1: Connect your Shopify store

1. In Ohanvi, click your initials in the bottom-left corner, then click **Settings**.
2. Select **Integrations**, then click **Store Connections**.
3. Find the **Shopify** card and click **Connect store**.

    ![Store Connections with the Shopify, WooCommerce, Wix and Zoho Commerce cards](../assets/screenshots/flows-store-1-store-connections.png)

4. If a window opens, click **Install from Shopify**. Shopify opens.
5. Sign in to Shopify if it asks. Choose the **right store** if you have more than one.
6. Read the permissions and click **Install**.
7. You come back to Ohanvi. If the card does not change, click **Refresh**.

**How to know it worked:** the Shopify card shows **Connected** and your store's address. Your orders, customers and products start coming in.

!!! note "Use my own Shopify app"
    The same window may also show **Use my own Shopify app**. It is for people who make their own app in Shopify. Most stores do not need it. Use **Install from Shopify**.

## Part 2: Prepare your Shopify store

### Ask for the phone number at checkout

1. On the Shopify card in Ohanvi, click **Open checkout settings**. You can also open **Settings** → **Checkout** in Shopify.
2. Make the shipping address phone number **required**.
3. Save.

### Turn on cash on delivery

Skip this if you do not take COD.

1. In Shopify, open **Settings** → **Payments**.
2. Under **Manual payment methods**, add **Cash on Delivery (COD)**.
3. Keep this name and activate it. Ohanvi knows a COD order by its name.

### Make discount codes (optional)

1. In Shopify, open **Discounts** and click **Create discount**.
2. Choose **Amount off order**, then **Discount code**.
3. Type a **code**, for example `SAVE10`, and the discount, for example `10%`.
4. Let **all customers** use it, then save.

In Ohanvi, open **Store** → **Coupons**. Your code shows under **From Shopify**. To change it, click **Manage in Shopify**. Codes for certain customers only, used-up codes and Buy X Get Y offers are not listed.

## Part 3: Switch on WhatsApp messages

**Nothing is sent until you publish a flow.** Ohanvi has already made the flows for you as drafts.

1. Open **Flows** in the left rail.
2. Click **Draft**. You see the ready-made store flows.
3. Click a flow, then click **Open builder**.
4. Click each message step. Check **Send to** and every **Variable**. None may be empty.
5. Click **Save**, then **Publish**. Read the box and click **Publish** again.

**How to know it worked:** **Live** shows at the top.

### Which flows to start with

| Start with | What it does |
| --- | --- |
| **Order confirmation** | Tells the customer the order is received. |
| **Order shipped** | Sends the tracking number and link. |
| **COD verification** | Asks a COD customer to confirm. |
| **Abandoned checkout recovery** | Reminds a customer who left without buying. |
| **Cancellation update** | Tells the customer the order is cancelled. |

The first time, publish only **Order confirmation**. Test it, then publish the others one by one.

### More ready-made flows

| Flow | What it does |
| --- | --- |
| **Payment received** | Says thank you when an unpaid order is paid. |
| **Out for delivery** and **Delivered confirmation** | Tell the customer where the parcel is. |
| **Delivery attempt failed** | Tells the customer the courier could not deliver. |
| **Refund update** | Tells the customer the refund amount. |
| **COD follow-up (no reply)** | Asks once more after 6 hours. |
| **COD payment reminder** | Offers to pay a COD order online after 12 hours. |
| **Review request** | Asks for a review 3 days after delivery. |
| **Reorder reminder** | Reminds the customer a month after delivery. |

Send marketing messages, such as **Reorder reminder**, only to people who agreed to get them. For the full list, see [Automate store messages with flows](../flows/store-journeys.md).

### What happens when a COD customer answers

The **COD verification** message has 2 buttons.

| The customer taps | What happens |
| --- | --- |
| **Confirm order** | The order gets the tag `COD-CONFIRMED` in Shopify, and the customer gets a thank-you reply. |
| **Cancel order** | The order is cancelled in Shopify, and the customer gets a reply. |

You do not need another flow for these replies.

### Offers for customers who left

There are 2 flows for abandoned carts. **Use only one.**

| Flow | Choose it when |
| --- | --- |
| **Abandoned checkout recovery** | You want reminders without a discount. |
| **Abandoned checkout with growing offers** | You want to send your own codes, for example `SAVE10` and then `SAVE15`. |

To use your own codes:

1. Make both codes in Shopify first (see Part 2).
2. Open **Abandoned checkout with growing offers**.
3. In **Send it with an offer**, type the first code in **Variable {{3}}**.
4. In **Send it with a better offer**, type the second code in **Variable {{3}}**.
5. Save and publish.

!!! warning "Do you also have a Wix or WooCommerce store?"
    This flow runs for all your stores. A Shopify code does not work in Wix. In the step **Only if still not ordered**, before the first offer, click **Add condition**. Choose **Which store**, **is**, and type `SHOPIFY`.

## Part 4: Make your own flow

You can build any flow yourself. Example: send a message when an order comes in.

1. Open **Flows** and click **New flow**.
2. Click **Add first step…**. In **When this runs**, choose **When something happens here**.
3. In **Which event**, choose **A new store order is placed**.
4. To run it for Shopify only, add **Continue only if…**. Choose **Which store**, **is**, and type `SHOPIFY`.
5. Add an **Action** step and choose **Send a WhatsApp template**.
6. In **Send to**, click `{ }` and choose the customer's phone.
7. Choose your approved template and fill in every variable.
8. Click **Save**, then **Publish**.

See [Build an automation flow](../flows/build-automation-flow.md).

## Part 5: Test before real customers

1. Open your Shopify store on your phone.
2. Place an order with **your own** WhatsApp number.
3. Wait 1 to 2 minutes. The order confirmation should come on WhatsApp.
4. For COD: choose **Cash on Delivery (COD)** at checkout, then tap **Confirm order** in the message. A reply should come.
5. For carts: add a product, type your phone number at checkout, and close the page. The reminder comes after about 45 minutes.
6. In Ohanvi, open **Store** → **Orders** and check that the order is there.

## Part 6: Daily work

### See and ship orders

1. Open **Store** → **Orders** and choose **Shopify**.
2. Click an order to see the items, payment and address.
3. Click **Ship**, type the courier, tracking number and tracking link, then click **Mark as shipped**.

The order is marked shipped in Shopify too. If **Order shipped** is published, the customer gets the tracking on WhatsApp.

### Help a customer in the chat

1. Open **WhatsApp** → **Inbox** and open the customer's chat.
2. In the panel on the right, click **Shopify**.
3. You see the customer's orders. Use **Send details**, **Send tracking**, **Send payment link**, **Mark shipped**, **Edit address**, **Reorder link**, **Open return**, **Cancel** or **Refund**.

!!! warning "Cancelling a paid order returns the money"
    In Shopify, **Cancel** also puts the items back in stock and refunds the customer. Read the box before you confirm.

See [Handle store orders in the inbox](../whatsapp/handle-orders-in-the-inbox.md).

### Add products

- **From Shopify to Ohanvi:** open **Store** → **Products** → **Import**, then click **Bring in from Shopify**. With more than one store connected, the button reads **Bring in products**.
- **From Ohanvi to Shopify:** open **Store** → **Products** → **Add product**. Fill in the name, price and photo. Under **Sell on your online store**, turn on **Add to Shopify**, then save.

## What works with Shopify

| Task | Shopify |
| --- | --- |
| Order, shipping, cancel and refund messages | Yes |
| COD confirm and cancel | Yes |
| Abandoned cart reminders | Yes |
| **Out for delivery** and **Delivered** messages | Yes, if your courier reports them to Shopify |
| Ship, cancel and refund from Ohanvi | Yes |
| Payment link and reorder link | Yes |
| Returns and store credit | Yes |
| A note on an order | Yes |
| Products both ways | Yes, in rupees |

## Something is wrong?

| Problem | Why | What to do |
| --- | --- | --- |
| **Connecting Shopify failed** | The install was not finished. | Click **Connect store** again and click **Install** in Shopify. |
| **Shopify no longer accepts this store's connection** | The app was removed, or its permissions changed. | Click **Reconnect** on the Shopify card. |
| A button is grey in the chat | Shopify has not given that permission. | Click **Reconnect** and approve again. |
| No message came | The flow is a draft, or the order has no phone number. | Check that the flow shows **Live**. Check the phone number on the order. |
| The flow does not publish | A variable is empty or the template is not approved. | Read the message. Fill in the value, or wait for Meta. |
| The COD message did not come | The payment has another name, or the **Store** add-on is not active. | Name it **Cash on Delivery (COD)**. Check your add-ons. |
| The cart reminder did not come | The customer gave no phone number, already ordered, or 45 minutes have not passed. | Wait, and test with your own number. |
| **Delivered** never comes | The courier does not report it to Shopify. | Use **Order shipped**, or a courier that reports delivery. |
| A product does not go to Shopify | The store does not sell in rupees. | Set the store currency to INR in Shopify and save the product again. |

## Questions people ask

**Do I pay for each message?**
Yes. WhatsApp messages are paid from your credits. See [Credits and billing](../credits-and-billing.md).

**I installed Ohanvi from the Shopify App Store. Where is my bill?**
Shopify bills your plan. See [Manage a plan billed through Shopify](../billing/shopify-billed-accounts.md).

**Can I change the words of a message?**
Yes. Make a new template in **WhatsApp** → **Template**, wait for approval, and choose it in the flow.

**How do I stop a message?**
Open the flow and turn off **Live**. Nothing new starts.

**I changed a flow. Do old customers get the new message?**
No. A customer already in the flow finishes the old version. New customers get the new one.

**What happens if I disconnect the store?**
New orders and messages stop. You can connect the same store again.

## Related

- [Wix and Ohanvi: the complete guide](wix-guide.md)
- [Automate store messages with flows](../flows/store-journeys.md)
- [Create a message template](../whatsapp/create-message-template.md)
- [Manage store orders](manage-store-orders.md)
- [Products, coupons and carts](products-coupons-and-carts.md)
