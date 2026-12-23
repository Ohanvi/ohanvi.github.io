---
title: Set up your WhatsApp Store
description: Open a shop inside WhatsApp from Store Overview - connect your number, save your shop profile, link a catalog, put products on WhatsApp, take payments, set delivery charges and partners, choose order messages and open the store.
---

# Set up your WhatsApp Store

Open a shop inside WhatsApp, step by step. At the end, the catalog button shows at the top of every chat with you, customers can add to cart and pay or choose cash on delivery, and you have a store link and QR code to share.

## Before you start

- You are an admin of your Ohanvi account.
- Your WhatsApp Business number is connected. Everything else in the store runs on it. See [Connect your WhatsApp number](../whatsapp/connect-whatsapp-number.md).
- You use Ohanvi on a computer, in the web app. Meta's catalog window does not open on mobile.
- You can log in to Facebook as an admin of the Meta business your number is on.
- What you sell is allowed on WhatsApp. WhatsApp does not allow medicines and supplements, alcohol, tobacco, weapons, adult products, animals, or digital subscriptions and downloads. Meta refuses them and may limit your number.
- Optional: your Shopify or WooCommerce store, payment gateway and delivery partner are connected in **Integrations**. See [Connect your store](../settings/connect-your-store.md).

## Steps

1. Open **Store** in the left rail (under **More** if it is not pinned), then select **Overview**.
2. Click **Start setup** on **Set up your WhatsApp Store**. The **Store setup** list opens. Each step shows **Required** or **Optional**, and a tick when it is done.

| Step | Required? |
| --- | --- |
| Connect your WhatsApp number | Required |
| Shop profile | Required |
| Link a catalog to the number | Required |
| Put products in WhatsApp | Required |
| Send WhatsApp orders to Shopify | Optional, only when Shopify is connected |
| Take payments | Required |
| Delivery charges | Optional |
| Choose how you deliver | Optional |
| Order messages | Optional |
| Open your store | Required |

Optional steps can wait. You can change anything later. On the right, **What your customer sees** shows a phone preview with **Profile**, **Catalog**, **Cart & bill** and **Updates** tabs. Until WhatsApp is connected, the other steps are locked.

![Store setup with the list of steps on the left, a step open in the middle and the phone preview on the right](../assets/screenshots/store-setup-1-steps.png)

| Callout | What it shows |
| --- | --- |
| 1 | The setup steps. Each shows **Required** or a tick when done; a lock means an earlier step comes first. |
| 2 | The open step. |
| 3 | **What your customer sees**: a phone preview with **Profile**, **Catalog**, **Cart & bill** and **Updates**. |

### Step 1: Connect your WhatsApp number

The number customers shop with. If it shows **WhatsApp is not connected yet**, click **Connect WhatsApp** and finish [Connect your WhatsApp number](../whatsapp/connect-whatsapp-number.md). Then come back. The step shows **Connected.**

### Step 2: Shop profile

Your logo, a line about what you sell and how to reach you. Customers see it when they tap your name in WhatsApp.

1. Click **Change logo** to upload your logo.
2. Under **About your shop**, write one line under your name, up to 139 characters, for example `Handloom sarees and kurtas from Varanasi`.
3. Pick a category with **Choose a category**.
4. Fill in **Description**, **Address**, **E-mail** and **Website** (up to two).
5. Click **Save profile and continue**. The message **Shop profile saved to WhatsApp.** appears.

### Step 3: Link a catalog to the number

The catalog is the shop window inside the chat. Meta allows one catalog per WhatsApp account. Ohanvi makes it and links it for you.

1. Click **Continue with Facebook**. Meta's window opens.
2. Keep the same business and WhatsApp account, and allow everything Ohanvi asks for, including the catalog.
3. Back in Ohanvi, the catalog is made in your own Meta business, linked to your number, and the cart and the catalog button in chat are turned on. If your business already has catalogs, you pick one instead.
4. Already linked a catalog to this number in Meta yourself? Click **I already connected one**. Ohanvi checks the number and moves on when it finds the catalog.

