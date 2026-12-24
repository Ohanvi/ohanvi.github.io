"""
Adds a short "Learn more on ohanvi.com" box to the end of each help page.

Why: Google lists many of these pages, but none of them linked to the main site, so
readers who found a how-to never reached the matching product page or guide, and the
main site got no benefit from the docs' reach.

How it works: each page's path (e.g. "whatsapp/fix-24-hour-window-error.md") is matched
against RULES below, most specific first; the first match supplies one or two links.
Hindi pages (".hi.md") get the same links with a Hindi box title.

Rules for editing this file:
- Link only to pages that exist on ohanvi.com today. A dead link here appears on every
  matching help page.
- Keep it to one or two links that genuinely match the page's topic. No match → no box.
- Sections without a matching ohanvi.com page (HR, tasks, event photos, analytics,
  sign-in) are left out on purpose.
"""

SITE = "https://ohanvi.com"

# (path prefix, [(label, path on ohanvi.com), ...]) — first match wins, so put
# exact pages before their section.
RULES = [
    # WhatsApp: specific pages
    ("whatsapp/fix-24-hour-window-error", [
        ("The WhatsApp 24-hour customer service window, explained", "/blog/whatsapp-24-hour-customer-service-window"),
    ]),
    ("whatsapp/create-message-template", [
        ("Why WhatsApp templates get rejected, and how to fix it", "/blog/why-whatsapp-templates-get-rejected"),
        ("WhatsApp template examples", "/blog/whatsapp-template-examples"),
    ]),
    ("whatsapp/use-template-library", [
        ("WhatsApp template examples", "/blog/whatsapp-template-examples"),
        ("Utility vs marketing templates", "/blog/whatsapp-utility-vs-marketing-templates"),
    ]),
    ("whatsapp/template/", [
        ("Why WhatsApp templates get rejected, and how to fix it", "/blog/why-whatsapp-templates-get-rejected"),
        ("Utility vs marketing templates", "/blog/whatsapp-utility-vs-marketing-templates"),
    ]),
    ("whatsapp/send-broadcast-campaign", [
        ("WhatsApp messaging limits, explained", "/blog/whatsapp-messaging-limits-explained"),
        ("Using broadcasts for repeat sales", "/blog/whatsapp-broadcasts-repeat-sales"),
    ]),
    ("whatsapp/campaign/", [
        ("WhatsApp messaging limits, explained", "/blog/whatsapp-messaging-limits-explained"),
        ("Using broadcasts for repeat sales", "/blog/whatsapp-broadcasts-repeat-sales"),
    ]),
    ("whatsapp/read-campaign-report", [
        ("WhatsApp open rates, honestly", "/blog/whatsapp-open-rates-honestly"),
    ]),
    ("whatsapp/check-connection-health", [
        ("WhatsApp messaging limits, explained", "/blog/whatsapp-messaging-limits-explained"),
        ("WhatsApp number restricted or banned: how to recover", "/blog/whatsapp-number-restricted-banned-recovery"),
    ]),
    ("whatsapp/health-notifications-and-billing", [
        ("WhatsApp messaging limits, explained", "/blog/whatsapp-messaging-limits-explained"),
        ("WhatsApp pricing by country", "/whatsapp-pricing"),
    ]),
    ("whatsapp/read-billing-and-usage", [
        ("WhatsApp pricing by country", "/whatsapp-pricing"),
        ("WhatsApp pricing calculator", "/calculator"),
    ]),
    ("whatsapp/connect-whatsapp-number", [
        ("Use the WhatsApp Business app and the API on one number", "/blog/whatsapp-business-app-coexistence"),
        ("WhatsApp number already registered? What to do", "/blog/whatsapp-number-already-registered"),
    ]),
    ("whatsapp/get-cloud-api-access", [
        ("How to get the WhatsApp Business API in India", "/blog/how-to-get-whatsapp-business-api-india"),
    ]),
    ("whatsapp/setup/", [
        ("How to get the WhatsApp Business API in India", "/blog/how-to-get-whatsapp-business-api-india"),
    ]),
    ("whatsapp/migrate-to-ohanvi", [
        ("How to switch WhatsApp API provider", "/blog/switch-whatsapp-api-provider"),
    ]),
    ("whatsapp/whatsapp-business-profile", [
        ("The WhatsApp green tick (Official Business Account)", "/blog/whatsapp-green-tick-official-business-account"),
    ]),
    ("whatsapp/manage-opt-in-and-opt-out-words", [
        ("How to collect WhatsApp opt-ins", "/blog/how-to-collect-whatsapp-opt-ins"),
    ]),
    ("whatsapp/add-website-chat-button", [
        ("Free WhatsApp link generator", "/tools/whatsapp-link-generator"),
        ("Free WhatsApp QR code generator", "/tools/whatsapp-qr-code-generator"),
    ]),
    ("whatsapp/set-up-whatsapp-catalog", [
        ("WhatsApp catalog for small businesses", "/blog/whatsapp-catalog-small-business-product-discovery"),
    ]),
    ("whatsapp/send-tally-invoices-on-whatsapp", [
        ("Tally integration", "/integrations/tally"),
    ]),
    ("whatsapp/whatsapp-webhooks-and-integrations", [
        ("All Ohanvi integrations", "/integrations"),
        ("Connect any app to WhatsApp with a webhook", "/blog/connect-any-app-to-whatsapp-webhook"),
    ]),
    ("whatsapp/run-multiple-whatsapp-numbers", [
        ("Multiple WhatsApp numbers in one inbox", "/blog/multiple-whatsapp-numbers-one-inbox"),
    ]),
    ("whatsapp/click-to-whatsapp-ads", [
        ("Click-to-WhatsApp ads vs lead forms", "/blog/click-to-whatsapp-ads-vs-lead-forms"),
        ("Track sales from click-to-WhatsApp ads", "/blog/track-click-to-whatsapp-ad-sales"),
    ]),
    ("whatsapp/ads-manager/", [
        ("Track sales from click-to-WhatsApp ads", "/blog/track-click-to-whatsapp-ad-sales"),
    ]),
    ("whatsapp/ai-agent/", [
        ("Ohanvi AI agent", "/ai"),
        ("AI agent vs chatbot on WhatsApp", "/blog/ai-agent-vs-chatbot-whatsapp"),
    ]),
    ("whatsapp/set-up-ai-agent", [
        ("Ohanvi AI agent", "/ai"),
        ("Test your AI agent before it goes live", "/blog/test-ai-agent-before-go-live"),
    ]),
    ("whatsapp/review-and-correct-ai-agent-answers", [
        ("Ohanvi AI agent", "/ai"),
        ("Build the AI agent's knowledge base", "/blog/whatsapp-ai-agent-knowledge-base"),
    ]),
    ("whatsapp/chatbot-", [
        ("No-code WhatsApp chatbot builder checklist", "/blog/no-code-whatsapp-chatbot-builder-checklist"),
    ]),
    ("whatsapp/understand-the-flow-builder", [
        ("No-code WhatsApp chatbot builder checklist", "/blog/no-code-whatsapp-chatbot-builder-checklist"),
    ]),
    ("whatsapp/flows/", [
        ("Advanced WhatsApp flows: branching and loops", "/blog/advanced-whatsapp-flows-branching-loops"),
    ]),
    ("whatsapp/inbox", [
        ("Why a shared WhatsApp team inbox loses fewer leads", "/blog/whatsapp-team-inbox-lost-leads"),
        ("Hide customer phone numbers from your team", "/blog/hide-customer-phone-numbers-whatsapp"),
    ]),
    ("whatsapp/use-whatsapp-inbox", [
        ("Why a shared WhatsApp team inbox loses fewer leads", "/blog/whatsapp-team-inbox-lost-leads"),
        ("Hide customer phone numbers from your team", "/blog/hide-customer-phone-numbers-whatsapp"),
    ]),
    ("whatsapp/add-whatsapp-agents", [
        ("Hide customer phone numbers from your team", "/blog/hide-customer-phone-numbers-whatsapp"),
    ]),
    ("whatsapp/", [
        ("Ohanvi WhatsApp Business API platform", "/product"),
        ("WhatsApp pricing by country", "/whatsapp-pricing"),
    ]),
    ("create-whatsapp-flow", [
        ("WhatsApp automation workflow examples", "/blog/whatsapp-automation-workflow-examples"),
    ]),
    # Schedule: only the WhatsApp page has a matching topic on the main site
    ("schedule/view-whatsapp-schedule", [
        ("Using broadcasts for repeat sales", "/blog/whatsapp-broadcasts-repeat-sales"),
    ]),
    # CRM
    ("crm/recover-abandoned-carts", [
        ("WhatsApp cart recovery for Shopify", "/blog/whatsapp-cart-recovery-shopify"),
    ]),
    ("crm/consent-and-compliance", [
        ("WhatsApp marketing and the DPDP Act: consent", "/blog/whatsapp-marketing-dpdp-act-consent"),
        ("How to collect WhatsApp opt-ins", "/blog/how-to-collect-whatsapp-opt-ins"),
    ]),
    ("crm/", [
        ("WhatsApp CRM checklist for small businesses", "/blog/whatsapp-crm-small-business-checklist"),
    ]),
    # Flows
    ("flows/store-journeys", [
        ("Ohanvi for online stores", "/store"),
        ("Shopify order status bot on WhatsApp", "/blog/shopify-order-status-whatsapp-bot"),
    ]),
    ("flows/answer-from-a-google-sheet", [
        ("Google Workspace integration", "/integrations/google-workspace"),
    ]),
    ("flows/", [
        ("WhatsApp automation workflow examples", "/blog/whatsapp-automation-workflow-examples"),
    ]),
    # Settings → integrations
    ("store/shopify-guide", [("Shopify integration", "/integrations/shopify")]),
    ("settings/connect-your-store", [
        ("Shopify integration", "/integrations/shopify"),
        ("WooCommerce integration", "/integrations/woocommerce"),
    ]),
    ("settings/connect-zapier", [("Zapier integration", "/integrations/zapier")]),
    ("settings/connect-pabbly", [("Pabbly integration", "/integrations/pabbly")]),
    ("settings/connect-tally-accounting", [("Tally integration", "/integrations/tally")]),
    ("settings/connect-google-workspace", [("Google Workspace integration", "/integrations/google-workspace")]),
    ("settings/choose-connectors", [("All Ohanvi integrations", "/integrations")]),
    ("settings/integrations/", [("All Ohanvi integrations", "/integrations")]),
    ("settings/developer-apis", [("All Ohanvi integrations", "/integrations")]),
    # Social, reviews, email
    ("social/manage-google-business-profile", [("Ohanvi Google Reviews", "/google-reviews")]),
    ("social/reply-to-google-reviews", [("Ohanvi Google Reviews", "/google-reviews")]),
    ("social/google-review-booster", [("Ohanvi Google Reviews", "/google-reviews")]),
    ("social/", [("Ohanvi social media publishing", "/social")]),
    ("google-reviews/", [
        ("Ohanvi Google Reviews", "/google-reviews"),
        ("Get more Google reviews without review gating", "/blog/more-google-reviews-without-gating"),
    ]),
    ("email/set-up-sender-identity", [
        ("Email sender domain authentication", "/blog/email-sender-domain-authentication"),
    ]),
    ("email/", [("Ohanvi email marketing", "/email-marketing")]),
    # Appointments
    ("appointments/", [
        ("WhatsApp appointment booking for salons, gyms and clinics", "/blog/whatsapp-appointment-booking-salons-gyms-clinics"),
    ]),
    # Billing and account
    ("billing/plans-and-pricing", [
        ("Ohanvi pricing", "/pricing"),
        ("WhatsApp pricing calculator", "/calculator"),
    ]),
    ("billing/", [("Ohanvi pricing", "/pricing")]),
    ("credits-and-billing", [("Ohanvi pricing", "/pricing")]),
    ("add-funds", [("Ohanvi pricing", "/pricing")]),
    ("partner-sign-up", [("Ohanvi partner programme", "/partner")]),
    ("welcome-and-free-trial", [("Ohanvi pricing", "/pricing")]),
]

TITLE = {"en": "Learn more on ohanvi.com", "hi": "ohanvi.com पर और जानें"}


def _links_for(src_uri: str):
    path = src_uri.replace(".hi.md", "").replace(".md", "")
    if path.startswith("blog/"):
        return None  # the "What's new" posts link out on their own
    for prefix, links in RULES:
        if path.startswith(prefix):
            return links
    return None


def on_page_markdown(markdown, page, config, files, **kwargs):
    links = _links_for(page.file.src_uri)
    if not links:
        return markdown
    lang = "hi" if page.file.src_uri.endswith(".hi.md") else "en"
    items = "\n".join(f"    - [{label}]({SITE}{href})" for label, href in links)
    return f'{markdown.rstrip()}\n\n!!! info "{TITLE[lang]}"\n\n{items}\n'
