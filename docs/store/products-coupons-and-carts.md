---
title: Products, coupons and WhatsApp carts
description: Add and import Store products and show them on WhatsApp, make coupon codes and automatic offers, and follow up WhatsApp carts that were not ordered.
---

# Products, coupons and WhatsApp carts

Keep your products on WhatsApp, run offers, and win back customers who sent a cart but did not order. At the end, your products are live in the catalog, your coupon works in the chat, and waiting carts get a reminder.

## Before you start

- Your store is set up, with a catalog linked to your number. See [Set up your WhatsApp Store](set-up-whatsapp-store.md).

## Steps

### Add a product

1. Open **Store** in the left rail (under **More** if it is not pinned), then select **Products**.
2. Click **Add product**.
3. Fill in the name, MRP, price, photos, options (like size or colour), stock, HSN and GST.
4. Save. Products with a photo go to Meta for review. Products without one stay off WhatsApp. The **WhatsApp** column shows where each product is: **On WhatsApp**, **In Meta review**, **Rejected by Meta** (with the reason), **Approved · out of stock** or **Not on WhatsApp**.

![Store Products with Add product, Import, the search box and the WhatsApp status of each product](../assets/screenshots/store-products-1-list.png)

| Callout | What it shows |
| --- | --- |
| 1 | **Add product**. |
| 2 | **Import**, which opens **Import products**. |
| 3 | **Search name, SKU or catalog id**. |
| 4 | Tick boxes, to pick products for **Show on WhatsApp**, **Put on sale** or delete. |
| 5 | The **WhatsApp** status of each product. |

### Import products

1. Click **Import** at the top right of the list. The **Import products** window opens.
2. Pick where from:
    - **From your online store or WhatsApp** — click **Bring in from [store]** for Shopify, WooCommerce or your WhatsApp catalog.
    - **From a file** — click **Download template**, fill it in, then **Choose a CSV or Excel file**. Only name, MRP, price, HSN and GST are needed.
3. For a file, check **Match your columns**: pick the field for each column.
4. Click **Import [n] products**. Keep the window open while **Importing [n] of [total]…** runs.

Rows with the same SKU are updated, not added twice. Photos are copied into Ohanvi and show up in a minute.

### Show products on WhatsApp and put them on sale

1. Tick products in the list, or **Select all**.
2. Click **Show on WhatsApp** to send them to your catalog.
3. To discount them, click **Put on sale** and type a **Discount (%)** between 1 and 90. It is taken off each product's selling price. Open a product to set sale dates.

To delete products, tick them and click delete. They leave your catalog and WhatsApp product lists. Orders already placed keep their items.

### Make a coupon

1. Open **Store**, then select **Coupons**.
2. Click **Create coupon**.
3. Pick how it works:
    - **Customer types a code** — for example `WELCOME10`.
    - **Applies by itself** — comes off the bill whenever the rules below match. Good for a pay-online offer.
4. Set the amount: a percentage, or **Amount off (₹)**.
5. Set who and when: **Every order** or **First order only**, a minimum order, dates, and how many uses.
6. Choose how it combines: **Adds up with other offers**, or **Best offer wins**.
7. Save.

A code held on a cart counts once the customer pays or confirms cash on delivery. A cart that is not ordered gives the use back.

Codes made in your Shopify store show in their own list. Customers can type them in chat or send them with the cart. A Store coupon with the same code wins.

Free delivery above a set amount stays in **Settings** → **Delivery and COD rules**. A coupon is an extra offer on top of it. For a broadcast, use a coupon template in **WhatsApp** → **Template**: Meta puts the code on a **Copy code** button.

### Follow up WhatsApp carts

1. Open **Store**, then select **WhatsApp carts**. Every cart customers send from your WhatsApp catalog is listed, and whether they ordered.
2. The top shows **Waiting now**, **Value ordered**, carts **Still in the 24-hour reply window**, and orders **From carts**.
3. Click a cart to see its items and the customer.
4. Click **Send reminders** to message every waiting cart now. Each customer gets your message in WhatsApp, inside the 24-hour reply window.

To remind automatically, click **Remind automatically**. Build it in **Flows**: on **A customer sends a cart in WhatsApp**, a **Delay** and the **Send a cart reminder** step. See [Recover abandoned carts](../crm/recover-abandoned-carts.md).

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| A product is not on WhatsApp | It has no photo, is in Meta review, or Meta rejected it. | Add a photo and click **Show on WhatsApp**. Check **Overview** → **Left out of WhatsApp product lists**. |
| **Nothing connected yet** in Import | No online store or WhatsApp catalog is connected. | Connect Shopify or WooCommerce under **Integrations**, or import a file. |
| **Pick between 1 and 90%.** | The sale discount is out of range. | Type a discount from 1 to 90. |
| A coupon does not apply | Its rules do not match the cart, or a better offer won. | Check the minimum order, dates and **Best offer wins**. |
| **No WhatsApp carts yet** | Nobody sent a cart from your catalog yet. | Share your store link. See [Set up your WhatsApp Store](set-up-whatsapp-store.md#step-10-open-your-store). |

## Related

- [Set up your WhatsApp Store](set-up-whatsapp-store.md)
- [Manage store orders](manage-store-orders.md)
- [Set up your WhatsApp catalog](../whatsapp/set-up-whatsapp-catalog.md)
- [Recover abandoned carts](../crm/recover-abandoned-carts.md)