If your business already has catalogs, they show under **Or use a catalog you already have**. Pick one and click **Use this**, or click **Make a new catalog instead**. You can also paste a **Catalog ID** under **Or connect it from here with its ID** and click **Connect**.

Connecting with Facebook works in the web app on a computer. In the mobile app, Ohanvi makes the catalog straight away with **Make my WhatsApp catalog**.

If your WhatsApp was connected before Ohanvi asked for catalog access, the step asks you to allow it once: click **Allow catalog access**, keep the same business and WhatsApp account, and allow everything Ohanvi asks for. Your number, chats and templates stay as they are.

If Meta has not given Ohanvi catalog access yet, the step shows **Meta hasn't given catalog access yet** and asks you to make the catalog yourself in three steps:

1. **Make a catalog in Commerce Manager** — choose **Online products (E-commerce)**, then **Upload product info**. Click **Open Commerce Manager**.
2. **Connect it to your WhatsApp account** — in WhatsApp Manager open **Account tools** → **Catalog**, pick the catalog and press **Connect catalog**. Click **Open WhatsApp Manager**.
3. **Tell Ohanvi which catalog it is** — paste the catalog's ID (the long number under its name in Commerce Manager) and click **Connect**.

![Step 3 Link a catalog to the number with Continue with Facebook and I already connected one](../assets/screenshots/store-setup-2-catalog.png)

| Callout | What it shows |
| --- | --- |
| 1 | **Continue with Facebook**. |
| 2 | **I already connected one**. |
| 3 | **Catalog** in the phone preview: what customers see in the chat. |

### Step 4: Put products in WhatsApp

What customers can add to their cart.

1. Click **Bring in or import** to bring products from your WhatsApp catalog or online store, or a CSV / Excel sheet. Or click **Add a product** for name, price, photos and options.
2. Click **Show all on WhatsApp**. Meta reviews each product, usually within minutes.

One product live in WhatsApp is enough to go on. Products without a photo stay off WhatsApp.

If Meta has not given catalog access, click **Send your products with a product feed**:

1. Click **Make my product feed link**, then **Copy link**.
2. In Commerce Manager, open your catalog → **Data sources** → **Add items** → **Data feed**.
3. Choose **Scheduled feed** and paste the link. Name it "Ohanvi".
4. Set the schedule to **Hourly** and choose **Update**, not Replace, then save.

Meta reads the link within the hour. The step then shows when Meta last read your feed and how many products it found.

### Step 5: Send WhatsApp orders to Shopify (optional)

Shows only when Shopify is connected. Choose where WhatsApp orders are created:

- **Send orders to Shopify** — WhatsApp orders are created in your Shopify store. Your team packs and ships them from the Shopify admin like every other order.
- **Keep orders in Ohanvi only** — WhatsApp orders stay in Ohanvi. Your Shopify team does not see them.

### Step 6: Take payments

How customers pay: link a gateway through Meta to take UPI and cards inside the chat, take cash on delivery, or both.

1. Pick the gateway you already use: **Razorpay** (UPI, cards, netbanking), **PayU** (UPI, cards, netbanking) or **Zaakpay** (UPI, cards). Money goes straight to your account with it.
2. Click **Link [gateway]**. Meta opens in a new tab. Finish linking there, then click **Check again**.
3. Click **Send me a ₹1 test bill**. Type **Your WhatsApp number** with the country code, like `919876543210`. Pay the bill in WhatsApp. Meta turns the gateway on once it is paid.
4. Turn on **Cash on delivery** if customers may pay when the parcel arrives. You can sell with only this and add a gateway later.

A tested gateway or cash on delivery is enough to go on. When it is done, the step reads **Active: customers can pay by UPI and cards inside the chat.**

