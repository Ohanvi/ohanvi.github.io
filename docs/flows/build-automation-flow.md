---
title: Build an automation flow
description: Choose what starts an automation, add steps such as messages, waits and conditions, pass data between steps, then save and publish the flow.
---

# Build an automation flow

Build a flow that runs by itself when something happens, on a schedule, or when you start it. At the end, you have a published automation with a trigger, steps that use the trigger's data, and a live version that runs on real events.

## Before you start

- You can open **Flows** and see **New flow**. See [Understand flows and the Flows list](flows-overview-and-list.md).
- Anything the flow uses is connected first: your WhatsApp number, your store, a Google account or a connector app. See [Connect an app and use it in a flow](connect-apps-for-flows.md).
- WhatsApp templates the flow sends are approved by Meta. Check them in **WhatsApp** → **Template**.
- For a WhatsApp chatbot that talks with the customer, follow [Create a WhatsApp chatbot flow](../create-whatsapp-flow.md) instead.

## Triggers you can choose

The **When this runs** panel offers these triggers:

| Trigger | Starts the flow when |
| --- | --- |
| **When something happens here** | An event happens in Ohanvi, for example a store order, a form, a tag. Pick it in **Which event**. |
| **Run by hand** | You click **Run test** in the list or the builder. |
| An app's event, such as **New or updated order** under **Shopify** | Something happens in a connected app. See [Start a flow from an app event](start-a-flow-from-an-app-event.md). |
| **Webhook** | Any app, form or Google Sheet button sends data to a URL, including Zapier and Pabbly. See [Start a flow from a webhook](start-a-flow-from-a-webhook.md). |
| **On a schedule** | A time you set comes round, for example every day at 09:00. |

Events in **Which event** include:

