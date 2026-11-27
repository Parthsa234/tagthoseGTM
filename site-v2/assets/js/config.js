/*
  Tagthose GTM — site configuration
  ---------------------------------
  Fill these in before going live. Leave a value as "" to keep that
  integration switched off. Nothing here is a real ID.

  CAL_LINK        Full Cal.com booking URL, e.g. "https://cal.com/<team>/strategy-call"
                  Every "Book a Strategy Call" button points here once set.
  FORM_ENDPOINT   URL that accepts a JSON POST of the qualification form
                  (HubSpot/Attio webhook, Formspree, Make/n8n/Zapier webhook, etc.).
                  The form only shows a success message when this endpoint returns 2xx.
  CONTACT_EMAIL   Approved business email shown as a fallback (optional).
  GA4_ID          Google Analytics 4 measurement ID ("G-XXXXXXX").
  GTM_ID          Google Tag Manager container ID ("GTM-XXXXXXX").
  LINKEDIN_PARTNER_ID  LinkedIn Insight Tag partner ID (numbers only).

  Tracking scripts load only after the visitor accepts the consent banner,
  and the banner only appears when at least one tracking ID is set.
*/
window.TAGTHOSE_CONFIG = {
  CAL_LINK: "",
  FORM_ENDPOINT: "",
  CONTACT_EMAIL: "",
  GA4_ID: "",
  GTM_ID: "",
  LINKEDIN_PARTNER_ID: ""
};