No gateway in WhatsApp yet, or your Meta business is not verified? Under **Razorpay payment links**, connect your own Razorpay account. Bills then go as a **Pay now** link.

![The Take payments step with Link Razorpay, Link PayU, Link Zaakpay, Razorpay payment links and Cash on delivery](../assets/screenshots/store-setup-3-payments.png)

| Callout | What it shows |
| --- | --- |
| 1 | **Link Razorpay**, **Link PayU** and **Link Zaakpay**. Each opens Meta in a new tab. |
| 2 | **Razorpay payment links**, for a **Pay now** link when no gateway is in WhatsApp yet. |
| 3 | **Cash on delivery**. |
| 4 | **Continue**. It turns on once a tested gateway or cash on delivery is on. |

### Step 7: Delivery charges (optional)

What delivery costs the customer, and when it is free.

1. **Delivery charge** — added to every bill. Leave blank for free delivery.
2. **Free delivery above** — orders worth more than this pay no delivery. Leave blank to always charge.
3. **Cash-on-delivery fee** — added when the customer picks cash on delivery. Leave blank for none.
4. Click **Save and continue**. The message **Delivery charges saved.** appears.

### Step 8: Choose how you deliver (optional)

- **My own delivery** — your riders take the parcel. You mark it shipped and delivered; the customer gets each update.
- **Any courier, entered by hand** — book with any courier yourself and enter its name and AWB. The customer gets the tracking link.
- **A delivery partner** — Shiprocket books, prints the label and tracks by itself. Sign in to Shiprocket once in **Integrations** → **Delivery partners**, then come back. Click **Connect your delivery partner**.

You can still pick per order from **Store** → **Shipping**.

### Step 9: Order messages (optional)

What customers hear from you after they order. Each one goes out by itself. They are sent as approved WhatsApp templates, so they reach customers even after 24 hours.

Each store message is sent by a flow: turn it on or off in **Flows**. See [Automate store messages with flows](../flows/store-journeys.md).

### Step 10: Open your store

1. Check everything, then click **Open my store**. The message **Your store is open on WhatsApp.** appears.
2. Under **Your store link**, click **Copy link**. It opens your catalog straight in WhatsApp. Put it in your Instagram bio, Google profile and on your packaging. A QR code is shown too.
3. Under **Tell your customers**, click **Open Broadcast** to send your catalog to everyone who opted in.

Opening the store also asks Meta to approve the order updates customers get after 24 hours (shipped, delivered, cancelled). They usually approve within minutes.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Connect WhatsApp first** | No WhatsApp number is connected. | Connect your number, then come back. |
| **Meta hasn't given catalog access yet** | Your WhatsApp was connected before Ohanvi asked for catalog access. | Click **Allow catalog access** and allow it once in Meta's window. |
| **Pick the same business and WhatsApp account your number is on in Meta's window, then try again.** | Another business was picked in Meta's window. | Click **Try Allow catalog access again** and pick the right business. |
| **Allow catalog access from Ohanvi on a computer, in the web app.** | You are on mobile. | Open the web app on a computer. |
| **The catalog button is not on for your number yet** | Meta reports the catalog button as off. | Open the step again and click **Check again**. |
| **Some products are not on WhatsApp yet** | Products are in review, rejected, or have no photo. | Add a photo and click **Show all on WhatsApp**. |
| **WhatsApp can't take payments in the chat yet** | The gateway is not linked or tested, or your Meta business is not verified. | Link the gateway and pay the ₹1 test bill, or use **Razorpay payment links**. |
| **Finish "[step]" first** | A required step is not done. | Finish that step, then go on. |

## Related

- [Manage store orders](manage-store-orders.md)
- [Products, coupons and carts](products-coupons-and-carts.md)
- [Payments, accounts and store settings](payments-accounts-and-settings.md)
- [Set up your WhatsApp catalog](../whatsapp/set-up-whatsapp-catalog.md)
- [Connect your store](../settings/connect-your-store.md)