- **A form is submitted**, **A Google Form gets a new response**, **A contact is added in Google Contacts**
- **A WhatsApp conversation finishes**
- **A contact joins an email list**, **A contact is tagged**
- **Someone becomes a customer of the store**, **A new store order is placed**, **A shopper leaves a checkout unfinished**, **An order payment fails**, **An order ships**, **A parcel is out for delivery**, **A parcel is delivered**, **A shopper looks at a product on the storefront**, **An order is cancelled**, **A refund is issued**
- **A post is ready to publish**, **A post is created as a draft**, **A post finished publishing**, **A new comment arrives on a published post**
- **Yesterday's Instagram numbers are in** (once a day, with yesterday's views, reach, interactions and follower change against the 7-day average), **An Instagram post is taking off** (a post or reel from the last 48 hours reaches 3 times the account's usual views; once per post)

A ready-made draft, **Weekly Instagram summary**, sends last week's Instagram numbers on WhatsApp every Monday. It appears in your flows list when Instagram is connected with **Direct Instagram login**. Fill in the recipient and the WhatsApp template, then publish it.

## Steps

### Create the flow and choose a trigger

1. Open **WhatsApp** in the left rail, then select **Flows**.
2. Click **New flow**. A blank canvas opens under a placeholder name.
3. Click the name in the toolbar and type a new one, for example `Order follow-up`.
4. Click **Add first step…**. The **How does this flow start?** menu opens.
5. Pick a starting point:
    - **Form submitted**, **Google Form response** or **New Google contact** for those events.
    - **Email journey** when someone joins a list or gets a tag.
    - **Run by hand** for any other trigger. You change it in the next step.
    - **Start from a recipe** for a complete example flow.

    The **When this runs** panel opens on the right.

6. Open the drop-down at the top of the panel and choose the trigger. See the table above.
7. Fill in the fields the trigger shows:
    - **When something happens here** — choose **Which event**. For **A contact joins an email list**, also choose **Which list**. For **A contact is tagged**, type **Which tag**.
    - **On a schedule** — click the time beside **Runs every day at**, then choose a **Timezone**. For other patterns, type a **Cron expression (advanced)** with 6 fields.
    - An app's event — choose the account in **Listens to**. See [Start a flow from an app event](start-a-flow-from-an-app-event.md).
    - **Webhook** — see [Start a flow from a webhook](start-a-flow-from-a-webhook.md).

To change the trigger later, click the trigger node at the start of the canvas.

### Add steps

1. Click the **+** after the trigger or after any step. The **Add a step after** menu opens.
2. Pick a step under **COMMON**, or click **All steps** to see every group. You can also type in **Search**.
3. Click the new step. Its settings open in the **Step** panel on the right, on the **Setup** tab.
4. Fill in its fields. Repeat for each step.

On a flow with no steps, the button that opens the right panel first asks you to pick the trigger. With nothing selected, the right panel shows only the list of steps. The menus of a step open next to your pointer, from the step's **⋯** button or a right-click. [VERIFY: the ⋯ button and right-click on a step]

To run an action in an outside app, such as Shiprocket, open it under **Apps**. See [Add an app step to a flow](add-an-app-step.md).

Steps that suit automations:

| Step | Where to find it | What it does |
| --- | --- | --- |
| **Wait** | **COMMON** | Pauses the flow. Set **Wait for** in minutes, hours or days. |
| **Save to CRM** | **COMMON** | Creates or updates the contact in CRM. |
| **Action** | **All steps** → **Advanced** | Runs one action. In **This step will**, choose, for example, **Send a WhatsApp template**, **Send a WhatsApp message**, **Create a CRM lead**, **Create or update a CRM lead**, **Enrol in an email journey**, **Post to social**, a Google Sheets or Calendar action, or a connector operation. |
| **Continue only if…** | **All steps** → **Advanced** | Stops the run unless a condition holds. |
| **Split into paths** | **All steps** → **Advanced** | Sends the run down the first path whose condition matches, or down every path that matches. |
| **Repeat for each** | **All steps** → **Advanced** | Repeats the next steps for each item in a list. A step inside it reads the current item as `{{item}}`. A **Split into paths** cannot go inside it. The builder says so when you try to add one, and publishing refuses it. |
| **Run another flow** | **All steps** → **Advanced** | Runs another flow, then continues. |
| **Do several at once** and **Wait for every lane** | **All steps** → **Advanced** | Runs several paths at once, then waits for all of them. |
| Google Sheets, Calendar, Meet and Contacts steps | **All steps** | For example **Add a row** or **Create event**. |

**Send a WhatsApp message** only reaches people who messaged you in the last 24 hours. To reach anyone else, use **Send a WhatsApp template**.

To send a template and act on the button the person taps, see [Send a template and wait for a button tap](wait-for-a-button-tap.md).

### Add a condition

1. Add a **Continue only if…** step.
2. Under **Only continue if**, click **Add condition**.
3. Choose the **Field**, the comparison (for example **is**, **contains**, **is empty**) and the **Value**.
4. Add more conditions if needed. Set **Continue when** to **all match** or **any match**.

A run that stops at this step ends as **Filtered**. That is a normal result, not a failure.

For several paths, use **Split into paths**. See the next section.

### Send the run down several paths

1. Add a **Split into paths** step.
2. Under **Paths**, click **Add two paths**. To add more, click **Add a path**.
3. Choose how the Split picks a path:
    - **Pick one path** — the first whose condition matches.
    - **Run every matching path** — all matching paths together, each with its own Waits.
4. Under **PATH A**, **PATH B** and so on, click **Add condition** and set each path's rule.
5. For records that match no path, click **Add a 'No match' path**. With **Run every matching path**, the button reads **Add an 'Everything else' path**.

| | **Pick one path** | **Run every matching path** |
| --- | --- | --- |
| Which paths run | The first path whose condition matches. | Every path whose condition matches, at the same time. |
| A path with no condition | Takes every record that reaches it. The paths after it never run. | Always runs. Its label reads **Always**. |
| No path matches | The **NO MATCH** path runs. Without one, the run ends at the Split. | The **EVERYTHING ELSE** path runs. Without one, the run carries on after the Split. |
| On the canvas | **Split into 2 paths**, **Split into 3 paths** and so on. | **Split · every matching path**, with each path's condition, **Always** or **Everything else** on its line. |

With **Run every matching path**, a Split needs at least two paths to publish. When steps follow the Split, the builder adds a **Wait for every lane** step for you. The steps after it start only when every path has finished.

Switching back to **Pick one path** keeps the paths and their conditions. The **Everything else** path becomes the **No match** path.

**Run every matching path** is not offered for a Split inside another path or a loop, or for the paths of a template's buttons.

### Use data from the trigger or an earlier step

1. Select the step and click in a field, for example **Send to**.
2. Click the field icon beside it (tooltip **Use a field from the trigger or an earlier step**).
3. Pick a field, for example the customer's phone. Ohanvi inserts it as an expression.

Expressions use double curly braces:

- `{{trigger.phone}}` — a field from the event that started the flow.
- `{{2.meetLink}}` — a field from the output of step 2.

You can mix expressions with text, for example `Hi {{trigger.firstName}}, your order is on its way.` A step can only use steps that run before it.

To see real fields to pick from, test the earlier steps first. See [Test a step and pin sample data](test-a-step-and-pin-sample-data.md).

### Start the flow from Zapier or Pabbly

Zapier and Pabbly call the flow through its **Webhook** trigger. Click **Create webhook URL**, then add the platform's API key under **More options → Authentication**. See [Start a flow from a webhook](start-a-flow-from-a-webhook.md).

The API key comes from **Connect** → **Zapier** or **Connect** → **Pabbly**. There, **API keys** lists each key with its status, and **Create key** at the top right makes a new one. Each key acts with the permissions of the user who created it.

![Zapier page in Connect with the API keys list](../assets/screenshots/flows-build-1-zapier-keys.png)

### Save and publish

1. Click **Save**. The toolbar shows **Saved just now**. The version chip reads **DRAFT**, with the version number in front, for example **v1 · DRAFT**.
2. Click **Publish** in the top bar.
3. If some steps are incomplete, a window lists them. Click **Fix the steps** to go back, or **Publish without them**.
4. Read the message. **Published and live — new runs use this version.** means the flow is running. The switch in the toolbar reads **Active**.
5. If the message reads **Published. This flow is turned off, so it will not run yet.**, click **Turn on**.

A step that blocks publishing is marked on the canvas. Select it to read why.

### Connect every step

Every step has to be wired to the trigger, through the steps before it. A step with no wire into it is drawn cut off on the canvas. Ohanvi refuses to publish the flow, because the run would still reach that step by its position, not by where it is drawn.

The message names the step, for example **"Wait" and 3 steps after it aren't connected to the flow.** To fix it, draw a wire into the step from the step it should follow, or delete it, or deactivate it. A deactivated step is parked and is not counted.

!!! warning "A published flow acts on real data"
    From now on, every matching event starts a run. Messages it sends cannot be taken back. Test with a small audience first.

### Change a published flow

1. Open the flow and edit it. The version chip reads **LIVE · NOT PUBLISHED** after you save.
2. Click **Publish**. New runs use the new version. Runs already going finish on the version they started with.
3. To go back to an older version, click the version chip, open the row's **More** menu, and click **Make this live**.

## Build with AI

1. On a blank canvas, click **Build with AI**. A chat panel opens.
2. In **Ask anything…**, describe the flow and send it, for example `When a new store order is placed, wait 1 hour, then send my order follow-up template`.
3. Review the steps it draws on the canvas, fix anything missing, then click **Save** and **Publish**.

## Video walkthrough

[VIDEO]

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Which event** is empty with **The list of triggers could not be loaded…** | The event list did not load. | Close the flow and open it again. |
| **Could not publish — the step that needs fixing is marked on the canvas.** | A step is missing a value, for example **'to' has no value. Fill it in, or remove it.** | Select the marked step, fill in the field, save and publish. |
| **'text' refers to step 3, which runs after this one.** | A field uses a step that has not run yet. | Pick a field from an earlier step. |
| **A scheduled flow needs a cron expression.** | **On a schedule** has no time set. | Click the time beside **Runs every day at**, or type a cron expression. |
| **An event flow needs the event it listens for.** | **When something happens here** has no event. | Choose **Which event**. |
| **Path A has no condition, so it takes every record and the paths after it never run.** | With **Pick one path**, a path without a rule comes before others. | Add a rule to that path, or move the catch-all to a **No match** path. |
| **Path A has no condition, so it always runs and 'Everything else' never does.** | With **Run every matching path**, a path without a rule runs every time. | Add a rule to that path, or remove the **Everything else** path. |
| **Steps come after these parallel paths, so add 'Wait for every lane' before them; without it they would start while the paths are still running.** | Steps follow the paths with no **Wait for every lane** between them. | Add a **Wait for every lane** step after the paths. |
| **"Wait" isn't connected to the flow. It would still run, by its position, not where it's drawn.** | A step has no wire coming into it, so the canvas draws it cut off. | Draw a wire into the step from the step it should follow, or delete or deactivate it. See [Connect every step](#connect-every-step). |
| Scheduled flow never runs | Schedules fire only when the schedule scanner is on for your workspace. | Ask your admin or support to check it. |

## Related

- [Understand flows and the Flows list](flows-overview-and-list.md)
- [Connect an app and use it in a flow](connect-apps-for-flows.md)
- [Automate store messages with flows](store-journeys.md)
- [Test a flow and fix failed runs](test-and-monitor-flows.md)
- [Send a template and wait for a button tap](wait-for-a-button-tap.md)
- [Create a WhatsApp chatbot flow](../create-whatsapp-flow.md)
