---
title: Wix and Ohanvi - the complete guide
description: Connect your Wix store to Ohanvi, send order, delivery, cash-on-delivery and cart messages on WhatsApp, use Wix coupons, and manage orders and products. Every step in simple words.
---

# Wix and Ohanvi: the complete guide

This guide takes you from the first click to a running store. Do the parts in order the first time. You do not need any technical knowledge, and there is no code to write or key to copy.

!!! tip "The short version"
    1. Connect your Wix store.
    2. Connect your WhatsApp number.
    3. Publish the messages you want in **Flows**.
    4. Place one test order from your own phone.

## What you get

| When this happens in Wix | Ohanvi can do this |
| --- | --- |
| A customer places an order | Send an order confirmation on WhatsApp |
| The order is cash on delivery (COD) | Ask the customer to confirm or cancel |
| A customer leaves without buying | Remind them, and later offer a coupon |
| You ship the order | Send the tracking number and link |
| A customer asks "Where is my order?" | Show the order to your team beside the chat |
| You add a product in Ohanvi | Put the same product in your Wix store |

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

- You have a Wix site with **Wix Stores**, and it is **published**.
- You can sign in to Wix as the owner or an admin of the site.
- Your WhatsApp number is connected to Ohanvi. See [Connect your WhatsApp number](../whatsapp/connect-whatsapp-number.md).
- The site sells in **rupees (INR)** if you want to add products to Wix from Ohanvi.
- Your checkout asks for a **phone number**. Without a phone number, no WhatsApp message can go.
- Cash-on-delivery and abandoned-cart messages need the **Store** add-on. See [ohanvi.com/pricing/add-ons](https://ohanvi.com/pricing/add-ons).

## Part 1: Connect your Wix store

1. In Ohanvi, click your initials in the bottom-left corner, then click **Settings**.
2. Select **Integrations**, then click **Store Connections**.
3. Find the **Wix** card and click **Connect store**.

    ![Store Connections with the Shopify, WooCommerce, Wix and Zoho Commerce cards](../assets/screenshots/flows-store-1-store-connections.png)

4. In **Your Wix site name**, type any name you will recognise, for example `My Store`.
5. Click **Continue to Wix**. Wix opens in a new window.
6. Sign in to Wix if it asks. Choose the **right site** if you have more than one.
7. Read the permissions and approve them.
8. Come back to Ohanvi and click **Refresh**.

**How to know it worked:** the Wix card shows **Connected**. Your orders and products start coming in.

## Part 2: Prepare your Wix store

### Turn on cash on delivery

Skip this if you do not take COD.

1. In your Wix dashboard, open **Settings** → **Accept Payments**.
2. Add **Manual Payments**.
3. Name it exactly **Cash on delivery**. Ohanvi knows a COD order by this name.
4. Save.

### Check the currency

In your Wix dashboard, open the currency setting and choose **Indian Rupee (INR)**. If the site uses another currency, Ohanvi does not send products to it, so that ₹100 never becomes $100.

### Make coupons (optional)

1. In your Wix dashboard, open **Coupons** and click **New Coupon**.
2. Choose the type, for example **% Discount**.
3. Type a **code**, for example `SAVE10`, and the discount, for example `10`.
4. In **Apply to**, choose **All products**.
5. Save, and check that the coupon is **Active**.

In Ohanvi, open **Store** → **Coupons**. Your code shows under **From Wix**. To change it, click **Manage in Wix**. Single-use codes, used-up codes and Buy X Get Y offers are not listed.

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
| **Order shipped** | Sends the tracking link. If there is no link, it sends a message without one. |
| **COD verification** | Asks a COD customer to confirm. |
| **Wix: reply to a COD answer** | Replies when the customer confirms or cancels. Publish it together with **COD verification**. |
| **Abandoned checkout recovery** | Reminds a customer who left without buying. |
| **Cancellation update** | Tells the customer the order is cancelled. |

The first time, publish only **Order confirmation**. Test it, then publish the others one by one.

### Flows only for Wix

| Flow | What it does | What you fill in |
| --- | --- | --- |
| **Wix: reply to a COD answer** | Sends the right reply: confirmed, cancelled, already shipped and so on. | Nothing. Change the words if you like. |
| **Wix: abandoned cart with automatic coupons** | Sends a reminder, then makes a new single-use coupon by itself and sends it. | How much percent off, in both coupon steps. |
| **Wix: coupon after delivery** | Makes a single-use coupon when an order is delivered and sends it as a thank-you. | How much percent off. The message uses the ready template `wa_ecom_delivered_coupon`. |

### Offers for customers who left

There are 3 flows for abandoned carts. **Use only one for Wix.**

| Flow | Choose it when |
| --- | --- |
| **Abandoned checkout recovery** | You want reminders without a discount. |
| **Abandoned checkout with growing offers** | You want to send your own codes, for example `SAVE10` and then `SAVE15`. |
| **Wix: abandoned cart with automatic coupons** | You want a new code for each customer, so nobody can share it. |

To use your own codes:

1. Make both codes in Wix first (see Part 2).
2. Open **Abandoned checkout with growing offers**.
3. In **Send it with an offer**, type the first code in **Variable {{3}}**.
4. In **Send it with a better offer**, type the second code in **Variable {{3}}**.
5. Save and publish.

!!! warning "Do you also have a Shopify or WooCommerce store?"
    This flow runs for all your stores. A Wix code does not work in Shopify. In the step **Only if still not ordered**, before the first offer, click **Add condition**. Choose **Which store**, **is**, and type `WIX`.

### Choose when the cart reminder goes

The time starts when the customer types a phone number at checkout. The ready flows wait 45 minutes. To change it:

1. Open your abandoned cart flow and click the first step, **Wait 45 minutes**.
2. In **Wait for**, type the time you want, for example `15`, and choose **minutes**.
3. Click **Publish**, read the box, and click **Publish** again.

If the customer orders before the time is over, no reminder goes. Customers already in the flow keep the old time. The step keeps its old name, **Wait 45 minutes**. The number you typed is what counts.

!!! note "No phone number, no reminder"
    If the customer only adds a product to the cart and leaves, Ohanvi has no number to message.

## Part 4: Make your own flow

You can build any flow yourself. Example: send a message when an order comes in.

1. Open **Flows** and click **New flow**.
2. Click **Add first step…**. In **When this runs**, choose **When something happens here**.
3. In **Which event**, choose **A new store order is placed**.
4. To run it for Wix only, add **Continue only if…**. Choose **Which store**, **is**, and type `WIX`.
5. Add an **Action** step and choose **Send a WhatsApp template**.
6. In **Send to**, click `{ }` and choose the customer's phone.
7. Choose your approved template and fill in every variable.
8. Click **Save**, then **Publish**.

You can also use these Wix steps in a flow:

| Step | What it does |
| --- | --- |
| **Find a Wix order** | Finds an order by its number. |
| **Ship or cancel a Wix order** | Marks it shipped, or cancels it. |
| **Create a Wix payment link** | Makes a page where the customer pays what is left. |
| **Create a Wix coupon** | Makes a single-use coupon. |
| **Find a Wix product** | Searches your products. |
| **Set a Wix product's stock** | Changes the stock and price. |
| **Find a Wix customer** | Finds a customer by email. |
| **Create or update a Wix customer** | Saves a customer in Wix. |

See [Build an automation flow](../flows/build-automation-flow.md).

## Part 5: Test before real customers

1. Open your Wix site on your phone.
2. Place an order with **your own** WhatsApp number.
3. Wait 1 to 2 minutes. The order confirmation should come on WhatsApp.
4. For COD: choose **Cash on delivery** at checkout, then tap **Confirm order** in the message. A reply should come.
5. For carts: add a product, type your phone number at checkout, and close the page. The reminder comes after the time set in the first **Wait** step (45 minutes unless you changed it).
6. In Ohanvi, open **Store** → **Orders** and check that the order is there.

## Part 6: Daily work

### See and ship orders

1. Open **Store** → **Orders** and choose **Wix**.
2. Click an order to see the items, payment and address.
3. Click **Ship**, type the courier, tracking number and tracking link, then click **Mark as shipped**.

The order is marked shipped in Wix too. If **Order shipped** is published, the customer gets a WhatsApp message. You can also use **Mark as fulfilled** in Wix. The customer gets the same message.

To send an order with your own rider:

1. Open **Store** → **Shipping** and click **Ship** on the order.
2. Choose **Own delivery**. The rider's name and live location link are optional.
3. Click **Mark shipped**.
4. Later, open **On the way**, click **Mark** on the parcel, and choose **Out for delivery** or **Delivered**.

### Help a customer in the chat

1. Open **WhatsApp** → **Inbox** and open the customer's chat.
2. In the panel on the right, click **Wix**.
3. You see the customer's orders. Use **Send details**, **Send tracking**, **Send payment link**, **Mark shipped**, **Edit address**, **Reorder link**, **Cancel** or **Refund**.

!!! warning "Cancelling is not refunding"
    In Wix, **Cancel** does not send the money back. If the customer has paid, use **Refund** too. Cash and money taken outside Wix must be returned by hand.

### Add products

- **From Wix to Ohanvi:** open **Store** → **Products** → **Import**, then click **Bring in from Wix**. With more than one store connected, the button reads **Bring in products**.
- **From Ohanvi to Wix:** open **Store** → **Products** → **Add product**. Fill in the name, price and photo. Under **Sell on your online store**, turn on **Add to Wix**, then save.

## What works with Wix, and what does not

| Task | Wix |
| --- | --- |
| Order, shipping, cancel and refund messages | Yes |
| COD confirm and cancel | Yes |
| Abandoned cart reminders | Yes |
| Single-use coupons made by a flow | Yes |
| Ship, cancel and refund from Ohanvi | Yes |
| Payment link and reorder link | Yes |
| Products both ways | Yes, in rupees |
| **Out for delivery** and **Delivered** messages | Yes, if you mark them in **Store** → **Shipping**, or a delivery partner connected to Ohanvi reports them. Wix does not. |
| Returns and store credit | No. Do it in Wix. |
| A note on an order | No. Write it in Wix. |

## Something is wrong?

| Problem | Why | What to do |
| --- | --- | --- |
| **This Wix site is already connected to another Ohanvi organisation** | The site is linked to another account. | Choose another site, or ask Ohanvi support to move it. |
| **This Wix connect link has expired** | The approval took too long. | Click **Connect store** again. |
| No message came | The flow is a draft, or the order has no phone number. | Check that the flow shows **Live**. Check the phone number on the order. |
| Nothing comes from Wix any more | The store is disconnected. | Open **Integrations** → **Store Connections**. If Wix shows **Connect store**, connect it again. |
| The flow ran but the customer got nothing | The step was not sent. | Open the flow → **Latest output**. Under **Not sent** you see the reason. |
| The flow does not publish | A variable is empty or the template is not approved. | Read the message. Fill in the value, or wait for Meta. |
| The COD message did not come | The payment has another name in Wix, or the **Store** add-on is not active. | Name it **Cash on delivery**. Check your add-ons. |
| The customer tapped **Confirm order** and got no reply | **Wix: reply to a COD answer** is not published. | Publish it. |
| The cart reminder did not come | The customer gave no phone number, already ordered, or the time in the first **Wait** step has not passed. | Wait, and test with your own number. |
| The code does not work at checkout | The code is not active in Wix or is spelled differently. | Open **Coupons** in Wix and check it. |
| A product does not go to Wix | The site does not sell in rupees. | Set the currency to INR in Wix and save the product again. |
| Two cart reminders came | You also published a cart flow you made yourself. | Keep only one live. |

## Questions people ask

**Do I pay for each message?**
Yes. WhatsApp messages are paid from your credits. See [Credits and billing](../credits-and-billing.md).

**Can I change the words of a message?**
Yes. For a template, make a new one in **WhatsApp** → **Template** and choose it in the flow. A plain text step can be changed in the flow itself.

**How do I stop a message?**
Open the flow and turn off **Live**. Nothing new starts.

**I changed a flow. Do old customers get the new message?**
No. A customer already in the flow finishes the old version. New customers get the new one.

**What happens if I disconnect the store?**
New orders and messages stop. You can connect the same store again.

## Related

- [Shopify and Ohanvi: the complete guide](shopify-guide.md)
- [Automate store messages with flows](../flows/store-journeys.md)
- [Create a message template](../whatsapp/create-message-template.md)
- [Manage store orders](manage-store-orders.md)
- [Products, coupons and carts](products-coupons-and-carts.md)
