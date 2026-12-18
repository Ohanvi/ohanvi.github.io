---
title: Use WooCommerce steps in flows
description: Set a WooCommerce product's stock and price, find or save a customer by email, and look up WooCommerce orders by number from a flow.
---

# Use WooCommerce steps in flows

Flows can change your WooCommerce store without you opening WordPress. Set a product's stock, find or save a customer by email, and look up a customer's order by its number. At the end, a sheet row or a WhatsApp message can update your store.

## Before you start

- Your WooCommerce store is connected. See [Connect your store](../settings/connect-your-store.md).
- Your role can create and change flows. See [Understand flows and the Flows list](flows-overview-and-list.md).
- The flow is an automation or a store journey. See [Build an automation flow](build-automation-flow.md).
- The WooCommerce steps are in the **Add a step after** panel under **Store**. Search for `woocommerce` to find them.

## The steps

| Step | What it does |
| --- | --- |
| **Set a WooCommerce product's stock** | Sets the stock, and optionally the regular price, of one product. |
| **Find a WooCommerce customer** | Finds the customer with an email. |
| **Create or update a WooCommerce customer** | Creates the customer, or updates the one with that email. |
| **Find a store order** | Finds a customer's own order by its number. Works for Shopify and WooCommerce. |

!!! note "These steps change or read your store only"
    They never send a message. Add a **Send message** step after them to tell someone. In later steps, `N` in `{{N.field}}` is the step's number in its lane.

## Steps

### Set a product's stock and price

1. Open the flow in the builder. Click **+**, then choose **Set a WooCommerce product's stock** under **Store**.
2. Fill in the fields:
    - **Product id**, required. For example `{{2.productId}}`.
    - **Stock**, a whole number such as `40`.
    - **Regular price (optional)**, a number such as `499` or `499.50`.
3. Give a **Stock**, a **Regular price**, or both. A step with neither stops with **Give a stock number, a price, or both.**

    [SCREENSHOT: the Set a WooCommerce product's stock step with Product id, Stock and Regular price (TODO)]

The step **sets** the number. It does not add to it, so running it twice leaves the same stock. It also turns on stock tracking for the product.

Later steps can read:

| Output | What it holds |
| --- | --- |
| `{{N.productId}}` | The product's id |
| `{{N.name}}` | The product's name |
| `{{N.stock}}` | The stock now |
| `{{N.price}}` | The regular price now |
| `{{N.inStock}}` | `true` when WooCommerce says the product is in stock |

!!! warning "Simple products only"
    Variations of a variable product (for example a size or a colour) are not supported yet. Use the step on products that have no variations.

### Find a WooCommerce customer

1. Add **Find a WooCommerce customer**.
2. In **Email**, type or pick the customer's email, for example `{{trigger.email}}`.

WooCommerce cannot search customers by phone, so **email is the only way to find one**. Finding changes nothing, so a retry is safe.

| Output | What it holds |
| --- | --- |
| `{{N.found}}` | `true` or `false` |
| `{{N.customerId}}` | The customer's id |
| `{{N.email}}` | Their email |
| `{{N.firstName}}`, `{{N.lastName}}` | Their name |
| `{{N.phone}}` | The phone on their billing address |
| `{{N.ordersCount}}` | How many orders they have |
| `{{N.totalSpent}}` | What they have spent in total |

An email WooCommerce does not know gives `found` as `false`, not an error. Add a **Continue only if…** or a **Split** step on `{{N.found}}` to choose what happens next. When nothing is found, the other fields are blank and `ordersCount` is `0`.

### Create or update a WooCommerce customer

1. Add **Create or update a WooCommerce customer**.
2. Fill in **Email** (required), **First name**, **Last name** and **Phone**.

Ohanvi looks for a customer with that email. If there is one, it updates it. If not, it creates one. Running the step twice leaves one customer.

Only the fields you fill are sent. A blank **Last name** never wipes a last name already in WooCommerce. The phone is saved on the customer's billing address.

| Output | What it holds |
| --- | --- |
| `{{N.created}}` | `true` when this run made a new customer |
| `{{N.customerId}}` | The customer's id |
| `{{N.email}}` | Their email |

### Find a store order

**Find a store order** now looks up WooCommerce orders as well as Shopify ones.

1. Add **Find a store order**.
2. In **Their phone**, map the customer's phone. In **Order number**, type or map the number, for example `#1042`.

It finds only the customer's **own** order. A number that belongs to someone else gives `found` as `false`. The `#` is optional.

| Output | What it holds |
| --- | --- |
| `{{N.found}}` | `true` or `false` |
| `{{N.orderId}}` | The store's id for the order. The order steps need it. |
| `{{N.orderNumber}}` | The order number |
| `{{N.customerId}}` | The customer's id in the store |
| `{{N.total}}` and `{{N.currency}}` | The order total and its currency |
| `{{N.paid}}` | `true` when the order is paid |
| `{{N.shipped}}` | `true` when it is fulfilled or partly fulfilled |
| `{{N.cancelled}}` | `true` when it is cancelled |
| `{{N.statusUrl}}` | Shopify's order status page. Blank for WooCommerce, which has none. |

The refund, credit and other order steps in the same list work with Shopify orders. This page does not cover them.

## Example: stock from a sheet

1. Start the flow when a row is added to a sheet with a product id and a stock count. See [Answer from a Google Sheet](answer-from-a-google-sheet.md#start-a-flow-from-a-new-sheet-row).
2. Add **Set a WooCommerce product's stock**. Map **Product id** and **Stock** to the row's columns.
3. Save and publish.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **WooCommerce is not connected for this organisation.** | No store is connected. | Connect it in [Connect your store](../settings/connect-your-store.md), then run the flow again. |
| **Map the product's id.** or **Map the customer's email.** | The field is empty, or still holds an unfilled `{{…}}`. | Map the field to a value an earlier step or the trigger gives. |
| **Stock must be a whole number, like 40.** | **Stock** has text or a decimal. | Use a whole number. |
| **Stock cannot be below zero.** | **Stock** is negative. | Use `0` or more. |
| **Price must be a number like 499 or 499.50.** | **Regular price** has text or a negative number. | Use a plain number. |
| WooCommerce's own message, for example that the product does not exist | WooCommerce refused the change. | Fix the product id and run the step again. |
| A variable product's stock does not change | Variations are not supported. | Set the stock in WooCommerce. |

## Related

- [Connect your store](../settings/connect-your-store.md)
- [Automate store messages](store-journeys.md)
- [Add an app step to a flow](add-an-app-step.md)
- [Build an automation flow](build-automation-flow.md)
